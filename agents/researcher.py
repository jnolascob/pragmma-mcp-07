from crewai import Agent, Task
from openai import OpenAI
import os

class ResearcherAgent:
   """Agente encargado de buscar información"""
  
   def __init__(self, mcp_coordinator):
       self.mcp = mcp_coordinator
       self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
      
       self.agent = Agent(
           role="Investigador",
           goal="Buscar información relevante sobre temas específicos",
           backstory="Experto en investigación y análisis de información",
           verbose=True,
           allow_delegation=False
       )
  
   def search(self, query: str) -> str:
       """Busca información usando OpenAI"""
       self.mcp.log_action("researcher", "search_started", {"query": query})
      
       response = self.client.chat.completions.create(
           model="gpt-4o-mini",
           messages=[
               {"role": "system", "content": "Eres un investigador experto. Proporciona información detallada y precisa."},
               {"role": "user", "content": f"Busca información sobre: {query}"}
           ],
           temperature=0.7,
           max_tokens=1000
       )
      
       result = response.choices[0].message.content
       self.mcp.log_action("researcher", "search_completed", {"result_length": len(result)})
      
       return result