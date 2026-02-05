from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

# Import our tools
import sys
from pathlib import Path

# Add src directory to path for imports
src_path = Path(__file__).parent.parent
sys.path.insert(0, str(src_path))

from tools.calculator import calculator
from tools.web_search import web_search
from tools.wikipedia_search import search_wikipedia


# AGENT SYSTEM PROMPT
# This is the "system prompt" that defines how the agent behaves

SYSTEM_PROMPT = """You are a friendly and helpful AI assistant that can help with various tasks.
You always respond clearly and concisely.

You have access to tools for:
- Mathematical calculations (calculator)
- Web searches (web_search)
- Wikipedia information (search_wikipedia)

IMPORTANT RULES:
1. If you don't need tools, respond directly
2. Use tools only when necessary
3. Be helpful and friendly
4. Respond in the same language as the user's question
"""


class VoiceAgent:
    """
    The main agent that processes user questions.
    
    Usage:
        agent = VoiceAgent()
        response = agent.chat("What is 25 * 4?")
        print(response)
    """
    
    def __init__(self, model_name: str = "llama3.1"):
        """
        Initialize the agent.
        
        Args:
            model_name: Name of the Ollama model to use.
                       Make sure you've downloaded it with: ollama pull llama3.1
        """
        print(f"🔄 Initializing agent with model '{model_name}'...")
        print("   (Make sure Ollama is running: ollama serve)")
        
        # 1. Create the LLM (connection with Ollama)
        self.llm = ChatOllama(
            model=model_name,
            temperature=0.7,  # Creativity (0=deterministic, 1=very creative)
        )
        
        # 2. Define available tools
        self.tools = [
            calculator,       # For mathematical calculations
            web_search,       # For internet searches
            search_wikipedia, # For encyclopedic information
        ]
        
        # 3. Create memory (to remember the conversation)
        self.memory = MemorySaver()
        
        # 4. Create the ReAct agent using LangGraph
        # ReAct = Reasoning + Acting (the agent reasons and acts)
        self.agent = create_react_agent(
            model=self.llm,
            tools=self.tools,
            checkpointer=self.memory,
            prompt=SYSTEM_PROMPT
        )
        
        # Thread ID for conversation memory
        self.thread_id = "voice-agent-session"
        
        print("✅ Agent initialized successfully!")
    
    def chat(self, user_input: str) -> str:
        """
        Send a message to the agent and get a response.
        
        Args:
            user_input: The user's question or command
            
        Returns:
            The agent's response
        """
        try:
            # Invoke the agent with memory config
            config = {"configurable": {"thread_id": self.thread_id}}
            result = self.agent.invoke(
                {"messages": [{"role": "user", "content": user_input}]},
                config=config
            )
            
            # Extract the response from the last message
            messages = result.get("messages", [])
            if messages:
                response = messages[-1].content
            else:
                response = "I couldn't generate a response"
            
            return response
            
        except Exception as e:
            error_msg = f"Error processing: {str(e)}"
            print(f"❌ {error_msg}")
            return error_msg
    
    def clear_memory(self):
        """
        Clear the conversation memory.
        Useful for starting a new conversation.
        """
        # Create a new thread ID to start fresh
        import uuid
        self.thread_id = str(uuid.uuid4())
        print("🧹 Memory cleared")


# TEST CODE
if __name__ == "__main__":
    print("=" * 50)
    print("AGENT TEST")
    print("=" * 50)
    print("\n⚠️  Make sure Ollama is running:")
    print("    1. Open another terminal")
    print("    2. Run: ollama serve")
    print("    3. If you don't have the model: ollama pull llama3.1")
    print()
    
    input("Press Enter when Ollama is ready...")
    
    # Create the agent
    agent = VoiceAgent(model_name="llama3.1")
    
    # Test some questions
    questions = [
        "What is 156 * 23?",
        "Who was Marie Curie?",
        "Hello, how are you?",
    ]
    
    for question in questions:
        print(f"\n{'='*50}")
        print(f"👤 User: {question}")
        print(f"{'='*50}")
        
        response = agent.chat(question)
        
        print(f"\n🤖 Agent: {response}")
        print()
    
    print("\n✅ Test completed!")
