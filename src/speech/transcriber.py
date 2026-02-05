"""
🎤 TRANSCRIBER - Converts voice to text using Whisper

WHAT IS WHISPER?
================
Whisper is an AI model created by OpenAI that can:
- Transcribe audio to text in multiple languages
- It's OPEN SOURCE
- Runs LOCALLY on your computer (no internet needed after download)
- It's FREE (no API payment required)

HOW DOES IT WORK?
=================
1. We record audio from the microphone
2. Save it as a temporary file
3. Whisper analyzes the audio and converts it to text
4. We return the transcribed text

AVAILABLE MODELS:
=================
- "tiny"   : Fastest, less accurate (~1GB RAM)
- "base"   : Balance of speed/accuracy (~1GB RAM)
- "small"  : Good accuracy (~2GB RAM)
- "medium" : Very good accuracy (~5GB RAM)
- "large"  : Maximum accuracy (~10GB RAM)
"""

import whisper
import sounddevice as sd
import soundfile as sf
import numpy as np
import tempfile
import os


class VoiceTranscriber:
    """
    Class that handles voice to text transcription.
    
    Basic usage:
        transcriber = VoiceTranscriber()
        text = transcriber.listen_and_transcribe()
        print(f"You said: {text}")
    """
    
    def __init__(self, model_name: str = "base"):
        """
        Initialize the transcriber.
        
        Args:
            model_name: Size of the Whisper model to use.
                       "base" is a good balance between speed and accuracy.
        """
        print(f"🔄 Loading Whisper model '{model_name}'...")
        print("   (This may take a while the first time it downloads)")
        
        # Load the Whisper model
        # First time downloads the model (~140MB for 'base')
        self.model = whisper.load_model(model_name)
        
        print(f"✅ Whisper model loaded successfully!")
        
        # Audio configuration
        self.sample_rate = 16000  # Whisper expects 16kHz audio
        
    def record_audio(self, duration: int = 5) -> np.ndarray:
        """
        Record audio from the microphone.
        
        Args:
            duration: Recording duration in seconds
            
        Returns:
            NumPy array with audio data
        """
        print(f"🎤 Recording {duration} seconds... Speak now!")
        
        # Record audio using the default microphone
        # sounddevice captures audio as an array of numbers
        audio = sd.rec(
            int(duration * self.sample_rate),  # Number of samples
            samplerate=self.sample_rate,        # Sample rate
            channels=1,                          # Mono (single channel)
            dtype=np.float32                     # Data type
        )
        
        # Wait for recording to finish
        sd.wait()
        
        print("✅ Recording completed!")
        
        return audio.flatten()  # Convert to 1D array
    
    def transcribe_audio(self, audio: np.ndarray) -> str:
        """
        Transcribe an audio array to text.
        
        Args:
            audio: NumPy array with audio data
            
        Returns:
            Transcribed text
        """
        print("🔄 Transcribing audio...")
        
        # Whisper needs an audio file, so we save temporarily
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
            temp_path = f.name
            sf.write(temp_path, audio, self.sample_rate)
        
        try:
            # Transcribe using Whisper
            # fp16=False because CPU doesn't support float16
            result = self.model.transcribe(
                temp_path,
                language="en",  # English (change to "es" for Spanish)
                fp16=False
            )
            
            text = result["text"].strip()
            print(f"✅ Transcription: '{text}'")
            
            return text
            
        finally:
            # Clean up temporary file
            os.unlink(temp_path)
    
    def listen_and_transcribe(self, duration: int = 5) -> str:
        """
        Main method: records audio and transcribes it.
        
        Args:
            duration: Recording duration in seconds
            
        Returns:
            Transcribed text of what you said
        """
        audio = self.record_audio(duration)
        text = self.transcribe_audio(audio)
        return text


# TEST CODE
if __name__ == "__main__":
    # If you run this file directly, it performs a test
    print("=" * 50)
    print("VOICE TRANSCRIBER TEST")
    print("=" * 50)
    
    transcriber = VoiceTranscriber(model_name="base")
    
    print("\nReady to test? Press Enter and speak...")
    input()
    
    text = transcriber.listen_and_transcribe(duration=5)
    
    print(f"\n📝 Final result: {text}")
