"""
Crop Classification Models
ML models for identifying crop types from spectral signatures
"""
import os
import numpy as np
from typing import Dict, List, Tuple, Optional
import pickle
import logging
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, accuracy_score

# Optional TensorFlow import
try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers
    HAS_TENSORFLOW = True
except ImportError:
    HAS_TENSORFLOW = False
    tf = None
    keras = None
    layers = None

from config import settings

logger = logging.getLogger(__name__)


class CropClassifier:
    """Classify crops from spectral signatures"""
    
    def __init__(self, model_path: Optional[str] = None):
        """
        Initialize crop classifier
        
        Args:
            model_path: Path to saved model file
        """
        self.model = None
        self.scaler = StandardScaler()
        self.crop_labels = settings.SUPPORTED_CROPS
        self.model_path = model_path or os.path.join(
            settings.MODEL_DIR, settings.CROP_CLASSIFIER_MODEL
        )
        self.load_model()
    
    def extract_features(self, imagery: Dict) -> np.ndarray:
        """
        Extract spectral features from satellite imagery
        
        Args:
            imagery: Dictionary with band data (red, green, blue, nir, swir1, swir2)
            
        Returns:
            Feature array (n_samples, n_features)
        """
        features = []
        
        # Get all bands
        red = imagery.get("red", None)
        green = imagery.get("green", None)
        blue = imagery.get("blue", None)
        nir = imagery.get("nir", None)
        swir1 = imagery.get("swir1", None)
        swir2 = imagery.get("swir2", None)
        
        if red is None or nir is None:
            raise ValueError("Red and NIR bands are required")
        
        # Flatten arrays
        shape = red.shape
        n_pixels = shape[0] * shape[1]
        
        # Stack all bands
        bands = []
        if blue is not None:
            bands.append(blue.flatten())
        if green is not None:
            bands.append(green.flatten())
        if red is not None:
            bands.append(red.flatten())
        if nir is not None:
            bands.append(nir.flatten())
        if swir1 is not None:
            bands.append(swir1.flatten())
        if swir2 is not None:
            bands.append(swir2.flatten())
        
        # Calculate vegetation indices
        red_flat = red.flatten()
        nir_flat = nir.flatten()
        
        # NDVI
        ndvi = (nir_flat.astype(float) - red_flat.astype(float)) / \
               (nir_flat.astype(float) + red_flat.astype(float) + 1e-10)
        bands.append(ndvi)
        
        # EVI (if blue available)
        if blue is not None:
            blue_flat = blue.flatten()
            evi = 2.5 * ((nir_flat.astype(float) - red_flat.astype(float)) /
                        (nir_flat.astype(float) + 6.0 * red_flat.astype(float) - 
                         7.5 * blue_flat.astype(float) + 1.0 + 1e-10))
            bands.append(evi)
        
        # NDWI (if SWIR available)
        if swir1 is not None:
            swir1_flat = swir1.flatten()
            ndwi = (nir_flat.astype(float) - swir1_flat.astype(float)) / \
                   (nir_flat.astype(float) + swir1_flat.astype(float) + 1e-10)
            bands.append(ndwi)
        
        # Stack all features
        features = np.stack(bands, axis=1)
        
        return features
    
    def create_model(self, n_features: int):
        """
        Create a deep learning model for crop classification
        
        Args:
            n_features: Number of input features
            
        Returns:
            Keras model or RandomForest as fallback
        """
        if not HAS_TENSORFLOW:
            logger.warning("TensorFlow not available. Using RandomForest classifier instead.")
            return RandomForestClassifier(n_estimators=100, random_state=42)
        
        model = keras.Sequential([
            layers.Dense(128, activation='relu', input_shape=(n_features,)),
            layers.Dropout(0.3),
            layers.Dense(64, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(32, activation='relu'),
            layers.Dense(len(self.crop_labels), activation='softmax')
        ])
        
        model.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def train(self, X: np.ndarray, y: np.ndarray, 
             validation_split: float = 0.2,
             epochs: int = 50,
             batch_size: int = 32):
        """
        Train the crop classifier
        
        Args:
            X: Feature array (n_samples, n_features)
            y: Labels (n_samples,)
            validation_split: Fraction of data to use for validation
            epochs: Number of training epochs
            batch_size: Batch size
        """
        # Normalize features
        X_scaled = self.scaler.fit_transform(X)
        
        # Split data
        X_train, X_val, y_train, y_val = train_test_split(
            X_scaled, y, test_size=validation_split, random_state=42, stratify=y
        )
        
        # Create and train model
        n_features = X_scaled.shape[1]
        self.model = self.create_model(n_features)
        
        if HAS_TENSORFLOW and isinstance(self.model, keras.Sequential):
            # Train Keras model
            history = self.model.fit(
                X_train, y_train,
                validation_data=(X_val, y_val),
                epochs=epochs,
                batch_size=batch_size,
                verbose=1
            )
            
            # Evaluate
            y_pred = np.argmax(self.model.predict(X_val), axis=1)
            accuracy = accuracy_score(y_val, y_pred)
        else:
            # Train sklearn model
            self.model.fit(X_train, y_train)
            y_pred = self.model.predict(X_val)
            accuracy = accuracy_score(y_val, y_pred)
            history = None
        
        logger.info(f"Model training completed. Validation accuracy: {accuracy:.4f}")
        
        # Save model
        self.save_model()
        
        return history
    
    def predict(self, imagery: Dict, return_proba: bool = False) -> Dict:
        """
        Predict crop type from imagery
        
        Args:
            imagery: Dictionary with band data
            return_proba: Whether to return probability scores
            
        Returns:
            Dictionary with predictions
        """
        if self.model is None:
            raise ValueError("Model not loaded or trained")
        
        # Extract features
        features = self.extract_features(imagery)
        
        # Normalize
        features_scaled = self.scaler.transform(features)
        
        # Predict
        if HAS_TENSORFLOW and isinstance(self.model, keras.Sequential):
            # Keras model prediction
            predictions = self.model.predict(features_scaled, verbose=0)
            predicted_class_idx = np.argmax(predictions, axis=1)
            
            # Get most common prediction (for the field)
            unique, counts = np.unique(predicted_class_idx, return_counts=True)
            dominant_class_idx = unique[np.argmax(counts)]
            confidence = np.max(predictions[predicted_class_idx == dominant_class_idx].mean(axis=0))
            
            all_preds = {
                label: float(np.mean(predictions[:, i]))
                for i, label in enumerate(self.crop_labels)
            }
        else:
            # sklearn model prediction
            predicted_class_idx = self.model.predict(features_scaled)
            
            if hasattr(self.model, 'predict_proba'):
                probabilities = self.model.predict_proba(features_scaled)
                unique, counts = np.unique(predicted_class_idx, return_counts=True)
                dominant_class_idx = unique[np.argmax(counts)]
                confidence = np.max(probabilities[predicted_class_idx == dominant_class_idx].mean(axis=0))
                all_preds = {
                    label: float(np.mean(probabilities[:, i]))
                    for i, label in enumerate(self.crop_labels)
                }
            else:
                # Fallback if no predict_proba
                unique, counts = np.unique(predicted_class_idx, return_counts=True)
                dominant_class_idx = unique[np.argmax(counts)]
                confidence = float(counts[np.argmax(counts)] / len(predicted_class_idx))
                all_preds = {label: 0.0 for label in self.crop_labels}
                all_preds[self.crop_labels[dominant_class_idx]] = confidence
        
        result = {
            "crop_type": self.crop_labels[dominant_class_idx],
            "confidence": float(confidence),
            "all_predictions": all_preds
        }
        
        if return_proba:
            if HAS_TENSORFLOW and isinstance(self.model, keras.Sequential):
                result["probabilities"] = {
                    self.crop_labels[i]: float(prob)
                    for i, prob in enumerate(predictions.mean(axis=0))
                }
            elif hasattr(self.model, 'predict_proba'):
                probs = self.model.predict_proba(features_scaled)
                result["probabilities"] = {
                    self.crop_labels[i]: float(prob)
                    for i, prob in enumerate(probs.mean(axis=0))
                }
        
        return result
    
    def save_model(self):
        """Save the trained model"""
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        
        # Save model
        if HAS_TENSORFLOW and isinstance(self.model, keras.Sequential):
            # Save Keras model
            self.model.save(self.model_path)
            scaler_path = self.model_path.replace('.h5', '_scaler.pkl')
        else:
            # Save sklearn model as pickle
            model_path_pkl = self.model_path.replace('.h5', '.pkl')
            with open(model_path_pkl, 'wb') as f:
                pickle.dump(self.model, f)
            scaler_path = model_path_pkl.replace('.pkl', '_scaler.pkl')
        
        # Save scaler
        with open(scaler_path, 'wb') as f:
            pickle.dump(self.scaler, f)
        
        logger.info(f"Model saved to {self.model_path}")
    
    def load_model(self):
        """Load a trained model"""
        if os.path.exists(self.model_path):
            try:
                if HAS_TENSORFLOW and self.model_path.endswith('.h5'):
                    self.model = keras.models.load_model(self.model_path)
                else:
                    # Try loading as pickle (for sklearn models)
                    with open(self.model_path, 'rb') as f:
                        self.model = pickle.load(f)
                
                # Load scaler
                scaler_path = self.model_path.replace('.h5', '_scaler.pkl')
                if not os.path.exists(scaler_path):
                    scaler_path = self.model_path.replace('.pkl', '_scaler.pkl')
                
                if os.path.exists(scaler_path):
                    with open(scaler_path, 'rb') as f:
                        self.scaler = pickle.load(f)
                
                logger.info(f"Model loaded from {self.model_path}")
            except Exception as e:
                logger.warning(f"Could not load model: {e}. Initialize new model.")
        else:
            logger.info("No existing model found. Initialize new model.")

