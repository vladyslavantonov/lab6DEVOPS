# Використовуємо офіційний легкий образ Python (як у ci.yml)
FROM python:3.10-slim

# Встановлюємо робочу папку всередині контейнера
WORKDIR /app

# Копіюємо файл залежностей
COPY requirements.txt .

# Встановлюємо пакети Flask та pytest всередині образу
RUN pip install --no-cache-dir -r requirements.txt

# Копіюємо весь інший код лаби в контейнер
COPY . .

# Відкриваємо порт 5000 для Flask
EXPOSE 5000

# Команда для запуску нашого API-сервісу
CMD ["python", "main.py"]
