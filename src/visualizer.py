import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from typing import List, Dict, Any

def plot_gantt(schedule: List[Dict[str, Any]], makespan: int, output_file: str = None):
    fig, ax = plt.subplots(figsize=(12, 6))
    
    colors = plt.cm.tab10.colors
    
    machine_ids = set()
    job_ids = set()
    
    for task in schedule:
        job_id = task['job_id']
        machine_id = task['machine_id']
        start = task['start']
        duration = task['duration']
        
        machine_ids.add(machine_id)
        job_ids.add(job_id)
        
        color = colors[job_id % len(colors)]
        
        ax.barh(machine_id, duration, left=start, height=0.5, align='center', 
                color=color, edgecolor='black', alpha=0.8)
        
        ax.text(start + duration/2, machine_id, f'J{job_id}', 
                ha='center', va='center', color='white', fontweight='bold', fontsize=9)

    max_machine_id = max(machine_ids) if machine_ids else 0
    ax.set_yticks(range(max_machine_id + 1))
    ax.set_yticklabels([f'Machine {i}' for i in range(max_machine_id + 1)])
    ax.set_xlabel('Time Units')
    ax.set_title(f'Optimized Schedule (Total Makespan: {makespan})')
    ax.grid(True, axis='x', linestyle='--', alpha=0.3)
    
    legend_patches = [mpatches.Patch(color=colors[i % len(colors)], label=f'Job {i}') for i in sorted(job_ids)]
    ax.legend(handles=legend_patches, bbox_to_anchor=(1.01, 1), loc='upper left')
    
    plt.tight_layout()
    
    if output_file:
        plt.savefig(output_file, dpi=300)
        print(f"Gantt chart saved to {output_file}")
    else:
        plt.show()