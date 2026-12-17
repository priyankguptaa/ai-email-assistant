FROM ghcr.io/astral-sh/uv:python3.13-bookworm-slim

WORKDIR /app

COPY pyproject.toml uv.lock ./
COPY README.md ./

RUN uv sync --frozen --no-install-project

COPY src ./src

EXPOSE 8501

CMD ["uv", "run", "streamlit", "run", "src/frontend/app.py", "--server.address=0.0.0.0", "--server.port=8501"]
