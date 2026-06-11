from fastapi import FastAPI
import uuid
import json
import asyncio
import random
from fastapi import HTTPException

app = FastAPI()

jobs = {}
WORKER_COUNT = 3

class RateLimitError(Exception):
    pass


class ServerError(Exception):
    pass

@app.get("/")
def home():
    return {"message": "Batch Inference Engine"}


async def mock_inference(prompt):

    await asyncio.sleep(2)

    chance = random.randint(1, 100)

    if chance <= 10:
        raise RateLimitError("429 Too Many Requests")

    if chance <= 20:
        raise ServerError("500 Internal Server Error")

    return f"Processed: {prompt}"

async def execute_with_retry(prompt):

    max_retries = 3

    for attempt in range(max_retries):

        try:
            return await mock_inference(prompt)

        except RateLimitError:

            wait_time = (2 ** attempt)

            print(
                f"Rate limit hit. Retrying in {wait_time} seconds..."
            )

            await asyncio.sleep(wait_time)

        except ServerError:

            wait_time = (2 ** attempt)

            print(
                f"Server error. Retrying in {wait_time} seconds..."
            )

            await asyncio.sleep(wait_time)

    raise Exception("Maximum retries exceeded")

async def worker(queue, job_id):

    while True:

        item = await queue.get()

        if item is None:
            queue.task_done()
            break

        try:

            response = await execute_with_retry(
                item["prompt"]
            )

            jobs[job_id]["success"].append(
                {
                    "prompt": item["prompt"],
                    "response": response
                }
            )

        except Exception as e:

            jobs[job_id]["failed"].append(
                {
                    "prompt": item["prompt"],
                    "error": str(e)
                }
            )

        finally:

            jobs[job_id]["completed"] += 1

            queue.task_done()

async def process_job(job_id):

    with open("sample_batch.json", "r") as file:
        prompts = json.load(file)

    jobs[job_id]["status"] = "RUNNING"
    jobs[job_id]["total"] = len(prompts)

    queue = asyncio.Queue()

    for item in prompts:
        await queue.put(item)

    workers = []

    for _ in range(WORKER_COUNT):
        task = asyncio.create_task(
            worker(queue, job_id)
        )
        workers.append(task)

    await queue.join()

    for _ in range(WORKER_COUNT):
        await queue.put(None)

    await asyncio.gather(*workers)

    jobs[job_id]["status"] = "COMPLETED"


@app.post("/jobs")
async def create_job():

    job_id = str(uuid.uuid4())

    jobs[job_id] = {
        "job_id": job_id,
        "status": "PENDING",
        "total": 0,
        "completed": 0,
        "success": [],
        "failed": []
    }

    asyncio.create_task(process_job(job_id))

    return {
        "job_id": job_id,
        "status": "PENDING"
    }


@app.get("/jobs/{job_id}/status")
async def get_status(job_id: str):

    if job_id not in jobs:
        raise HTTPException(
        status_code=404,
        detail="Job not found"
    )

    return jobs[job_id]

@app.get("/jobs/{job_id}/download")
async def download_results(job_id: str):

    if job_id not in jobs:
        raise HTTPException(
        status_code=404,
        detail="Job not found"
    )

    return {
        "job_id": job_id,
        "status": jobs[job_id]["status"],
        "success": jobs[job_id]["success"],
        "failed": jobs[job_id]["failed"]
    }