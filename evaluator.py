import os, json
from typing import List, Dict, Any
from openai import OpenAI
# ----------------------------------------
# Base LLM Call Function (Mock or Real)
# ----------------------------------------
# Replace this with your real LLM API call, e.g. OpenAI or Gemini.


def call_llm(prompt: str, model: str = "gemini-2.0-flash") -> str:
    """
    Calls the Gemini API (OpenAI-compatible endpoint) with a text prompt.
    Returns the model's text output as a string.
    """
    # Create a Gemini-compatible OpenAI client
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



#Agent Class

class Evaluator:
    def verify(self, subtask: str, result: str) -> Dict[str, Any]:
        """Evaluates the quality of a solution."""
        prompt = f"Verify if this result fulfills the subtask requirements.\nSubtask: {subtask}\nResult: {result}\nRespond PASS or FAIL."
        verdict = call_llm(prompt)
        return {
            "subtask": subtask,
            "status": verdict.strip().upper(),
            "feedback": "Acceptable" if "PASS" in verdict else "Needs improvement"
        }
    
