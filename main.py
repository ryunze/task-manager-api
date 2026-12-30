from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

class TaskCreate(BaseModel):
	title: str
	is_done: bool

class TaskResponse(BaseModel):
	id: int
	title: str
	is_done: bool

app = FastAPI(title="Task Manager API")
tasks_db: list[dict[str, int | str | bool]] = []
auto_id: int = 1

@app.get("/")
def index() -> dict[str, str]:
	return {"message": "Hello World"}

@app.get("/health")
def read_health() -> dict[str, str]:
	return {"status": "ok"}

@app.get("/tasks/{task_id}")
def read_item(task_id: int) -> dict[str, int]:
	return {"task_id": task_id}

@app.get("/tasks", response_model=list[TaskResponse])
def find_all_task() -> dict[str, int | str | bool]:
	return tasks_db

@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate) -> list[dict[str, int | str | bool]]:
	global auto_id
	new_task: dict[str, int | str | bool] = {
		"id": auto_id,
		"title": task.title,
		"is_done": task.is_done
	}
	tasks_db.append(new_task)
	auto_id += 1
	return new_task