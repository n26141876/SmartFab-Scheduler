import random
from typing import List, Tuple, Dict, Any
from .utils import Job

def calculate_makespan(chromosome: List[int], jobs: List[Job], num_machines: int, return_schedule: bool = False) -> Tuple[int, List[Dict[str, Any]]]:
    machine_free_time = [0] * num_machines
    job_next_available_time = [0] * len(jobs)
    job_step_counter = [0] * len(jobs)
    
    schedule_record = []
    
    for job_id in chromosome:
        task_idx = job_step_counter[job_id]
        task = jobs[job_id].tasks[task_idx]
        
        machine_id = task.machine_id
        duration = task.duration
        
        start_time = max(machine_free_time[machine_id], job_next_available_time[job_id])
        end_time = start_time + duration
        
        machine_free_time[machine_id] = end_time
        job_next_available_time[job_id] = end_time
        job_step_counter[job_id] += 1
        
        if return_schedule:
            schedule_record.append({
                'job_id': job_id,
                'machine_id': machine_id,
                'start': start_time,
                'end': end_time,
                'duration': duration
            })
            
    return max(machine_free_time), schedule_record

def create_individual(num_jobs: int, num_machines: int) -> List[int]:
    base = []
    for i in range(num_jobs):
        base.extend([i] * num_machines)
    random.shuffle(base)
    return base

def mutate(individual: List[int]) -> List[int]:
    idx1, idx2 = random.sample(range(len(individual)), 2)
    individual[idx1], individual[idx2] = individual[idx2], individual[idx1]
    return individual

def crossover(parent1: List[int], parent2: List[int]) -> List[int]:
    size = len(parent1)
    point1 = random.randint(0, size - 2)
    point2 = random.randint(point1 + 1, size - 1)
    
    middle_segment = parent1[point1:point2]
    
    counts = {}
    for gene in middle_segment:
        counts[gene] = counts.get(gene, 0) + 1
        
    remaining = []
    current_pos = 0
    p2_len = len(parent2)
    
    while current_pos < p2_len:
        gene = parent2[current_pos]
        total_needed = parent1.count(gene)
        in_middle = counts.get(gene, 0)
        
        if in_middle < total_needed:
            remaining.append(gene)
            counts[gene] = in_middle + 1
        current_pos += 1
        
    child = remaining[:point1] + middle_segment + remaining[point1:]
    return child

def solve_jssp(jobs: List[Job], num_machines: int, pop_size: int, generations: int, mutation_rate: float) -> Tuple[int, List[int]]:
    num_jobs = len(jobs)
    population = [create_individual(num_jobs, num_machines) for _ in range(pop_size)]
    
    best_overall_makespan = float('inf')
    best_overall_individual = []
    
    for _ in range(generations):
        scores = []
        for ind in population:
            makespan, _ = calculate_makespan(ind, jobs, num_machines)
            scores.append((makespan, ind))
            
            if makespan < best_overall_makespan:
                best_overall_makespan = makespan
                best_overall_individual = ind[:]
        
        scores.sort(key=lambda x: x[0])
        
        top_half = [ind for _, ind in scores[:pop_size // 2]]
        
        new_population = top_half[:]
        while len(new_population) < pop_size:
            p1 = random.choice(top_half)
            p2 = random.choice(top_half)
            child = crossover(p1, p2)
            if random.random() < mutation_rate:
                child = mutate(child)
            new_population.append(child)
            
        population = new_population

    return best_overall_makespan, best_overall_individual