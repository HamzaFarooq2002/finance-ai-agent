"""
Finance AI Agent
Author: Hamza Farooq
Description: Tool-augmented financial analysis agent using Gemini API.
"""



import os
from dotenv import load_dotenv
from google.genai import Client
from google.genai import types

from finance_tools import (
    calculate_net_profit,
    calculate_profit_margin,
    calculate_debt_to_equity,
    calculate_roi
)

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Create client
client = Client(api_key=api_key)

# Create chat session
chat = client.chats.create(
    model='gemini-2.5-flash',
    config=types.GenerateContentConfig(
        tools=[
            calculate_net_profit,
            calculate_profit_margin,
            calculate_debt_to_equity,
            calculate_roi
        ],
    ),
)

SYSTEM_PROMPT = """
You are an Expert financial analyst.
Always use tools for calculations.
Return clean, structured financial analysis.
Round percentages to 2 decimal places.
"""

while True:
    user_input = input("\nAsk a financial question (or type 'exit'): ")

    if user_input.lower() == "exit":
        break

    response = chat.send_message(SYSTEM_PROMPT + "\nUser Query: " + user_input)

    print("\nAgent Response:")
    print(response.text)
