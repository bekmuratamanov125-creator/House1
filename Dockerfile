FROM python:3.14

WORKDIR /app

COPY req.txt .

RUN pip install --upgrade pip
RUN pip install -r req.txt
RUN pip install gunicorn uvicorn

COPY . .