#!/bin/bash

# Setup script untuk Humane AI Mental Health Companion Optimizer
# Author: Ary HH (aryhharyanto@proton.me)

echo "======================================================"
echo "Humane AI Mental Health Companion Optimizer"
echo "Setup Script"
echo "======================================================"
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "ERROR: Python 3 is not installed. Please install Python 3.9 or higher."
    exit 1
fi

echo ""
echo "Creating virtual environment..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment."
    exit 1
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo ""
echo "Upgrading pip..."
pip install --upgrade pip

echo ""
echo "Installing dependencies from requirements.txt..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies."
    exit 1
fi

echo ""
echo "======================================================"
echo "Setup completed successfully!"
echo "======================================================"
echo ""
echo "To run the application:"
echo "1. Activate virtual environment: source venv/bin/activate"
echo "2. Run Streamlit app: streamlit run app.py"
echo "3. Open browser at: http://localhost:8501"
echo ""
echo "For Windows users:"
echo "1. venv\\Scripts\\activate"
echo "2. streamlit run app.py"
echo ""
echo "======================================================"
