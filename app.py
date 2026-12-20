import docker
import requests
import json
import re

client = docker.from_env()

while True:

    user_input = input("\nDocker AI > ")

    if user_input.lower() == "exit":
        break

    prompt = f"""
    Extract the container name and image
    from the user request.

    Return only JSON with name and image.
    Convert Ubuntu latest to ubuntu:latest.
    If this is not a container creation request,
    return an empty JSON object.

    User request: {user_input}
    """

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2:latest",
                "prompt": prompt,
                "format": "json",
                "stream": False
            },
            timeout=300
        )

        response.raise_for_status()

        data = json.loads(response.json()["response"])

        name = data.get("name", "")
        image = data.get("image", "")

        if not isinstance(name, str) or not re.fullmatch(
            r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", name
        ):
            print("Invalid container name")
            continue

        if image != "ubuntu:latest":
            print("Image not approved")
            continue

        print("Container Name:", name)
        print("Image:", image)

        confirm = input("Create container? (yes/no): ")

        if confirm.lower() != "yes":
            print("Cancelled")
            continue

        container = client.containers.run(
            image=image,
            name=name,
            command="sleep infinity",
            detach=True
        )

        print("Container created:", container.name)

    except Exception as e:
        print("Error:", e)
