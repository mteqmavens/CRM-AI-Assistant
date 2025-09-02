#!/bin/bash

# CRM Chatbot Setup Script
echo "🤖 Setting up CRM AI Assistant..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip3 first."
    exit 1
fi

# Install system dependencies
echo "🔧 Installing system dependencies..."
sudo apt-get update
sudo apt-get install -y ffmpeg

# Install Python dependencies
echo "📦 Installing Python dependencies..."
pip3 install -r requirements.txt

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "⚠️  Ollama is not installed. Installing Ollama..."
    
    # Install Ollama
    curl -fsSL https://ollama.ai/install.sh | sh
    
    echo "✅ Ollama installed. Please restart your terminal and run this script again."
    exit 0
fi

# Pull DeepSeek model
echo "🧠 Pulling DeepSeek model..."
ollama pull deepseek-r1:1.5b

# Create database
echo "🗄️  Setting up database..."
python3 database_setup.py

echo "✅ Setup complete!"
echo ""
echo "🚀 To run the application:"
echo "   streamlit run app.py"
echo ""
echo "📋 Make sure you have:"
echo "   - Microphone access for voice features"
echo "   - Internet connection for TTS"
echo "   - Ollama running (ollama serve)"
echo "   - Modern browser with audio support"
