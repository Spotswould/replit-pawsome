
#!/bin/bash
set -e

echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Verify installation
python -c "import flask_sqlalchemy; print('flask_sqlalchemy imported successfully')"
python -c "import flask; print('flask imported successfully')"

echo "Dependencies installed and verified successfully"
