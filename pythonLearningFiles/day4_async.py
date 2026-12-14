import asyncio


async def fetch_jobs():
    await asyncio.sleep(1)
    return {"title": "Python Developer"}


job = asyncio.run(fetch_jobs())

print(job["company"])
