# syntax=docker/dockerfile:1
FROM python:3.11-slim
ENV PIP_NO_CACHE_DIR=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
ENV PYTHONPATH=/app
COPY requirements.txt /app/

ARG PIP_EXTRA_OPTS="--default-timeout=300 --retries 20 --no-cache-dir"
RUN pip install $PIP_EXTRA_OPTS -r requirements.txt || pip install $PIP_EXTRA_OPTS -r requirements.txt
COPY . /app/
RUN mkdir -p /app/.streamlit \
 && printf "[server]\nheadless = true\nport = 8501\nenableCORS = false\n" > /app/.streamlit/config.toml
EXPOSE 8501
CMD ["streamlit", "run", "app/acceuil.py", "--server.address=0.0.0.0"]
