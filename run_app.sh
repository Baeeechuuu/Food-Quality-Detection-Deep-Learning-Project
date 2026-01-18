#!/bin/bash

echo "============================================================"
echo "AI FOOD QUALITY DETECTION - FLASK APPLICATION"
echo "============================================================"
echo ""

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo ""

# Install requirements
echo "Checking dependencies..."
pip install -r requirements.txt --quiet
echo "Dependencies installed!"
echo ""

# Check if model exists
if [ ! -f "vit_checkpoints/vit_food_quality.h5" ]; then
    echo "============================================================"
    echo "WARNING: Model not found!"
    echo "============================================================"
    echo "Please train the model first by running:"
    echo "python food_quality_detection.py"
    echo ""
    echo "Press Ctrl+C to cancel and train the model first."
    echo "Press Enter to continue anyway..."
    read
    echo ""
fi

# Run Flask app
echo "============================================================"
echo "STARTING FLASK SERVER..."
echo "============================================================"
echo ""
echo "Server will be available at: http://127.0.0.1:5000"
echo "Press Ctrl+C to stop the server"
echo ""
python app.py

