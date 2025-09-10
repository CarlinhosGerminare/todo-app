FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
# A nossa app está rodando na porta 8000
EXPOSE 8000
CMD ["python", "app.py"]