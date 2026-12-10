import asyncio

from services.tool_calling_service import ask_job_agent


async def main():
    result = await ask_job_agent(
        "Find jobs that require Python."
    )

    print(result)


if __name__ == "__main__":
    asyncio.run(main())