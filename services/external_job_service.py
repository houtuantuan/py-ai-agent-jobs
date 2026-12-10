
import asyncio
import random
import httpx
from models.job import ExternalJob

async def fetch_jobs(provider: str) -> list[ExternalJob]:
    print(f"Fetching jobs from {provider}")

    # Simulate an external API request
    await asyncio.sleep(1)

    # Simulate a temporary failure
    if provider == "Indeed":
        raise ConnectionError("Indeed API unavailable")

    return [
        ExternalJob(
            provider=provider,
            title="AI Engineer",
            salary=75000
        ),
        ExternalJob(
            provider=provider,
            title="Python Developer",
            salary=68000
        )
    ]


async def fetch_external_job():
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get("https://jsonplaceholder.typicode.com/posts/1")
        response.raise_for_status()
        return response.json()


async def fetch_all_jobs() -> list[ExternalJob]:
    providers = ["LinkedIn", "Indeed", "StepStone"]

    results = await asyncio.gather(
        *(fetch_with_retry(provider) for provider in providers),
        return_exceptions=True
    )

    all_jobs = []

    for provider, result in zip(providers, results):
        if isinstance(result, BaseException):
            print(f"{provider} failed: {result}")
            continue

        all_jobs.extend(result)

    return all_jobs



async def fetch_with_retry(
    provider: str,
    max_attempts: int = 3
):
    for attempt in range(max_attempts):
        try:
            return await fetch_jobs(provider)

        except ConnectionError:
            if attempt == max_attempts - 1:
                raise

            delay = 2 ** attempt

            print(f"{provider} failed. Retrying in {delay} seconds")
            await asyncio.sleep(delay)

