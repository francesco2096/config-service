FROM python:3.12-alpine
WORKDIR /app
COPY src/main.py /app/main.py
ENV SERVICE_NAME=config-service
ENV PORT=8080
EXPOSE 8080
CMD ["python", "/app/main.py"]
