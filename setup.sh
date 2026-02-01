#!/bin/bash
# File: setup.sh

echo "========================================="
echo "Installing Shadow Revealer - Steganography Detector"
echo "For Linux Systems"
echo "Created by Chetan Malik"
echo "========================================="

# Update system
#echo "Updating system packages..."
#sudo apt update

# Install Python and dependencies
echo "Installing Python and dependencies..."
sudo apt install -y python3 python3-pip python3-venv python3-dev python3-distutils

# Install image processing libraries
echo "Installing image processing libraries..."
sudo apt install -y libjpeg-dev libtiff-dev libpng-dev libwebp-dev
sudo apt install -y zlib1g-dev libfreetype6-dev liblcms2-dev
sudo apt install -y libopenjp2-7-dev libxcb1-dev

echo "✅ System dependencies installed!"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate and install Python packages
echo "Installing Python packages..."
source venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

# Create uploads directory
mkdir -p uploads

echo ""
echo "✅ Installation Complete!"
echo ""
echo "========================================="
echo "To run Shadow Revealer:"
echo "========================================="
echo ""
echo "1. Activate virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Run the application:"
echo "   python3 app.py"
echo ""
echo "3. Open in browser:"
echo "   http://localhost:5000"
echo ""
echo "4. For help:"
echo "   Read the README.md file"
echo ""
echo "========================================="
echo "GitHub: github.com/chetanmalik1"
echo "Created by CHETAN MALIK © 2026"
echo "========================================="