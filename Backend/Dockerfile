
FROM python:3.12-slim

WORKDIR /app

COPY Backend/requirements.txt ./Backend/requirements.txt

RUN pip install --no-cache-dir -r ./Backend/requirements.txt

COPY Backend/main.py ./Backend/main.py
COPY automation/outputs/ ./automation/outputs/
COPY models/outputs/ ./models/outputs/

EXPOSE 8000

CMD ["uvicorn", "Backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
