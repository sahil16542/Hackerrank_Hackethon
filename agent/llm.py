import requests

def call_ollama(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        return response.json()["response"]

    except Exception as e:
        return """{
            "status": "escalated",
            "product_area": "unknown",
            "response": "LLM failed. Escalating to human support.",
            "justification": "Ollama error",
            "request_type": "invalid"
        }"""