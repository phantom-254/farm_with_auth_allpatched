FROM python:3.11-slim

WORKDIR /app

# Install dependencies and netcat
RUN apt-get update && apt-get install -y netcat && apt-get clean

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Make wait-for.sh executable
RUN chmod +x /app/wait-for.sh

# Use wait-for.sh as the entrypoint
ENTRYPOINT ["/app/wait-for.sh", "farm_db"]


CMD ["gunicorn", "-k", "uvicorn.workers.UvicornWorker", "app.main:app", "--bind", "0.0.0.0:8000"]
