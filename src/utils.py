from dataclasses import dataclass
from typing import List
import random

@dataclass
class Task:
    machine_id: int
    duration: int

@dataclass
class Job:
    id: int
    tasks: List[Task]

def generate_problem(num_jobs: int, num_machines: int) -> List[Job]:
    jobs = []
    for job_id in range(num_jobs):
        tasks = []
        machine_order = list(range(num_machines))
        random.shuffle(machine_order)
        
        for machine_id in machine_order:
            duration = random.randint(1, 10)
            tasks.append(Task(machine_id, duration))
        jobs.append(Job(job_id, tasks))
    return jobs