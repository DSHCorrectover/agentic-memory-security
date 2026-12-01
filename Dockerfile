FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md LICENSE memory_probe.py hierarchical_memory.py authorization.py revocation.py ./
RUN pip install --no-cache-dir . && useradd --uid 10001 --create-home ams
USER 10001
ENTRYPOINT ["python", "-m", "memory_probe"]
