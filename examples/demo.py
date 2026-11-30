from dataclasses import dataclass

@dataclass(frozen=True)
class Task:
    task_id: str
    instruction: str


def simulated_agent(task: Task) -> dict:
    return {"task_id": task.task_id, "status": "completed", "result": "Simulated response: " + task.instruction}


if __name__ == "__main__":
    print(simulated_agent(Task("demo-1", "Summarize a synthetic research task")))
