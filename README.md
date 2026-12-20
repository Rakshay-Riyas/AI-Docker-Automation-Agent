# AI-Powered Docker Automation Agent

## Project Overview

An AI-powered Docker automation agent that enables users to create Docker containers using natural language instead of manually executing Docker commands.

The application integrates a locally hosted Large Language Model (LLM) with Python and Docker SDK to understand user requests, extract structured information and execute validated Docker operations.

## Technologies Used

- Docker
- Python
- Ollama
- Llama 3.2
- Docker SDK
- REST API
- JSON
- Linux / Ubuntu / WSL
- Git and GitHub

## Architecture

```mermaid
flowchart TD
    A[User Natural Language Prompt] --> B[Python Application]
    B --> C[Ollama REST API]
    C --> D[Llama 3.2 Model]
    D --> E[Structured JSON Response]
    E --> F[Python Input Validation]
    F --> G[User Confirmation]
    G --> H[Docker SDK]
    H --> I[Docker Engine]
    I --> J[Container Creation]
```

## Features

- Natural language-based Docker container creation.
- Local AI model integration using Ollama.
- Structured JSON response extraction.
- Docker operations using Python SDK.
- Input validation and image allowlisting.
- User confirmation before container creation.
- Exception handling.
- Interactive command-line interface.
- No paid AI API key required.

## Prerequisites

- Docker Engine
- Python 3
- Ollama
- Llama 3.2 model
- Linux or WSL environment

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/AI-Docker-Automation-Agent.git

cd AI-Docker-Automation-Agent
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the AI model if not already installed:

```bash
ollama pull llama3.2:latest
```

Verify Ollama connectivity:

```bash
curl http://localhost:11434/api/tags
```

## Usage

Start the application:

```bash
python app.py
```

Enter a natural language request:

```text
Create a container named Ubuntu-new using Ubuntu latest
```

Example output:

```text
Container Name: Ubuntu-new
Image: ubuntu:latest
Create container? (yes/no): yes
Container created: Ubuntu-new
```

Verify the container:

```bash
docker ps
```

## How It Works

1. The user enters a natural language request.
2. Python sends the request to the Ollama REST API.
3. Llama 3.2 extracts the container name and image.
4. The model returns structured JSON.
5. Python validates the response.
6. The user confirms the operation.
7. Docker SDK communicates with Docker Engine.
8. The requested container is created.

## Security and Limitations

- The current version supports only the approved ubuntu:latest image.
- User confirmation is required before execution.
- AI-generated shell commands are not executed directly.
- Docker API access is highly privileged.
- This project is intended for local development and learning environments.

## Future Enhancements

- Support multiple Docker images.
- List, start, stop and restart containers.
- AI-powered container log analysis.
- Automated root cause analysis.
- Model Context Protocol (MCP) integration.
- Kubernetes integration.
- Prometheus and Grafana monitoring.
- GitHub Actions CI/CD.
- Web-based AI chatbot.

## Learning Outcomes

- AI integration with DevOps tools.
- Infrastructure automation using natural language.
- Python SDK and REST API integration.
- Local LLM deployment.
- Prompt engineering and structured output processing.

## Author

Rakshay Kanna

DevOps | SRE | Cloud | AIOps
