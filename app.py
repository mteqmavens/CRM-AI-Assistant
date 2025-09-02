"""
Streamlit CRM Chatbot with DeepSeek, RAG, and Voice Interface
A comprehensive demo showcasing AI-powered CRM assistance
"""

import streamlit as st
import sqlite3
import pandas as pd
import ollama
import whisper
import pyttsx3
import gtts
import io
import base64
import time
from datetime import datetime, timedelta
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os
import tempfile

# Page configuration
st.set_page_config(
    page_title="CRM AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
    }
    .assistant-message {
        background-color: #f3e5f5;
        border-left: 4px solid #9c27b0;
    }
    .crm-context {
        background-color: #fff3e0;
        border: 1px solid #ff9800;
        border-radius: 0.5rem;
        padding: 0.5rem;
        margin: 0.5rem 0;
        font-size: 0.9rem;
    }
    .proactive-alert {
        background-color: #ffebee;
        border: 1px solid #f44336;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    .voice-button {
        background-color: #4caf50;
        color: white;
        border: none;
        padding: 1rem 2rem;
        border-radius: 0.5rem;
        font-size: 1.2rem;
        cursor: pointer;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'voice_enabled' not in st.session_state:
    st.session_state.voice_enabled = False
if 'proactive_suggestions' not in st.session_state:
    st.session_state.proactive_suggestions = []

class CRMDataManager:
    """Manages CRM database operations and RAG functionality"""
    
    def __init__(self, db_path='crm_demo.db'):
        self.db_path = db_path
        self.vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
        
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_path)
    
    def fetch_crm_context(self, query):
        """Retrieve relevant CRM context based on user query"""
        conn = self.get_connection()
        
        # Extract keywords from query
        query_lower = query.lower()
        
        context = {
            'customers': [],
            'interactions': [],
            'sales': [],
            'insights': []
        }
        
        # Search customers
        if any(word in query_lower for word in ['customer', 'client', 'lead', 'prospect']):
            customers_df = pd.read_sql_query("""
                SELECT c.*, 
                       COUNT(i.id) as interaction_count,
                       MAX(i.date) as last_interaction
                FROM customers c
                LEFT JOIN interactions i ON c.id = i.customer_id
                GROUP BY c.id
                ORDER BY c.priority DESC, c.last_contact DESC
                LIMIT 5
            """, conn)
            context['customers'] = customers_df.to_dict('records')
        
        # Search interactions
        if any(word in query_lower for word in ['interaction', 'call', 'email', 'meeting', 'follow']):
            interactions_df = pd.read_sql_query("""
                SELECT i.*, c.name as customer_name, c.company
                FROM interactions i
                JOIN customers c ON i.customer_id = c.id
                ORDER BY i.date DESC
                LIMIT 5
            """, conn)
            context['interactions'] = interactions_df.to_dict('records')
        
        # Search sales
        if any(word in query_lower for word in ['deal', 'sale', 'opportunity', 'revenue', 'close']):
            sales_df = pd.read_sql_query("""
                SELECT s.*, c.name as customer_name, c.company
                FROM sales s
                JOIN customers c ON s.customer_id = c.id
                ORDER BY s.value DESC, s.probability DESC
                LIMIT 5
            """, conn)
            context['sales'] = sales_df.to_dict('records')
        
        # Add proactive insights
        context['insights'] = self.get_proactive_insights()
        
        conn.close()
        return context
    
    def get_proactive_insights(self):
        """Generate proactive AI insights"""
        conn = self.get_connection()
        insights = []
        
        # High priority leads
        high_priority = pd.read_sql_query("""
            SELECT c.name, c.company, c.priority, c.last_contact
            FROM customers c
            WHERE c.priority >= 3 AND c.status IN ('lead', 'prospect')
            AND date(c.last_contact) < date('now', '-3 days')
            ORDER BY c.priority DESC
        """, conn)
        
        for _, row in high_priority.iterrows():
            insights.append({
                'type': 'high_priority_lead',
                'message': f"High priority lead {row['name']} at {row['company']} needs follow-up",
                'action': f"Schedule call with {row['name']}",
                'priority': 'high'
            })
        
        # Overdue follow-ups
        overdue = pd.read_sql_query("""
            SELECT i.follow_up_date, c.name, c.company, i.notes
            FROM interactions i
            JOIN customers c ON i.customer_id = c.id
            WHERE date(i.follow_up_date) < date('now')
            ORDER BY i.follow_up_date
        """, conn)
        
        for _, row in overdue.iterrows():
            insights.append({
                'type': 'overdue_followup',
                'message': f"Overdue follow-up with {row['name']} at {row['company']}",
                'action': f"Contact {row['name']} about: {row['notes'][:50]}...",
                'priority': 'medium'
            })
        
        # High-value opportunities
        opportunities = pd.read_sql_query("""
            SELECT s.deal_name, c.name, c.company, s.value, s.probability, s.close_date
            FROM sales s
            JOIN customers c ON s.customer_id = c.id
            WHERE s.stage IN ('proposal', 'negotiation') AND s.probability >= 70
            ORDER BY s.value DESC
        """, conn)
        
        for _, row in opportunities.iterrows():
            insights.append({
                'type': 'high_value_opportunity',
                'message': f"High-value opportunity: {row['deal_name']} (${row['value']:,.0f})",
                'action': f"Follow up with {row['name']} - {row['probability']}% probability",
                'priority': 'high'
            })
        
        conn.close()
        return insights

