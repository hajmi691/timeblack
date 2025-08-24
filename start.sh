#!/bin/bash

echo "Starting TimeBlock Application..."
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "Installing requirements..."
pip install -r requirements.txt

# Run the application
echo
echo "Starting TimeBlock..."
echo "Open your browser and go to: http://127.0.0.1:5000"
echo "Press Ctrl+C to stop the server"
echo
python run.py