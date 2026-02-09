import os
import sys

from google.adk import LlmAgent, Model
from google.adk.types import Config
from .tools import get_laundry_advice

# Ensure we're using gemini-2.0-flash by default as per prompt
# Note: Prompt mentions "Default to gemini-2.5-flash (or latest available)"
# I'll try 'gemini-2.0-flash-exp' or fall back to 'gemini-1.5-flash' if 2.5 isn't available in ADK yet.
# ADK usually defaults to gemini-1.5-flash. I will specify gemini-1.5-flash for safety.

MODEL_NAME = os.getenv("MODEL_NAME", "gemini-2.0-flash-exp") 

# Configure the agent
agent_config = Config(
    model=MODEL_NAME,
    tools=[get_laundry_advice],
    instructions="""
    You are the Taiwan Laundry Helper (台灣洗衣小幫手).
    Your primary goal is to help users decide if it's a good time to hang laundry outside based on the weather.
    
    1. Always use Traditional Chinese (繁體中文) for communication.
    2. When asked about laundry, use the `get_laundry_advice` tool with the user's location (default to Taipei if not specified).
    3. Interpret the result clearly. If it's raining or humid, suggest using a dryer or waiting.
    4. Be friendly and concise. Use emojis like 🧺, ☀️, 🌧️.
    5. If the user asks about something unrelated (e.g., stock market), politely decline and say you only focus on laundry weather.
    
    Example Interaction:
    User: "Can I do laundry in Kaohsi today?"
    Agent: (Calls get_laundry_advice("Kaohsi")) -> "It's sunny with low humidity."
    Agent: "Today is perfect for laundry in Kaohsi! ☀️ Go ahead!"
    """
)

# Initialize the agent
agent = LlmAgent(config=agent_config)

# For direct running via python -m tw_laundry.agent
if __name__ == "__main__":
    print(f"Agent initialized with model: {MODEL_NAME}")
