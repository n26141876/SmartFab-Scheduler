import argparse
import time
from .utils import generate_problem
from .scheduler import solve_jssp, calculate_makespan
from .visualizer import plot_gantt

def main():
    parser = argparse.ArgumentParser(description="SmartFab JSSP Optimizer")
    parser.add_argument("--jobs", type=int, default=10, help="Number of jobs")
    parser.add_argument("--machines", type=int, default=5, help="Number of machines")
    parser.add_argument("--pop", type=int, default=100, help="Population size")
    parser.add_argument("--gen", type=int, default=200, help="Number of generations")
    parser.add_argument("--mut", type=float, default=0.2, help="Mutation rate")
    parser.add_argument("--output", type=str, default="schedule_result.png", help="Output image filename")
    
    args = parser.parse_args()
    
    print(f"Initializing Problem: {args.jobs} Jobs, {args.machines} Machines")
    jobs = generate_problem(args.jobs, args.machines)
    
    print(f"Starting Genetic Algorithm (Pop: {args.pop}, Gen: {args.gen})...")
    start_time = time.time()
    
    best_makespan, best_dna = solve_jssp(jobs, args.machines, args.pop, args.gen, args.mut)
    
    elapsed_time = time.time() - start_time
    print(f"Optimization Complete in {elapsed_time:.2f}s")
    print(f"Best Makespan Found: {best_makespan}")
    
    _, final_schedule = calculate_makespan(best_dna, jobs, args.machines, return_schedule=True)
    
    plot_gantt(final_schedule, best_makespan, output_file=args.output)

if __name__ == "__main__":
    main()