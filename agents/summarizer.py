from crewai import Agent
from openai import OpenAI
import os

class SummarizerAgent:
    """Agente encargado de resumir información"""
    
    def __init__(self, mcp_coordinator):
        self.mcp = mcp_coordinator
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        self.agent = Agent(
            role="Resumidor",
            goal="Crear resúmenes concisos y claros de información compleja",
            backstory="Especialista en síntesis y comunicación efectiva",
            verbose=True,
            allow_delegation=False
        )
    
    def summarize(self, text: str) -> str:
        """Resume el texto proporcionado"""
        self.mcp.log_action("summarizer", "summarize_started", {"text_length": len(text)})
        
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Eres un experto en crear resúmenes concisos. Resume la información en 3-5 puntos clave."},
                {"role": "user", "content": f"Resume esta información:\n\n{text}"}
            ],
            temperature=0.5,
            max_tokens=500
        )
        
        result = response.choices[0].message.content
        self.mcp.log_action("summarizer", "summarize_completed", {"summary_length": len(result)})
        
        return result