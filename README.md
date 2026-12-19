# AI Email Assistant 🤖

An AI-powered email assistant that helps users generate professional, structured, and context-aware emails using Large Language Models (LLMs).

The application uses a Streamlit frontend and FastAPI backend, with LangChain handling LLM interactions. It is containerized using Docker and published on Docker Hub for easy deployment.

## 🚀 Features

- **AI Email Generation:** Generate professional emails based on user instructions.
- **Structured Email Output:** Generate emails with a subject line, greeting, body, and professional closing.
- **Custom Instructions:** Provide context and instructions to customize generated emails.
- **LLM Integration:** Uses LangChain to interact with Google's Gemini model.
- **REST API:** FastAPI backend handles email generation requests.
- **Interactive UI:** Streamlit frontend provides a simple interface.
- **Dockerized Application:** Separate Docker containers for frontend and backend.
- **Docker Hub Integration:** Pre-built application images are published on Docker Hub.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| LLM Framework | LangChain |
| LLM Provider | Google Gemini |
| Backend | FastAPI |
| Frontend | Streamlit |
| Containerization | Docker |
| Container Orchestration | Docker Compose |
| Image Registry | Docker Hub |
| Version Control | Git & GitHub |

## 🏗️ Architecture

The application follows a frontend-backend architecture:

1. The user enters instructions through the Streamlit interface.
2. The frontend sends an API request to the FastAPI backend.
3. FastAPI processes the request and invokes the LangChain-based LLM workflow.
4. Google Gemini generates the email content.
5. The backend returns the generated email to the frontend.
6. The generated email is displayed to the user.

## 📁 Project Structure

```text
ai-email-assistant/
│
├── backend/
│   ├── Dockerfile
│   ├── .env.example
│   └── ...
│
├── frontend/
│   ├── Dockerfile
│   └── ...
│
├── docker-compose.yml
├── .gitignore
└── README.md
```

## ⚙️ Getting Started

### Prerequisites

- Python
- Docker Desktop
- Docker Compose
- Google Gemini API Key

### 1. Clone the Repository

```bash
git clone https://github.com/priyankguptaa/ai-email-assistant.git
cd ai-email-assistant
```

### 2. Configure Environment Variables

Create your backend environment file using the example:

```bash
cp backend/.env.example backend/.env
```

Add your Google Gemini API key to `backend/.env`.

### 3. Run Using Docker Compose

Pull the published Docker images:

```bash
docker compose pull
```

Start the application:

```bash
docker compose up -d
```

### 4. Access the Application

| Service | URL |
|---|---|
| Streamlit Frontend | http://localhost:8501 |
| FastAPI Backend | http://localhost:8000 |
| FastAPI Swagger Docs | http://localhost:8000/docs |

### 5. Stop the Application

```bash
docker compose down
```

## 🐳 Docker Hub Images

The application images are available on Docker Hub:

- Backend: [ai-email-backend](https://hub.docker.com/r/priyankgupta01/ai-email-backend)
- Frontend: [ai-email-frontend](https://hub.docker.com/r/priyankgupta01/ai-email-frontend)

Both images can be pulled independently:

```bash
docker pull priyankgupta01/ai-email-backend:latest
docker pull priyankgupta01/ai-email-frontend:latest
```

## 🔮 Future Improvements

- Email tone customization (formal, friendly, professional).
- Multiple email templates for different use cases.
- Email reply generation.
- Gmail integration for sending emails.
- Conversation context and memory.
- Improved prompt engineering and output validation.

## 👨‍💻 Author

**Priyank Gupta**

Interested in Python, Generative AI, LangChain, Agentic AI, and building practical AI-powered applications.
