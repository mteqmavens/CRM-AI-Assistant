"""
Test script for the new Streamlit voice interface
"""

import streamlit as st
import tempfile
import os

def test_voice_interface():
    """Test the voice interface components"""
    st.title("🎤 Voice Interface Test")
    
    st.write("This is a simple test of the voice interface components.")
    
    # Test audio input
    st.subheader("Audio Input Test")
    audio_value = st.audio_input("Record a test message", key="test_audio")
    
    if audio_value:
        st.audio(audio_value)
        st.success("✅ Audio input working!")
        
        # Show audio info
        if hasattr(audio_value, 'read'):
            # It's an UploadedFile object
            audio_bytes = audio_value.read()
            st.write(f"Audio size: {len(audio_bytes)} bytes")
            st.write(f"Audio type: {type(audio_value)} (UploadedFile)")
        else:
            st.write(f"Audio size: {len(audio_value)} bytes")
            st.write(f"Audio type: {type(audio_value)}")
    else:
        st.info("Click the microphone button to test audio input")
    
    # Test audio output
    st.subheader("Audio Output Test")
    if st.button("Generate Test Audio"):
        try:
            from gtts import gTTS
            import io
            
            # Generate test audio
            tts = gTTS(text="This is a test of the text to speech functionality.", lang='en')
            
            # Save to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
                tts.save(tmp_file.name)
                
                # Read the audio file
                with open(tmp_file.name, 'rb') as audio_file:
                    audio_bytes = audio_file.read()
                
                # Clean up
                os.unlink(tmp_file.name)
            
            # Play the audio
            st.audio(audio_bytes, format="audio/mp3")
            st.success("✅ Audio output working!")
            
        except Exception as e:
            st.error(f"❌ Audio output failed: {e}")

if __name__ == "__main__":
    test_voice_interface()