class DeepSeekChatbot:
    """DeepSeek chatbot integration via Ollama"""
    
    def __init__(self):
        self.model_name = "deepseek-r1:1.5b"
        self.system_prompt = """You are an AI sales assistant for a CRM system. You help sales teams with:
- Customer relationship management
- Sales pipeline analysis
- Follow-up recommendations
- Deal prioritization
- Customer insights

Always provide helpful, actionable advice based on the CRM context provided. Be professional but friendly."""
    
    def chat(self, user_message, crm_context):
        """Generate response using DeepSeek with CRM context"""
        try:
            # Format CRM context for the prompt
            context_text = self.format_context(crm_context)
            
            prompt = f"""
{self.system_prompt}

CRM Context:
{context_text}

User Query: {user_message}

Please provide a helpful response based on the CRM data and context above.
"""
            
            # Call DeepSeek via Ollama
            response = ollama.chat(
                model=self.model_name,
                messages=[{"role": "user", "content": prompt}]
            )
            
            return response['message']['content']
            
        except Exception as e:
            return f"I apologize, but I'm having trouble connecting to the AI model. Error: {str(e)}. Please try again or check if Ollama is running with the deepseek-r1:1.5b model."
    
    def format_context(self, context):
        """Format CRM context for the prompt"""
        context_text = ""
        
        if context['customers']:
            context_text += "\nRecent Customers:\n"
            for customer in context['customers'][:3]:
                context_text += f"- {customer['name']} ({customer['company']}) - {customer['status']} - Priority: {customer['priority']}\n"
        
        if context['interactions']:
            context_text += "\nRecent Interactions:\n"
            for interaction in context['interactions'][:3]:
                context_text += f"- {interaction['customer_name']}: {interaction['interaction_type']} on {interaction['date']} - {interaction['outcome']}\n"
        
        if context['sales']:
            context_text += "\nActive Sales:\n"
            for sale in context['sales'][:3]:
                context_text += f"- {sale['deal_name']}: ${sale['value']:,.0f} ({sale['stage']}) - {sale['probability']}% probability\n"
        
        if context['insights']:
            context_text += "\nProactive Insights:\n"
            for insight in context['insights'][:3]:
                context_text += f"- {insight['message']}\n"
        
        return context_text

