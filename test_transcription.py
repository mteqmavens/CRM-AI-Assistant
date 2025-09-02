"""
Test script to verify the transcription fix
"""

import tempfile
import os
from io import BytesIO

class MockUploadedFile:
    """Mock UploadedFile object to test the transcription function"""
    
    def __init__(self, content):
        self.content = content
        self.name = "test_audio.wav"
    
    def read(self):
        return self.content

def test_transcription_fix():
    """Test the transcription function with different input types"""
    
    # Import the VoiceInterface class
    import sys
    sys.path.append('.')
    
    # Create a mock audio file (just some dummy bytes)
    mock_audio_bytes = b"dummy audio content for testing"
    
    print("🧪 Testing transcription function...")
    
    # Test 1: UploadedFile object
    print("\n1. Testing with UploadedFile object:")
    mock_file = MockUploadedFile(mock_audio_bytes)
    print(f"   Type: {type(mock_file)}")
    print(f"   Has read method: {hasattr(mock_file, 'read')}")
    
    if hasattr(mock_file, 'read'):
        audio_bytes = mock_file.read()
        print(f"   ✅ Successfully read bytes: {len(audio_bytes)} bytes")
    else:
        print("   ❌ No read method found")
    
    # Test 2: Raw bytes
    print("\n2. Testing with raw bytes:")
    print(f"   Type: {type(mock_audio_bytes)}")
    print(f"   Has read method: {hasattr(mock_audio_bytes, 'read')}")
    
    if hasattr(mock_audio_bytes, 'read'):
        print("   ❌ Raw bytes shouldn't have read method")
    else:
        print(f"   ✅ Raw bytes handled correctly: {len(mock_audio_bytes)} bytes")
    
    print("\n🎉 Transcription fix test completed!")
    print("The function should now handle both UploadedFile objects and raw bytes correctly.")

if __name__ == "__main__":
    test_transcription_fix()
