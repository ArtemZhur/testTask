FROM python:3.12-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Just run pytest (metrics server starts via conftest.py)
CMD ["pytest", "-s", "-v", "tests/"]
