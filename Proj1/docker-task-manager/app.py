from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Task Manager")

tasks = {}
next_id = 1


class Task(BaseModel):
    title: str
    completed: bool = False


@app.get("/")
def home():
    return {"message": "Task Manager is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/tasks")
def get_tasks():
    return tasks


@app.post("/tasks", status_code=201)
def create_task(task: Task):
    global next_id

    tasks[next_id] = task.model_dump()
    task_id = next_id
    next_id += 1

    return {"id": task_id, **tasks[task_id]}


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    if task_id not in tasks:
        raise HTTPException(404, "Task not found")

    tasks[task_id] = task.model_dump()
    return {"id": task_id, **tasks[task_id]}


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(404, "Task not found")

    del tasks[task_id]
    return {"message": "Task deleted"}