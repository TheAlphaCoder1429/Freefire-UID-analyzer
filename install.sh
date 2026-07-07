#!/data/data/com.termux/files/usr/bin/bash
ORANGE='\033[38;2;255;165;0m'
NC='\033[0m'
# Update Termux package repositories
echo "Updating packages..."
pkg update -y && pkg upgrade -y

# Install Python if it is not already installed
echo "Checking for Python..."
pkg install python -y

# Install the required Python packages directly
echo "Installing colorama and requests..."
pip install colorama requests

# Print the final instruction
echo -e "\n================================="
echo -e "${ORANGE}TYPE \"python ff.py\" TO RUN TOOL${NC}"
echo -e "=================================\n"
