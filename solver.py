import os, json
from typing import List, Dict
from openai import OpenAI
from ShinkaEvolve.shinka.core import EvolutionRunner, EvolutionConfig
from ShinkaEvolve.shinka.database import DatabaseConfig
from ShinkaEvolve.shinka.launch import LocalJobConfig
# ----------------------------------------
# Base LLM Call Function (Mock or Real)
# ----------------------------------------
# Replace this with your real LLM API call, e.g. OpenAI or Gemini.


#Agent Class

class Solver:
    def __init__(self, subtask, strategy):
        self.job_config = LocalJobConfig(eval_program_path="evaluate.py") # change to a cot llm as a judge

        self.strategy = strategy
        if strategy == "uniform":
            # 1. Uniform from correct programs
            parent_config = dict(
                parent_selection_strategy="power_law",
                exploitation_alpha=0.0,
                exploitation_ratio=1.0,
            )
        elif strategy == "hill_climbing":
            # 2. Hill Climbing (Always from the Best)
            parent_config = dict(
                parent_selection_strategy="power_law",
                exploitation_alpha=100.0,
                exploitation_ratio=1.0,
            )
        elif strategy == "weighted":
            # 3. Weighted Prioritization
            parent_config = dict(
                parent_selection_strategy="weighted",
                parent_selection_lambda=10.0,
            )
        elif strategy == "power_law":
            # 4. Power-Law Prioritization
            parent_config = dict(
                parent_selection_strategy="power_law",
                exploitation_alpha=1.0,
                exploitation_ratio=0.2,
            )
        elif strategy == "power_law_high":
            # 4. Power-Law Prioritization
            parent_config = dict(
                parent_selection_strategy="power_law",
                exploitation_alpha=2.0,
                exploitation_ratio=0.2,
            )
        elif strategy == "beam_search":
            # 5. Beam Search
            parent_config = dict(
                parent_selection_strategy="beam_search",
                num_beams=10,
            )


        self.db_config = DatabaseConfig(
            db_path="evolution_db.sqlite",
            num_islands=2,
            archive_size=40,
            # Inspiration parameters
            elite_selection_ratio=0.3,
            num_archive_inspirations=4,
            num_top_k_inspirations=2,
            # Island migration parameters
            migration_interval=10,
            migration_rate=0.1,  # chance to migrate program to random island
            island_elitism=True,  # Island elite is protected from migration
            parent_config=parent_config, #so curious to see if that works correctly
        )

        search_task_sys_msg = f"Perform the following subtask in detail:\n{subtask} format output in markdown"


        self.evo_config = EvolutionConfig(
            task_sys_msg=search_task_sys_msg,
            patch_types=["diff", "full", "cross"],
            patch_type_probs=[0.6, 0.3, 0.1],
            num_generations=5,
            max_parallel_jobs=5,
            max_patch_resamples=3,
            max_patch_attempts=3,
            job_type="local",
            language="python",
            llm_models=[
                "gemini-2.5-pro",
                "gemini-2.5-flash",
            ],
            llm_kwargs=dict(
                temperatures=[0.0, 0.5, 1.0],
                reasoning_efforts=["auto", "low", "medium", "high"],
                max_tokens=32768,
            ),
            meta_rec_interval=10,
            meta_llm_models=["gemini-2.5-flash"],
            meta_llm_kwargs=dict(temperatures=[0.0], max_tokens=16384),
            embedding_model="gemini-001-embedding",
            code_embed_sim_threshold=0.995,
            novelty_llm_models=["gemini-2.5-flash"],
            novelty_llm_kwargs=dict(temperatures=[0.0], max_tokens=16384),
            llm_dynamic_selection="ucb1",
            llm_dynamic_selection_kwargs=dict(exploration_coef=1.0),
            init_program_path="initial.py",
            results_dir="results_cpack",
        )


    def main(self):
        evo_runner = EvolutionRunner(
            evo_config=self.evo_config,
            job_config=self.job_config,
            db_config=self.db_config,
            verbose=True,
        )
        evo_runner.run()
