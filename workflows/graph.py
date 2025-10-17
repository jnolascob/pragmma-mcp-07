from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
import operator

class AgentState(TypedDict):
   """Estado compartido entre agentes"""
   query: str
   research_result: str
   summary: str
   decision: str
   messages: Annotated[list, operator.add]

class MultiAgentWorkflow:
   """Workflow que coordina los agentes usando LangGraph"""
  
   def __init__(self, researcher, summarizer, decision_maker, mcp_coordinator):
       self.researcher = researcher
       self.summarizer = summarizer
       self.decision_maker = decision_maker
       self.mcp = mcp_coordinator
      
       self.workflow = self._build_graph()
  
   def _build_graph(self):
       """Construye el grafo de ejecución"""
       workflow = StateGraph(AgentState)
      
       # Agregar nodos
       workflow.add_node("research", self._research_node)
       workflow.add_node("summarize", self._summarize_node)
       workflow.add_node("decide", self._decide_node)
      
       # Definir flujo
       workflow.set_entry_point("research")
       workflow.add_edge("research", "summarize")
       workflow.add_edge("summarize", "decide")
       workflow.add_edge("decide", END)
      
       return workflow.compile()
  
   def _research_node(self, state: AgentState) -> AgentState:
       """Nodo de investigación"""
       result = self.researcher.search(state["query"])
       state["research_result"] = result
       state["messages"].append(f"Investigación completada: {len(result)} caracteres")
       return state
  
   def _summarize_node(self, state: AgentState) -> AgentState:
       """Nodo de resumen"""
       result = self.summarizer.summarize(state["research_result"])
       state["summary"] = result
       state["messages"].append("Resumen generado exitosamente")
       return state
  
   def _decide_node(self, state: AgentState) -> AgentState:
       """Nodo de decisión"""
       result = self.decision_maker.decide(state["summary"], state["query"])
       state["decision"] = result
       state["messages"].append("Decisión tomada exitosamente")
       return state
  
   def run(self, query: str) -> dict:
       """Ejecuta el workflow completo"""
       initial_state = {
           "query": query,
           "research_result": "",
           "summary": "",
           "decision": "",
           "messages": []
       }
      
       # Registrar tarea en MCP
       task_id = f"task_{hash(query)}"
       self.mcp.register_task(task_id, {"query": query})
      
       # Ejecutar workflow
       result = self.workflow.invoke(initial_state)
      
       # Actualizar estado en MCP
       self.mcp.update_task_status(task_id, "completed", result)
      
       return result