import json
from typing import Dict, List, Any
from datetime import datetime

class MCPCoordinator:
   """Servidor MCP para coordinar agentes"""
  
   def __init__(self):
       self.state = {
           "tasks": [],
           "results": {},
           "history": []
       }
  
   def register_task(self, task_id: str, task_data: Dict[str, Any]) -> Dict[str, Any]:
       """Registra una nueva tarea en el sistema"""
       task = {
           "id": task_id,
           "data": task_data,
           "status": "pending",
           "created_at": datetime.now().isoformat()
       }
       self.state["tasks"].append(task)
       return task
  
   def update_task_status(self, task_id: str, status: str, result: Any = None):
       """Actualiza el estado de una tarea"""
       for task in self.state["tasks"]:
           if task["id"] == task_id:
               task["status"] = status
               if result:
                   self.state["results"][task_id] = result
               break
  
   def get_task_result(self, task_id: str) -> Any:
       """Obtiene el resultado de una tarea"""
       return self.state["results"].get(task_id)
  
   def log_action(self, agent: str, action: str, data: Any):
       """Registra acciones de los agentes"""
       self.state["history"].append({
           "agent": agent,
           "action": action,
           "data": data,
           "timestamp": datetime.now().isoformat()
       })
  
   def get_state(self) -> Dict[str, Any]:
       """Retorna el estado completo del sistema"""
       return self.state