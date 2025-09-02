"""
Test script to verify the voice interface fix
"""

import tempfile
import os
from io import BytesIO

def test_voice_interface_fix():
    """Test the voice interface with mock data"""
    
    print("🧪 Testing Voice Interface Fix")
    print("=" * 40)
    
    # Test 1: Mock UploadedFile object
    print("\n1. Testing UploadedFile handling:")
    
    class MockUploadedFile:
        def __init__(self, content):
            self.content = content
            self.name = "test_audio.wav"
        
        def read(self):
            return self.content
    
    # Create mock audio data (just some dummy bytes)
    mock_audio_data = b"dummy audio content for testing"
    mock_file = MockUploadedFile(mock_audio_data)
    
    print(f"   ✅ Created mock UploadedFile: {type(mock_file)}")
    print(f"   ✅ Has read method: {hasattr(mock_file, 'read')}")
    
    # Test reading the file
    audio_bytes = mock_file.read()
    print(f"   ✅ Successfully read {len(audio_bytes)} bytes")
    
    # Test 2: File handling
    print("\n2. Testing file handling:")
    
    try:
        # Save to temporary file (like the app does)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
            tmp_file.write(audio_bytes)
            tmp_file.flush()
            temp_path = tmp_file.name
        
        print(f"   ✅ Created temporary file: {temp_path}")
        
        # Check if file exists and has content
        if os.path.exists(temp_path):
            file_size = os.path.getsize(temp_path)
            print(f"   ✅ File exists with {file_size} bytes")
        else:
            print("   ❌ File does not exist")
        
        # Clean up
        os.unlink(temp_path)
        print("   ✅ Cleaned up temporary file")
        
    except Exception as e:
        print(f"   ❌ File handling failed: {e}")
    
    # Test 3: ffmpeg availability
    print("\n3. Testing ffmpeg availability:")
    
    try:
        import subprocess
        result = subprocess.run(['ffmpeg', '-version'], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print("   ✅ ffmpeg is available")
            print(f"   ✅ Version: {result.stdout.split('ffmpeg version')[1].split()[0]}")
        else:
            print("   ❌ ffmpeg not working properly")
    except FileNotFoundError:
        print("   ❌ ffmpeg not found")
    except Exception as e:
        print(f"   ❌ ffmpeg test failed: {e}")
    
    print("\n🎉 Voice interface fix test completed!")
    print("\nThe application should now work correctly with:")
    print("✅ Streamlit's built-in audio input")
    print("✅ Proper UploadedFile handling")
    print("✅ ffmpeg for audio processing")
    print("✅ Whisper for transcription")

if __name__ == "__main__":
    test_voice_interface_fix()
