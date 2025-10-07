import os, json
from typing import List, Dict
from openai import OpenAI
from dotenv import load_dotenv
import re
# ----------------------------------------
# Base LLM Call Function (Mock or Real)
# ----------------------------------------
# Replace this with your real LLM API call, e.g. OpenAI or Gemini.

def call_llm(prompt: str, model: str = "gemini-2.5-pro") -> str:
    """
    Calls the Gemini API (OpenAI-compatible endpoint) with a text prompt.
    Returns the model's text output as a string.
    """
    # Create a Gemini-compatible OpenAI client
    load_dotenv()
    client = OpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful reasoning assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )

        # Extract message text safely
        if response and response.choices:
            return response.choices[0].message.content.strip()
        else:
            return "[Error] No response content."

    except Exception as e:
        return f"[Error calling Gemini API: {e}]"
    

# ----------------------------------------
# Agent Class
# ----------------------------------------

class Planner:
    def plan(self, main_task: str) -> List[str]:
        """Breaks down a task into subtasks."""
        prompt = f"Decompose this high-level task \n{main_task}\n into a JSON list of subtasks of the form 'id': _,\n 'task': '____',\n 'details': '____'"
        response = call_llm(prompt)
        match = re.search(r"```json\s*(.*?)\s*```", response, re.DOTALL)
        #print(match)
        #print(response)
        try:
            subtasks = json.loads(match.group(1))
            if not isinstance(subtasks, list):
                raise ValueError("Planner did not return a list.")
            return subtasks
        except Exception as e:
            print(f"[PlannerAgent] Failed to parse subtasks: {e}")
            return []

# ----------------------------------------
# Coordinator Logic
# ----------------------------------------

