
import json

def parse_job(response: str) -> str:
    try:
        parsed_response = json.loads(response)

        if isinstance(parsed_response, dict):
            title = parsed_response.get("title")

            if isinstance(title, str):
                return title

        return "Unknown job"

    except json.JSONDecodeError:
        return "Invalid JSON"


api_response = '{"title": "Python Developer", "salary": 72000}'

print(parse_job(api_response))
