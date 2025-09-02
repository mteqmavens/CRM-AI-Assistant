# 🤖 CRM AI Assistant

A comprehensive Streamlit application demonstrating a CRM chatbot powered by **DeepSeek**, **Retrieval-Augmented Generation (RAG)**, and **voice-first interactions**.

## ✨ Features

### 🧠 AI-Powered CRM Assistant
- **DeepSeek Integration**: Uses `deepseek-r1:1.5b` model via Ollama for intelligent responses
- **RAG Implementation**: Retrieves relevant CRM context to provide personalized assistance
- **Proactive AI**: Automatically identifies high-priority leads and overdue follow-ups

### 🎤 Voice-First Interface
- **Speech-to-Text**: OpenAI Whisper integration with Streamlit's built-in audio input
- **Text-to-Speech**: gTTS for natural voice responses
- **Browser-based Recording**: Simple click-to-record interface

### 📊 CRM Data Management
- **SQLite Database**: Complete CRM schema with customers, interactions, and sales
- **Smart Retrieval**: Context-aware data fetching based on user queries
- **Real-time Analytics**: Live dashboard with customer stats and pipeline metrics

### 🎯 Proactive AI Logic
- **Lead Prioritization**: Identifies high-priority leads needing attention
- **Follow-up Alerts**: Tracks overdue follow-ups and suggests actions
- **Opportunity Analysis**: Highlights high-value deals with closing probability

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Microphone access
- Internet connection (for TTS)
- ffmpeg (for audio processing)

### Installation

1. **Clone and setup**:
   ```bash
   git clone <your-repo>
   cd Chatbot
   chmod +x setup.sh
   ./setup.sh
   ```

2. **Start Ollama** (in a separate terminal):
   ```bash
   ollama serve
   ```

3. **Run the application**:
   ```bash
   streamlit run app.py
   ```

## 🏗️ Architecture

### Core Components

#### 1. CRMDataManager
- Manages SQLite database operations
- Implements RAG logic for context retrieval
- Generates proactive AI insights

#### 2. DeepSeekChatbot
- Integrates with Ollama for DeepSeek model access
- Formats CRM context for AI prompts
- Generates personalized sales assistant responses

#### 3. VoiceInterface
- Handles audio recording and transcription
- Manages text-to-speech conversion
- Provides seamless voice interaction

### Database Schema

```sql
-- Customers table
customers (id, name, email, company, phone, status, priority, created_date, last_contact, notes)

-- Interactions table  
interactions (id, customer_id, interaction_type, date, notes, outcome, follow_up_date)

-- Sales table
sales (id, customer_id, deal_name, value, stage, probability, close_date, created_date)
```

## 💡 Usage Examples

### Voice Queries
- "Show me high priority leads"
- "What deals are closing this month?"
- "Who needs follow-up calls?"
- "Give me the sales pipeline status"

### Text Queries
- Customer analysis and insights
- Sales opportunity tracking
- Interaction history review
- Proactive action recommendations

## 🎨 UI Features

### Sidebar
- **Database Status**: Connection status and metrics
- **AI Suggestions**: Proactive recommendations
- **Voice Settings**: Enable/disable voice interface

### Main Panel
- **Chat Interface**: Text and voice input
- **CRM Context**: Relevant data snippets
- **Conversation History**: Full chat log with timestamps

### Analytics Panel
- **Customer Status**: Breakdown by status
- **Sales Pipeline**: Stage-wise metrics
- **Recent Activity**: Latest interactions

## 🔧 Configuration

### Environment Variables
```bash
# Optional: Custom database path
export CRM_DB_PATH=/path/to/your/crm.db

# Optional: Custom Ollama model
export OLLAMA_MODEL=deepseek-r1:1.5b
```

### Voice Settings
- Recording: Browser-based audio input (unlimited duration)
- Audio format: Browser native (WAV/WebM)
- TTS language: English (configurable)

## 🐛 Troubleshooting

### Common Issues

1. **Ollama not found**:
   ```bash
   curl -fsSL https://ollama.ai/install.sh | sh
   ollama serve
   ```

2. **Microphone access denied**:
   - Grant microphone permissions to your browser when prompted
   - Check system audio settings
   - Ensure you're using a modern browser with audio support

3. **DeepSeek model not available**:
   ```bash
   ollama pull deepseek-r1:1.5b
   ```

4. **Database errors**:
   ```bash
   python3 database_setup.py
   ```

5. **ffmpeg not found**:
   ```bash
   sudo apt-get install ffmpeg
   ```

### Performance Tips
- Use SSD storage for better database performance
- Ensure stable internet for TTS functionality
- Close other audio applications to avoid conflicts

## 📈 Demo Scenarios

### 1. Lead Management
- Ask: "Show me high priority leads"
- AI provides prioritized customer list with context
- Voice interface for hands-free interaction

### 2. Sales Pipeline
- Query: "What deals are closing this month?"
- RAG retrieves relevant sales data
- Proactive suggestions for follow-ups

### 3. Customer Insights
- Request: "Tell me about TechCorp interactions"
- Context-aware response with interaction history
- Actionable recommendations

## 🔮 Future Enhancements

- [ ] Multi-language support
- [ ] Advanced analytics dashboard
- [ ] Email integration
- [ ] Calendar scheduling
- [ ] Custom model fine-tuning
- [ ] Mobile app version

## 📄 License

This project is for demonstration purposes. Please ensure compliance with DeepSeek and OpenAI usage policies.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

**Built with ❤️ using Streamlit, DeepSeek, and modern AI technologies**
