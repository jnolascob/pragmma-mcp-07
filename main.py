import os
from dotenv import load_dotenv
from mcp_server import MCPCoordinator
from agents import ResearcherAgent, SummarizerAgent, DecisionMakerAgent
from workflows import MultiAgentWorkflow

def print_separator():
   print("\n" + "="*80 + "\n")

def main():
   # Cargar variables de entorno
   load_dotenv()
  
   # Verificar API key
   if not os.getenv("OPENAI_API_KEY"):
       print("Error: OPENAI_API_KEY no encontrada en .env")
       return
  
   print("🚀 Iniciando Sistema Multi-Agente")
   print_separator()
  
   # Inicializar coordinador MCP
   mcp_coordinator = MCPCoordinator()
   print("✅ Coordinador MCP inicializado")
  
   # Inicializar agentes
   researcher = ResearcherAgent(mcp_coordinator)
   summarizer = SummarizerAgent(mcp_coordinator)
   decision_maker = DecisionMakerAgent(mcp_coordinator)
   print("✅ Agentes inicializados (Investigador, Resumidor, Decisor)")
  
   # Crear workflow
   workflow = MultiAgentWorkflow(researcher, summarizer, decision_maker, mcp_coordinator)
   print("✅ Workflow LangGraph configurado")
   print_separator()
  
   # Ejemplo de consulta
   query = "Compara Python y JavaScript para backend en 2025"
   print(f"📝 Consulta: {query}")
   print_separator()
  
   # Ejecutar workflow
   print("⚙️  Ejecutando workflow...")
   result = workflow.run(query)
  
   print_separator()
   print("📊 RESULTADOS")
   print_separator()
  
   print("🔍 INVESTIGACIÓN:")
   print(result["research_result"][:300] + "...")
   print_separator()
  
   print("📄 RESUMEN:")
   print(result["summary"])
   print_separator()
  
   print("💡 DECISIÓN:")
   print(result["decision"])
   print_separator()
  
   print("📋 MENSAJES DEL SISTEMA:")
   for msg in result["messages"]:
       print(f"  • {msg}")
   print_separator()
  
   # Mostrar estado del MCP
   print("🗄️  ESTADO DEL COORDINADOR MCP:")
   state = mcp_coordinator.get_state()
   print(f"  • Tareas totales: {len(state['tasks'])}")
   print(f"  • Resultados almacenados: {len(state['results'])}")
   print(f"  • Acciones registradas: {len(state['history'])}")
   print_separator()
  
   print("✅ Sistema Multi-Agente ejecutado exitosamente")

if __name__ == "__main__":
   main()