"""
Performance profiling utilities for Spark jobs.
Used to capture execution time and partition statistics.
"""

import time

def profile_job(job_name, function):
    start_time = time.time()
    function()
    end_time = time.time()
    print(f"{job_name} completed in {end_time - start_time:.2f} seconds")

def log_partitions(df):
    partitions = df.rdd.getNumPartitions()
    print(f"Current number of partitions: {partitions}")
