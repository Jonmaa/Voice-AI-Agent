"""
Use pyttsx3 - A library that uses the operating system's voice engines.
- 100% OFFLINE (no internet needed)
- FREE (uses system voices)
- Very FAST (no network latency)
- Voices sound more "robotic" than paid alternatives
- Less expressive than alternatives like ElevenLabs
"""

import pyttsx3


class VoiceSynthesizer:
    """
    Class that converts text to speech.
    
    Basic usage:
        synth = VoiceSynthesizer()
        synth.speak("Hello, how are you?")
    """
    
    def __init__(self, rate: int = 150, volume: float = 1.0):
        """
        Initialize the voice synthesizer.
        
        Args:
            rate: Speech speed (words per minute)
                  - 100 = slow
                  - 150 = normal
                  - 200 = fast
            volume: Volume from 0.0 to 1.0
        """
        print("🔄 Initializing voice synthesizer...")
        
        # Store default settings
        self._default_rate = rate
        self._default_volume = volume
        
        # Create the TTS engine
        self.engine = pyttsx3.init()
        
        # Configure speed
        self.engine.setProperty('rate', rate)
        
        # Configure volume
        self.engine.setProperty('volume', volume)
        
        # Try to select an English voice
        self._set_english_voice()
        
        print("✅ Voice synthesizer ready!")
    
    def _set_english_voice(self, silent: bool = False):
        """
        Attempts to configure an English voice.
        If not found, uses the default voice.
        
        Args:
            silent: If True, don't print messages
        """
        voices = self.engine.getProperty('voices')
        
        # Look for a voice containing "english"
        for voice in voices:
            if 'english' in voice.name.lower():
                self.engine.setProperty('voice', voice.id)
                if not silent:
                    print(f"   📢 Using voice: {voice.name}")
                return
        
        # If English not found, show available voices
        if not silent:
            print("   ⚠️ English voice not found, using default voice")
            print(f"   📢 Available voices: {[v.name for v in voices]}")
    
    def speak(self, text: str):
        """
        Convert text to speech and play it.
        
        Args:
            text: The text you want it to say
        """
        if not text or not text.strip():
            return
            
        print(f"🔊 Speaking: '{text[:100]}{'...' if len(text) > 100 else ''}'")
        
        try:
            # Ensure we have a fresh engine before speaking
            self._reinit_engine()
            
            # say() adds the text to the playback queue
            self.engine.say(text)
            
            # runAndWait() executes the queue and waits for completion
            self.engine.runAndWait()
        except Exception as e:
            print(f"⚠️ TTS error: {e}")
            # Force reinit on error
            self._reinit_engine()
    
    def _reinit_engine(self):
        """Reinitialize the TTS engine to avoid Windows issues."""
        try:
            self.engine.stop()
        except:
            pass
        
        try:
            del self.engine
        except:
            pass
        
        # Create fresh engine with stored default settings
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', self._default_rate)
            self.engine.setProperty('volume', self._default_volume)
            self._set_english_voice(silent=True)
        except Exception as e:
            print(f"⚠️ Engine reinit error: {e}")
    
    def set_rate(self, rate: int):
        """
        Change the speech speed.
        
        Args:
            rate: Words per minute (100-200 is normal)
        """
        self.engine.setProperty('rate', rate)
    
    def set_volume(self, volume: float):
        """
        Change the volume.
        
        Args:
            volume: From 0.0 (silence) to 1.0 (maximum)
        """
        self.engine.setProperty('volume', volume)
    
    def list_voices(self):
        """
        Show all available voices in the system.
        Useful to know which voices you can use.
        """
        voices = self.engine.getProperty('voices')
        print("\n🎤 Available voices:")
        print("-" * 40)
        for i, voice in enumerate(voices):
            print(f"  {i+1}. {voice.name}")
            print(f"     ID: {voice.id}")
            print(f"     Languages: {voice.languages}")
            print()



# TEST CODE
if __name__ == "__main__":
    print("=" * 50)
    print("VOICE SYNTHESIZER TEST")
    print("=" * 50)
    
    synth = VoiceSynthesizer()
    
    # Show available voices
    synth.list_voices()
    
    # Test the voice
    print("\n🔊 Playing test message...")
    synth.speak("Hello, I am your artificial intelligence assistant. How can I help you today?")
    
    print("\n✅ Test completed!")
