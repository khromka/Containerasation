# Базовий образ Python
FROM python:3.12-slim

# Робоча директорія контейнера
WORKDIR /app

# Копіюємо залежності
COPY app/requirements.txt .

# Встановлюємо бібліотеки
RUN pip install --no-cache-dir -r requirements.txt

# Копіюємо код застосунку
COPY app/ .

# Відкриваємо порт Flask
EXPOSE 5000

# Запускаємо Flask
CMD ["python", "app.py"]
