import os
from dotenv import load_dotenv
import google.generativeai as genai
from langgraph.graph import StateGraph, END

# Load environment variables
load_dotenv()

# Configure Google AI with API key from environment
api_key = os.getenv('GOOGLE_API_KEY')
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in environment variables. Please check your .env file.")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-1.5-flash")

# Define Nodes
def classify_node(state):
    user_input = state["input"]
    if "sanitation" in user_input.lower():
        state["__next__"] = "sanitation_agent"
    else:
        state["__next__"] = "water_agent"
    return state

def route_classifier(state):
    user_input = state["input"]
    if "sanitation" in user_input.lower():
        return "sanitation_agent"
    return "water_agent"

def water_agent(state):
    user_input = state["input"]
    prompt = f"""Provide structured, concise water conservation advice for: {user_input}

Format your response EXACTLY as follows using only bullet points (•) and no other symbols:

Key Points:
• [3-5 most important actionable tips]

Quick Actions:
• [2-3 immediate steps they can take]

Impact:
• [Brief explanation of why these matter]

Important: Use only bullet points (•) for lists. Do not use asterisks (*), dashes (-), or any other symbols. Keep each section brief and focus only on the most essential information."""
    
    response = model.generate_content(prompt)
    state["response"] = response.text
    return state

def sanitation_agent(state):
    user_input = state["input"]
    prompt = f"""Provide structured, concise sanitation advice for: {user_input}

Format your response EXACTLY as follows using only bullet points (•) and no other symbols:

Key Points:
• [3-5 most important actionable tips]

Quick Actions:
• [2-3 immediate steps they can take]

Impact:
• [Brief explanation of why these matter]

Important: Use only bullet points (•) for lists. Do not use asterisks (*), dashes (-), or any other symbols. Keep each section brief and focus only on the most essential information."""
    
    response = model.generate_content(prompt)
    state["response"] = response.text
    return state

def create_state(user_input):
    return {"input": user_input, "response": ""}

# Build Graph
from typing import TypedDict

class State(TypedDict):
    input: str
    response: str

graph = StateGraph(State)
graph.add_node("classifier", classify_node)
graph.add_node("water_agent", water_agent)
graph.add_node("sanitation_agent", sanitation_agent)

graph.set_entry_point("classifier")
graph.add_conditional_edges("classifier", route_classifier)
graph.add_edge("water_agent", END)
graph.add_edge("sanitation_agent", END)

chatbot = graph.compile()
