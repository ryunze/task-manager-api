from fastapi import FastAPI

app = FastAPI(title="Task Manager API")

@app.get("/")
def index() -> dict[str, str]:
	return {"message": "Hello World"}

@app.get("/health")
def read_health() -> dict[str, str]:
	return {"status": "ok"}

@app.get("/tasks/{task_id}")
def read_item(task_id: int) -> dict[str, int]:
	return {"task_id": task_id}