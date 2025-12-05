from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
import logging
import json
from backend.python.workflow.engine import WorkflowEngine
from backend.python.monitor.performance import PerformanceMonitor, MetricsResponse

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = FastAPI(title="QuantumFlow Toolkit API")

# Enable CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class WorkflowCreate(BaseModel):
    name: str
    tasks: List[Dict[str, Any]]

class WorkflowResponse(BaseModel):
    workflow_id: int
    name: str
    status: str

@app.get("/api/workflows", response_model=List[WorkflowResponse])
async def get_workflows():
    """Retrieve all workflows."""
    engine = WorkflowEngine()
    try:
        workflows = engine.get_all_workflows()
        return workflows
    finally:
        engine.close()

@app.post("/api/workflows")
async def create_workflow(workflow: WorkflowCreate):
    """Create a new workflow."""
    engine = WorkflowEngine()
    try:
        workflow_id = engine.define_workflow(workflow.name, workflow.tasks)
        if workflow_id == -1:
            raise HTTPException(status_code=500, detail="Failed to create workflow")
        return {"workflow_id": workflow_id, "name": workflow.name, "status": "pending"}
    finally:
        engine.close()

@app.get("/api/performance", response_model=List[MetricsResponse])
async def get_performance_metrics():
    """Retrieve all performance metrics."""
    monitor = PerformanceMonitor()
    try:
        metrics = monitor.get_all_metrics()
        return metrics
    finally:
        monitor.close()

# Re-exporting endpoints from performance module if needed, 
# but simply mounting them or using a router would be cleaner. 
# For now, let's keep it simple and centralized here or rely on the monitor module exports if we included them.
# The performance.py already has an 'app' instance but we should probably centralize control.
# Let's assume we run THIS file as the main app.

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
