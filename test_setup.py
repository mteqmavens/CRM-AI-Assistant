"""
Test script to verify CRM chatbot setup
"""

import sys
import importlib
import sqlite3
import os

def test_imports():
    """Test if all required packages can be imported"""
    print("🧪 Testing package imports...")
    
    required_packages = [
        'streamlit',
        'ollama', 
        'whisper',
        'pyttsx3',
        'gtts',
        'pandas',
        'numpy',
        'sklearn'
    ]
    
    failed_imports = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"  ✅ {package}")
        except ImportError as e:
            print(f"  ❌ {package}: {e}")
            failed_imports.append(package)
    
    return failed_imports

def test_database():
    """Test database connection and data"""
    print("\n🗄️  Testing database...")
    
    if not os.path.exists('crm_demo.db'):
        print("  ❌ Database file not found. Run database_setup.py first.")
        return False
    
    try:
        conn = sqlite3.connect('crm_demo.db')
        cursor = conn.cursor()
        
        # Test tables exist
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [row[0] for row in cursor.fetchall()]
        expected_tables = ['customers', 'interactions', 'sales']
        
        for table in expected_tables:
            if table in tables:
                cursor.execute(f"SELECT COUNT(*) FROM {table}")
                count = cursor.fetchone()[0]
                print(f"  ✅ {table}: {count} records")
            else:
                print(f"  ❌ {table}: table not found")
                return False
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"  ❌ Database error: {e}")
        return False

def test_ollama():
    """Test Ollama connection and model"""
    print("\n🧠 Testing Ollama...")
    
    try:
        import ollama
        
        # Test if Ollama is running
        models = ollama.list()
        
        # Handle different response formats
        if hasattr(models, 'models'):
            model_list = models.models
            model_count = len(model_list)
        elif isinstance(models, dict) and 'models' in models:
            model_list = models['models']
            model_count = len(model_list)
        elif isinstance(models, list):
            model_list = models
            model_count = len(model_list)
        else:
            model_list = []
            model_count = 0
            
        print(f"  ✅ Ollama connected, {model_count} models available")
        
        # Check for DeepSeek model
        model_names = []
        for model in model_list:
            if hasattr(model, 'name'):
                model_names.append(model.name)
            elif isinstance(model, dict):
                model_names.append(model.get('name', ''))
            else:
                model_names.append(str(model))
                
        if any('deepseek' in name.lower() for name in model_names):
            print("  ✅ DeepSeek model found")
            return True
        else:
            print("  ⚠️  DeepSeek model not found. Run: ollama pull deepseek-r1:1.5b")
            return False
            
    except Exception as e:
        print(f"  ❌ Ollama error: {e}")
        print("  💡 Make sure Ollama is running: ollama serve")
        return False

def test_voice_components():
    """Test voice-related components"""
    print("\n🎤 Testing voice components...")
    
    # Test Whisper
    try:
        import whisper
        print("  ✅ Whisper imported successfully")
    except Exception as e:
        print(f"  ❌ Whisper error: {e}")
    
    # Test TTS
    try:
        import gtts
        print("  ✅ gTTS imported successfully")
    except Exception as e:
        print(f"  ❌ gTTS error: {e}")
    
    # Note: PyAudio no longer needed with Streamlit's built-in audio input
    print("  ✅ Using Streamlit's built-in audio input (no PyAudio needed)")

def main():
    """Run all tests"""
    print("🤖 CRM Chatbot Setup Test")
    print("=" * 40)
    
    # Test imports
    failed_imports = test_imports()
    
    # Test database
    db_ok = test_database()
    
    # Test Ollama
    ollama_ok = test_ollama()
    
    # Test voice components
    test_voice_components()
    
    # Summary
    print("\n📋 Test Summary")
    print("=" * 40)
    
    if not failed_imports and db_ok and ollama_ok:
        print("🎉 All tests passed! Your setup is ready.")
        print("\n🚀 To run the application:")
        print("   streamlit run app.py")
    else:
        print("⚠️  Some tests failed. Please fix the issues above.")
        
        if failed_imports:
            print(f"\n📦 Install missing packages:")
            print(f"   pip install {' '.join(failed_imports)}")
        
        if not db_ok:
            print("\n🗄️  Set up database:")
            print("   python3 database_setup.py")
        
        if not ollama_ok:
            print("\n🧠 Set up Ollama:")
            print("   ollama serve")
            print("   ollama pull deepseek-r1:1.5b")

if __name__ == "__main__":
    main()
