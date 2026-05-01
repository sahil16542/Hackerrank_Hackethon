# agent/pipeline.py

from agent.retriever import retrieve
from agent.llm import call_ollama
from agent.safety import detect_risk
import json

def build_prompt(ticket, docs):
    docs_text = "\n\n".join(docs)

    return f"""
You are a customer support AI agent.

STRICT RULES:
- Use ONLY the provided documentation
- If answer is not in docs → escalate
- If issue is sensitive → escalate
- Do NOT guess

Ticket:
{ticket}

Relevant Documentation:
{docs_text}

Return ONLY valid JSON:

{{
  "status": "replied or escalated",
  "product_area": "...",
  "response": "...",
  "justification": "...",
  "request_type": "product_issue | feature_request | bug | invalid"
}}
"""

def process_ticket(row):
    ticket = f"{row['Subject']} {row['Issue']}"
    docs = retrieve(ticket)
    
    prompt = build_prompt(ticket, docs)
    
    llm_output = call_ollama(prompt)
    
    try:
        result = json.loads(llm_output)
    except:
        result = {
            "status": "escalated",
            "product_area": "unknown",
            "response": "Unable to process safely. Escalating to human support.",
            "justification": "Invalid model output",
            "request_type": "invalid"
        }
    
    # 🚨 Safety override
    if detect_risk(ticket):
        result["status"] = "escalated"
        result["justification"] = "High-risk issue detected"
    
    return result