from crewai import Agent
from openai import OpenAI
import os

class DecisionMakerAgent:
   """Agente encargado de tomar decisiones"""
  
   def __init__(self, mcp_coordinator):
       self.mcp = mcp_coordinator
       self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
      
       self.agent = Agent(
           role="Tomador de Decisiones",
           goal="Analizar información y proporcionar recomendaciones accionables",
           backstory="Estratega con amplia experiencia en análisis y toma de decisiones",
           verbose=True,
           allow_delegation=False
       )
  
   def decide(self, summary: str, context: str) -> str:
       """Toma decisiones basadas en el resumen"""
       self.mcp.log_action("decision_maker", "decision_started", {"context": context})
      
       response = self.client.chat.completions.create(
           model="gpt-4o-mini",
           messages=[
               {"role": "system", "content": "Eres un estratega experto. Proporciona recomendaciones claras y accionables."},
               {"role": "user", "content": f"Contexto: {context}\n\nResumen:\n{summary}\n\nProporciona 3 recomendaciones específicas."}
           ],
           temperature=0.6,
           max_tokens=600
       )
      
       result = response.choices[0].message.content
       self.mcp.log_action("decision_maker", "decision_completed", {"recommendations": result})
      
       return result