# day-06/Dockerfile  - build: docker build -t hello -f day-06/Dockerfile .
FROM python:3.12-slim
WORKDIR /app
COPY app/hello.py .
RUN pip install --no-cache-dir flask==3.0.3
RUN useradd -m appuser
USER appuser
EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"
CMD ["python", "hello.py"]
