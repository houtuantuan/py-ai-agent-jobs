import asyncio

from google import genai
from google.genai import types
from google.genai.errors import ServerError


from services.job_tools import search_jobs

question = "Find Python jobs in Munchen. if not found, find remote jobs"

history = [
    types.Content(
        role="user",
        parts=[types.Part.from_text(text=question)],
    )
]


async def main():
    client = genai.Client()

    # Step 1: Ask Gemini what to do
    for turn in range(3):
        print(f"\nAgent turn {turn + 1}")
        for attempt in range(3):
            try:
                response = await client.aio.models.generate_content(
                    model="gemini-3.1-flash-lite",
                    contents=history,
                    config=types.GenerateContentConfig(
                        tools=[search_jobs],
                        automatic_function_calling=types.AutomaticFunctionCallingConfig(
                            disable=True
                        ),
                    ),
                )
                break
            except ServerError as error:
                if error.code != 503 or attempt == 2:
                    raise

                delay = 2**attempt
                print(f"Gemini unavailable. Retrying in {delay}s")
                await asyncio.sleep(delay)

            # Step 2: Inspect Gemini's function request
        if not response.function_calls:
            print(response.text)
            return

        function_call = response.function_calls[0]

        print("Requested function:", function_call.name)
        print("Arguments:", function_call.args)

        # Step 3: Execute the Python function ourselves
        if function_call.name != "search_jobs":
            raise ValueError("Unknown function requested")

        skill = function_call.args["skill"]
        location = function_call.args.get("location")
        try:
            jobs = search_jobs(skill, location)
        except RuntimeError as error:
            print(f"job search failed:{error}")
            return

        print("Python function result:", jobs)

        # Step 4: Send the function result back to Gemini
        tool_response = types.Part.from_function_response(
            name="search_jobs",
            response={"jobs": jobs},
        )

        # Preserve Gemini's original response, including any
        # function-call metadata needed for the next request.
        model_content = response.candidates[0].content
        history.append(model_content)
        history.append(types.Content(role="tool", parts=[tool_response]))


if __name__ == "__main__":
    asyncio.run(main())
