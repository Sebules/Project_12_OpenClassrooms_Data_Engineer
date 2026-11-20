FROM python:3.13-slim
RUN pip install --upgrade pip
COPY requirements.txt .
RUN pip install -r requirements.txt