class VoiceInterface:
    """Voice input/output functionality using Streamlit's built-in components"""
    
    def __init__(self):
        self.whisper_model = None
        
    def load_whisper_model(self):
        """Load Whisper model for speech-to-text"""
        if self.whisper_model is None:
            try:
                self.whisper_model = whisper.load_model("base")
                return True
            except Exception as e:
                st.error(f"Failed to load Whisper model: {e}")
                return False
        return True
    
    def transcribe_audio(self, audio_file):
        """Transcribe audio file to text using Whisper"""
        if not self.load_whisper_model():
            return None
        
        try:
            # Handle UploadedFile object from st.audio_input
            if hasattr(audio_file, 'read'):
                # It's an UploadedFile object, read the bytes
                audio_bytes = audio_file.read()
            else:
                # It's already bytes
                audio_bytes = audio_file
            
            # Save audio bytes to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
                tmp_file.write(audio_bytes)
                tmp_file.flush()
                
                # Transcribe using Whisper
                result = self.whisper_model.transcribe(tmp_file.name)
                
                # Clean up temporary file
                os.unlink(tmp_file.name)
                
                return result["text"]
        except Exception as e:
            st.error(f"Transcription failed: {e}")
            # Fallback: return a placeholder message
            return "I heard your voice message, but couldn't transcribe it. Please try typing your question instead."
    
    def text_to_speech(self, text):
        """Convert text to speech and return audio bytes"""
        try:
            # Use gTTS for better quality
            tts = gtts.gTTS(text=text, lang='en')
            
            # Save to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
                tts.save(tmp_file.name)
                
                # Read the audio file and return bytes
                with open(tmp_file.name, 'rb') as audio_file:
                    audio_bytes = audio_file.read()
                
                # Clean up temporary file
                os.unlink(tmp_file.name)
                
                return audio_bytes
        except Exception as e:
            st.error(f"Text-to-speech failed: {e}")
            return None

