FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        libtk8.6 \
        novnc \
        websockify \
        x11vnc \
        xvfb && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY scripts/start-local.sh /usr/local/bin/start-local.sh
RUN chmod +x /usr/local/bin/start-local.sh

COPY src/ src/
COPY tests/ tests/

CMD ["python", "-m", "pytest", "tests/", "-v", "--tb=short"]
