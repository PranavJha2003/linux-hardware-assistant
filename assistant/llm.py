import json
import urllib.request
import urllib.error


from config.settings import (
    OLLAMA_API_URL,
    MODEL_NAME,
    OLLAMA_TIMEOUT
)


def generate_response(messages):
    """
    Send conversation messages to the local Ollama model
    and return the generated response.
    """

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": 0.2
        }
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_API_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=OLLAMA_TIMEOUT) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["message"]["content"]

    except urllib.error.HTTPError as error:
        return f"Ollama API error: HTTP {error.code}"

    except urllib.error.URLError:
        return "Could not connect to Ollama. Check whether the service is running."

    except (KeyError, ValueError):
        return "Invalid response received from Ollama."

    except TimeoutError:
        return "Ollama request timed out."