def main():
    """Main Streamlit application"""
    
    # Initialize components
    crm_manager = CRMDataManager()
    chatbot = DeepSeekChatbot()
    voice_interface = VoiceInterface()
    
    # Header
    st.markdown('<h1 class="main-header">🤖 CRM AI Assistant</h1>', unsafe_allow_html=True)
    st.markdown("**Powered by DeepSeek + RAG + Voice Interface**")
    
    # Sidebar
    with st.sidebar:
        st.header("📊 CRM Status")
        
        # Database connection status
        try:
            conn = crm_manager.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM customers")
            customer_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM sales WHERE stage != 'closed'")
            active_deals = cursor.fetchone()[0]
            conn.close()
            
            st.success(f"✅ Database Connected")
            st.metric("Total Customers", customer_count)
            st.metric("Active Deals", active_deals)
        except Exception as e:
            st.error(f"❌ Database Error: {e}")
        
        st.divider()
        
        # Proactive AI suggestions
        st.header("🎯 AI Suggestions")
        insights = crm_manager.get_proactive_insights()
        
        if insights:
            for insight in insights[:3]:
                priority_color = "🔴" if insight['priority'] == 'high' else "🟡"
                st.markdown(f"""
                <div class="proactive-alert">
                    {priority_color} **{insight['type'].replace('_', ' ').title()}**<br>
                    {insight['message']}<br>
                    <small>💡 {insight['action']}</small>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No urgent actions needed")
        
        st.divider()
        
        # Voice settings
        st.header("🎤 Voice Settings")
        voice_enabled = st.checkbox("Enable Voice Interface", value=st.session_state.voice_enabled)
        st.session_state.voice_enabled = voice_enabled
        
        if voice_enabled:
            st.info("Voice interface is active. Click the microphone button to speak.")
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("💬 Chat Interface")
        
        # Voice input using Streamlit's built-in audio input
        if st.session_state.voice_enabled:
            st.subheader("🎤 Voice Input")
            audio_value = st.audio_input("Record a voice message", key="voice_input")
            
            if audio_value:
                st.audio(audio_value)
                
                # Transcribe the audio
                with st.spinner("Transcribing your voice..."):
                    transcribed_text = voice_interface.transcribe_audio(audio_value)
                    if transcribed_text:
                        st.session_state.current_query = transcribed_text
                        st.success(f"Transcribed: {transcribed_text}")
                    else:
                        st.error("Transcription failed. Please try again.")
        
        # Text input
        user_input = st.text_input(
            "Ask me about your CRM data:",
            value=st.session_state.get('current_query', ''),
            placeholder="e.g., 'Show me high priority leads' or 'What deals are closing this month?'",
            key="user_input"
        )
        
        # Clear the current query after use
        if 'current_query' in st.session_state:
            del st.session_state.current_query
        
        # Send button
        if st.button("Send", key="send_button") and user_input:
            # Get CRM context
            with st.spinner("Analyzing CRM data..."):
                crm_context = crm_manager.fetch_crm_context(user_input)
            
            # Generate AI response
            with st.spinner("Generating AI response..."):
                ai_response = chatbot.chat(user_input, crm_context)
            
            # Add to chat history
            st.session_state.chat_history.append({
                'user': user_input,
                'assistant': ai_response,
                'context': crm_context,
                'timestamp': datetime.now()
            })
            
            # Clear input
            st.rerun()
        
        # Display chat history
        st.subheader("💭 Conversation History")
        for i, chat in enumerate(reversed(st.session_state.chat_history[-5:])):
            # User message
            st.markdown(f"""
            <div class="chat-message user-message">
                <strong>You:</strong> {chat['user']}
                <br><small>{chat['timestamp'].strftime('%H:%M:%S')}</small>
            </div>
            """, unsafe_allow_html=True)
            
            # CRM Context (if relevant)
            if chat['context']['customers'] or chat['context']['interactions'] or chat['context']['sales']:
                st.markdown("**📊 Relevant CRM Data:**")
                
                if chat['context']['customers']:
                    st.markdown("**Customers:**")
                    for customer in chat['context']['customers'][:2]:
                        st.markdown(f"""
                        <div class="crm-context">
                            👤 {customer['name']} ({customer['company']}) - {customer['status']} - Priority: {customer['priority']}
                        </div>
                        """, unsafe_allow_html=True)
                
                if chat['context']['interactions']:
                    st.markdown("**Recent Interactions:**")
                    for interaction in chat['context']['interactions'][:2]:
                        st.markdown(f"""
                        <div class="crm-context">
                            📞 {interaction['customer_name']}: {interaction['interaction_type']} - {interaction['outcome']}
                        </div>
                        """, unsafe_allow_html=True)
                
                if chat['context']['sales']:
                    st.markdown("**Sales Opportunities:**")
                    for sale in chat['context']['sales'][:2]:
                        st.markdown(f"""
                        <div class="crm-context">
                            💰 {sale['deal_name']}: ${sale['value']:,.0f} ({sale['stage']}) - {sale['probability']}% probability
                        </div>
                        """, unsafe_allow_html=True)
            
            # Assistant response
            st.markdown(f"""
            <div class="chat-message assistant-message">
                <strong>AI Assistant:</strong> {chat['assistant']}
            </div>
            """, unsafe_allow_html=True)
            
            # Voice output button
            if st.session_state.voice_enabled:
                if st.button(f"🔊 Play Response", key=f"tts_{i}"):
                    with st.spinner("Generating speech..."):
                        audio_bytes = voice_interface.text_to_speech(chat['assistant'])
                        if audio_bytes:
                            st.audio(audio_bytes, format="audio/mp3")
                            st.success("Audio generated! Click the play button above to listen.")
                        else:
                            st.error("Failed to generate audio")
            
            st.divider()
    
    with col2:
        st.header("📈 Quick Stats")
        
        # Get quick stats
        try:
            conn = crm_manager.get_connection()
            
            # Customer status breakdown
            status_df = pd.read_sql_query("""
                SELECT status, COUNT(*) as count
                FROM customers
                GROUP BY status
            """, conn)
            
            st.subheader("Customer Status")
            for _, row in status_df.iterrows():
                st.metric(row['status'].title(), row['count'])
            
            # Sales pipeline
            pipeline_df = pd.read_sql_query("""
                SELECT stage, COUNT(*) as count, SUM(value) as total_value
                FROM sales
                GROUP BY stage
            """, conn)
            
            st.subheader("Sales Pipeline")
            for _, row in pipeline_df.iterrows():
                st.metric(f"{row['stage'].title()} Deals", f"{row['count']} (${row['total_value']:,.0f})")
            
            # Recent activity
            recent_df = pd.read_sql_query("""
                SELECT c.name, i.interaction_type, i.date
                FROM interactions i
                JOIN customers c ON i.customer_id = c.id
                ORDER BY i.date DESC
                LIMIT 5
            """, conn)
            
            st.subheader("Recent Activity")
            for _, row in recent_df.iterrows():
                st.caption(f"📞 {row['name']} - {row['interaction_type']} ({row['date']})")
            
            conn.close()
            
        except Exception as e:
            st.error(f"Error loading stats: {e}")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>🤖 CRM AI Assistant | Powered by DeepSeek + RAG + Voice Interface</p>
        <p><small>Demo showcasing AI-powered CRM assistance with voice-first interactions</small></p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    # Check if database exists, create if not
    if not os.path.exists('crm_demo.db'):
        st.info("Setting up database...")
        import subprocess
        subprocess.run(['python', 'database_setup.py'])
        st.success("Database setup complete!")
        st.rerun()
    
    main()
