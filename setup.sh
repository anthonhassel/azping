#!/bin/bash
# Quick setup script for azping development

set -e

echo "🚀 Setting up azping development environment..."

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Found Python $python_version"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip -q

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements-dev.txt -q

# Install package in development mode
echo "Installing azping in development mode..."
pip install -e . -q

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Activate the virtual environment:"
echo "     source venv/bin/activate"
echo ""
echo "  2. Authenticate with Azure:"
echo "     az login"
echo ""
echo "  3. Try azping:"
echo "     azping --help"
echo "     azping check --vm <your-vm-name>"
echo ""
echo "  4. Run tests:"
echo "     pytest"
echo ""
