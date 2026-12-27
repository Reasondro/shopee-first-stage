FROM ghcr.io/astral-sh/uv:python3.13-trixie-slim
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev
COPY *.py ./
EXPOSE 8000
CMD ["uv", "run", "--no-sync", "fastapi", "run", "api.py"]
