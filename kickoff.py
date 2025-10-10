#import agents
import json
from evaluator import Evaluator
from planner import Planner
from solver import Solver



# ----------------------------------------
# Coordinator Logic
# ----------------------------------------

def run_task(main_task: str):
    planner = Planner()
    
    verifier = Evaluator()

    print(f"🔹 Main task: {main_task}\n")

    # Step 1: Plan
    subtasks = planner.plan(main_task)
    #print(f"📋 Subtasks generated: {subtasks}\n")

    results = []
    # Step 2: Solve + Verify
    for i, subtask in enumerate(subtasks, 1):
        print(f"➡️ Solving subtask {i}: {subtask}")
        result = Solver(subtask, 'power_law_high').main()
        #print(f"   🧩 Result: {result}")

        verification = verifier.verify(subtask, result)
        print(f"   ✅ Verification: {verification['status']} ({verification['feedback']})\n")
                                                                                                     
        results.append({
            "result": result,
        })

    return results


# ----------------------------------------
# Example Run
# ----------------------------------------

if __name__ == "__main__":
    summary = run_task("Write a short report on climate change impacts on agriculture.")
    with open("report.md", "a", encoding="utf-8") as f:
        for i in range(len(summary)):
            f.write(str(summary[i]))