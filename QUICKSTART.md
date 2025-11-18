# Quick Start Guide for Kali Linux

## Setup Virtual Environment

Kali Linux uses an externally-managed Python environment, so we need to create a virtual environment first.

### Option 1: Use the setup script (Recommended)
```bash
./setup_env.sh
```

### Option 2: Manual setup
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
```

## Activate Virtual Environment

Every time you open a new terminal, activate the virtual environment:
```bash
source venv/bin/activate
```

You'll see `(venv)` in your prompt when it's active.

## Run the Application

```bash
# Make sure venv is activated
source venv/bin/activate

# Run the server
python run.py
```

Or use uvicorn directly:
```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

## Deactivate Virtual Environment

When you're done:
```bash
deactivate
```

## Troubleshooting

### If you get "python3-venv not installed":
```bash
sudo apt install python3-venv
```

### If you get import errors:
Make sure you're in the project root directory and the virtual environment is activated.

### Check if venv is active:
```bash
which python
# Should show: /home/kali/Crop Sensus/venv/bin/python
```

## Next Steps

1. Create `.env` file with your API keys (see SETUP.md)
2. Initialize database: `alembic upgrade head`
3. Run tests: `pytest tests/`
4. Start using the API at http://localhost:8000/docs

