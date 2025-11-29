# Create a first stage 
FROM python:3.11-slim AS builder
WORKDIR /app

# Install all system configs for app
RUN apt-get update && \
    apt-get install -y build-essential libpq-dev --no-install-recommends && \
    rm -rf /var/lib/apt/lists/*

# Install all python configs for app
COPY requirements.txt .
RUN pip install --prefix=/install --no-cache-dir -r requirements.txt

# Create a main stage in image
FROM python:3.11-slim
# Create a non-root start container
RUN groupadd -r app && useradd -r -g app -d /home/app -s /sbin/nologin app\
    && mkdir /home/app && chown app:app /home/app

WORKDIR /home/app

# Copying all files to workdir
COPY --from=builder /install /usr/local
COPY app ./app

# Final build for successful start app
RUN chown -R app:app /home/app
USER app 
ENV PYTHONUNBUFFERED=1
ENV PORT=8000

EXPOSE 8000

CMD ["gunicorn", "app.main:app", "-w", "2", "-b", "0.0.0.0:8000", "-k", "uvicorn.workers.UvicornWorker"]