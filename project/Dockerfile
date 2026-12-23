# project/Dockerfile  - build: docker build -t notes-api:1.0.0 project
FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir flask==3.0.3
COPY app.py .
RUN useradd -m appuser && mkdir /data && chown appuser /data
USER appuser
ENV NOTES_DB=/data/notes.db APP_VERSION=1.0.0
EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"
CMD ["python", "app.py"]
