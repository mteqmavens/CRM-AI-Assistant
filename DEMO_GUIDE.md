# 🎯 CRM AI Assistant Demo Guide

## Quick Start

1. **Run the demo**:
   ```bash
   ./run_demo.sh
   ```

2. **Or manually**:
   ```bash
   source venv/bin/activate
   streamlit run app.py
   ```

## 🎤 Demo Scenarios

### 1. Voice-First Interaction
- Click the **🎤 Record a voice message** button
- Speak clearly: *"Show me high priority leads"*
- Watch the AI transcribe and respond with CRM data
- The audio will be played back for verification

### 2. Text Queries
Try these sample queries:
- *"What deals are closing this month?"*
- *"Who needs follow-up calls?"*
- *"Give me the sales pipeline status"*
- *"Tell me about TechCorp interactions"*

### 3. Proactive AI Features
- Check the **sidebar** for AI suggestions
- Look for high-priority leads and overdue follow-ups
- See real-time CRM metrics and insights

## 🔧 Features to Demo

### ✅ RAG (Retrieval-Augmented Generation)
- Ask about specific customers or deals
- AI retrieves relevant CRM context automatically
- Responses are personalized based on your data

### ✅ Voice Interface
- **Speech-to-Text**: Whisper integration
- **Text-to-Speech**: gTTS for responses
- **Hands-free operation**: Perfect for busy sales teams

### ✅ Proactive AI
- **Lead Prioritization**: Identifies high-value prospects
- **Follow-up Alerts**: Tracks overdue interactions
- **Opportunity Analysis**: Highlights closing deals

### ✅ Real-time Analytics
- **Customer Status**: Live breakdown by status
- **Sales Pipeline**: Stage-wise metrics
- **Recent Activity**: Latest interactions

## 🎨 UI Components

### Main Chat Interface
- **Voice Input**: Microphone button for speech
- **Text Input**: Type your questions
- **Chat History**: Full conversation log
- **CRM Context**: Relevant data snippets

### Sidebar Dashboard
- **Database Status**: Connection and metrics
- **AI Suggestions**: Proactive recommendations
- **Voice Settings**: Enable/disable voice features

### Analytics Panel
- **Quick Stats**: Customer and deal counts
- **Pipeline View**: Sales stage breakdown
- **Activity Feed**: Recent interactions

## 🚀 Advanced Demo Tips

### For Sales Managers
- Ask: *"What's my team's pipeline looking like?"*
- Request: *"Show me deals at risk"*
- Query: *"Who should I follow up with today?"*

### For Sales Reps
- Ask: *"What do I know about [customer name]?"*
- Request: *"Schedule my follow-ups"*
- Query: *"What's the status of [deal name]?"*

### For Voice Demo
- Speak naturally and clearly
- Try different accents and speeds
- Test both questions and commands

## 🐛 Troubleshooting

### Voice Issues
- **No microphone access**: Grant browser permissions when prompted
- **Poor transcription**: Speak clearly, reduce background noise
- **No audio output**: Check system volume and browser settings
- **Audio not playing**: Ensure your browser supports audio playback

### AI Issues
- **Slow responses**: DeepSeek model may take time to load
- **No context**: Check if database has data
- **Connection errors**: Ensure Ollama is running

### Performance
- **Slow loading**: First run may take time to load models
- **Memory usage**: Whisper and DeepSeek are resource-intensive
- **Browser issues**: Try refreshing or using different browser

## 📊 Sample Data

The demo includes realistic CRM data:
- **8 customers** across different stages
- **9 interactions** with various outcomes
- **8 sales opportunities** with different probabilities
- **Proactive insights** for follow-ups and priorities

## 🎯 Success Metrics

A successful demo should show:
- ✅ Voice input working smoothly
- ✅ AI responses with relevant CRM context
- ✅ Proactive suggestions in sidebar
- ✅ Real-time analytics updating
- ✅ Natural conversation flow

## 🔮 Next Steps

After the demo, consider:
- **Customization**: Adapt to your CRM data
- **Integration**: Connect to real CRM systems
- **Training**: Fine-tune for your industry
- **Deployment**: Scale for production use

---

**Happy Demo-ing! 🚀**
