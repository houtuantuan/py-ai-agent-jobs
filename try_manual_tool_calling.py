import asyncio

from google import genai
from google.genai import types

from services.job_tools import search_jobs


async def main():
    client = genai.Client()

    # Step 1: Ask Gemini what to do
    response = await client.aio.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents="Find jobs that require Python.",
        config=types.GenerateContentConfig(
            tools=[search_jobs],
            automatic_function_calling=types.AutomaticFunctionCallingConfig(
                disable=True
            ),
        ),
    )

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
    jobs = search_jobs(skill)

    print("Python function result:", jobs)

    # Step 4: Send the function result back to Gemini
    tool_response = types.Part.from_function_response(
        name="search_jobs",
        response={"jobs": jobs},
    )

    # Preserve Gemini's original response, including any
    # function-call metadata needed for the next request.
    model_content = response.candidates[0].content

    final_response = await client.aio.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=[
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(
                        text="Find jobs that require Python."
                    )
                ],
            ),
            model_content,
            types.Content(
                role="tool",
                parts=[tool_response],
            ),
        ],
    )

    # Step 5: Display Gemini's final answer
    print("\nFinal answer:")
    print(final_response.text)


if __name__ == "__main__":
    asyncio.run(main())