import sys
from pathlib import Path

# Add src directory to path
src_path = Path(__file__).parent
sys.path.insert(0, str(src_path))

from speech.transcriber import VoiceTranscriber
from speech.synthesizer import VoiceSynthesizer
from agent.agent import VoiceAgent


def print_banner():
    """Display the welcome banner."""
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║   🎙️  VOICE AI AGENT                                      ║
    ║                                                           ║
    ║   Your AI voice assistant, 100% free and local           ║
    ║                                                           ║
    ║   Technologies:                                           ║
    ║   • Whisper (Speech-to-Text)                              ║
    ║   • Ollama + Llama 3 (LLM)                                ║
    ║   • LangChain (Agents)                                    ║
    ║   • pyttsx3 (Text-to-Speech)                              ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_help():
    """Display command help."""
    help_text = """
    📋 COMMANDS:
    ─────────────────────────────────────
    • Press ENTER to speak (5 seconds recording)
    • Type 'text' to switch to text mode
    • Type 'voice' to switch back to voice mode
    • Type 'exit' or 'quit' to terminate
    • Type 'help' to see this help
    ─────────────────────────────────────
    """
    print(help_text)


class VoiceAssistant:
    """
    Main class that orchestrates the entire system.
    
    Combines:
    - Voice transcriber (Whisper)
    - AI Agent (LangChain + Ollama)
    - Voice synthesizer (pyttsx3)
    """
    
    def __init__(
        self,
        whisper_model: str = "base",
        llm_model: str = "llama3.1",
        use_voice_output: bool = True
    ):
        """
        Initialize the assistant.
        
        Args:
            whisper_model: Whisper model ("tiny", "base", "small", "medium")
            llm_model: Ollama model ("llama3", "mistral", etc.)
            use_voice_output: If True, responds with voice. If False, text only.
        """
        print("\n🔄 Initializing Voice AI Agent...\n")
        
        # Initialize components
        self.transcriber = VoiceTranscriber(model_name=whisper_model)
        self.agent = VoiceAgent(model_name=llm_model)
        
        self.use_voice_output = use_voice_output
        if use_voice_output:
            self.synthesizer = VoiceSynthesizer()
        else:
            self.synthesizer = None
        
        print("\n✅ Voice AI Agent ready to use!\n")
    
    def process_voice_input(self, duration: int = 5) -> str:
        """
        Listen by voice and process the request.
        
        Args:
            duration: Recording seconds
            
        Returns:
            The agent's response
        """
        # 1. Listen and transcribe
        user_text = self.transcriber.listen_and_transcribe(duration=duration)
        
        if not user_text.strip():
            return "I didn't hear anything. Can you repeat?"
        
        print(f"\n👤 You said: {user_text}")
        
        # 2. Process with the agent
        response = self.agent.chat(user_text)
        
        # 3. Speak the response (if enabled)
        if self.use_voice_output and self.synthesizer:
            self.synthesizer.speak(response)
        
        return response
    
    def process_text_input(self, text: str) -> str:
        """
        Process text input (without voice).
        
        Args:
            text: User's text
            
        Returns:
            The agent's response
        """
        response = self.agent.chat(text)
        
        if self.use_voice_output and self.synthesizer:
            self.synthesizer.speak(response)
        
        return response
    
    def run_interactive(self):
        """
        Run the assistant in interactive mode.
        The user can switch between voice and text modes.
        """
        print_banner()
        print_help()
        
        mode = "voice"  # Start in voice mode
        
        print(f"🎤 Current mode: VOICE")
        print("   (Press Enter to speak, or type a command)\n")
        
        while True:
            try:
                user_input = input(">>> ").strip().lower()
                
                # Special commands
                if user_input in ['exit', 'quit', 'q']:
                    print("\n👋 Goodbye!")
                    if self.synthesizer:
                        self.synthesizer.speak("Goodbye!")
                    break
                
                elif user_input in ['help', 'h']:
                    print_help()
                    continue
                
                elif user_input == 'text':
                    mode = "text"
                    print("📝 Switched to TEXT mode. Type your questions.")
                    continue
                
                elif user_input == 'voice':
                    mode = "voice"
                    print("🎤 Switched to VOICE mode. Press Enter to speak.")
                    continue
                
                # Process based on mode
                if mode == "voice" and user_input == "":
                    # Voice mode: record and process
                    response = self.process_voice_input(duration=5)
                    print(f"\n🤖 Agent: {response}\n")
                
                elif user_input != "":
                    # There's written text: process it directly
                    response = self.process_text_input(user_input)
                    print(f"\n🤖 Agent: {response}\n")
                
                else:
                    print("(Press Enter to speak or type something)")
                    
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}\n")


# ============================================
# ENTRY POINT
# ============================================
if __name__ == "__main__":
    import argparse
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(description="Voice AI Agent")
    parser.add_argument(
        "--whisper-model",
        type=str,
        default="base",
        choices=["tiny", "base", "small", "medium", "large"],
        help="Whisper model to use (default: base)"
    )
    parser.add_argument(
        "--llm-model",
        type=str,
        default="llama3.1",
        help="Ollama model to use (default: llama3.1)"
    )
    parser.add_argument(
        "--no-voice",
        action="store_true",
        help="Disable voice response"
    )
    
    args = parser.parse_args()
    
    # Create and run the assistant
    assistant = VoiceAssistant(
        whisper_model=args.whisper_model,
        llm_model=args.llm_model,
        use_voice_output=not args.no_voice
    )
    
    assistant.run_interactive()
