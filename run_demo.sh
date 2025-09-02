#!/bin/bash

# CRM Chatbot Demo Runner
echo "🤖 Starting CRM AI Assistant Demo..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if database exists
if [ ! -f "crm_demo.db" ]; then
    echo "📊 Creating database..."
    python database_setup.py
fi

# Check if Ollama is running
if ! pgrep -f "ollama serve" > /dev/null; then
    echo "⚠️  Ollama is not running. Starting Ollama in background..."
    ollama serve &
    sleep 3
fi

# Run the Streamlit app
echo "🚀 Launching CRM AI Assistant..."
echo "📱 The app will open in your browser at http://localhost:8501"
echo "🎤 Make sure your microphone is enabled for voice features"
echo ""
echo "💡 Demo Tips:"
echo "   - Try asking: 'Show me high priority leads'"
echo "   - Use voice input: Click the microphone button and speak"
echo "   - Check the sidebar for proactive AI suggestions"
echo ""

streamlit run app.py
