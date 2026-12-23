# Docker API Gateway + Microservice

## Опис проєкту

Навчальний проєкт, який демонструє взаємодію API Gateway та мікросервісу за допомогою Docker.

Проєкт складається з двох Docker-контейнерів:

- **Nginx API Gateway** — приймає HTTP-запити та перенаправляє їх до мікросервісу.
- **Flask Service A** — обробляє запити та повертає інформацію у форматі JSON.

## Технології

- Python 3.12
- Flask
- Nginx
- Docker
- Docker Compose
- Docker Bridge Network

## Структура проєкту

```text
Docker-API-Gateway/
├── gateway/
│   ├── Dockerfile
│   └── nginx.conf
├── service-a/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Запуск проєкту

Переконайтеся, що Docker Desktop запущений.

У кореневій папці проєкту виконайте:

```powershell
docker compose up --build -d
```

Перевірити стан контейнерів:

```powershell
docker compose ps
```

## API Endpoint

**GET** `/api/info`

Адреса:

`http://localhost:8080/api/info`

Приклад відповіді:

```json
{
  "message": "Hello from Microservice A!",
  "service": "Service A",
  "status": "running"
}
```

## Архітектура

Користувач надсилає HTTP-запит до Nginx API Gateway. Gateway перенаправляє запит до Flask Service A через спільну Docker Bridge Network.

## Зупинка проєкту

```powershell
docker compose down
```

## Навчальні цілі

- Створення Dockerfile для різних сервісів.
- Робота з Docker Compose.
- Налаштування Docker Bridge Network.
- Використання Nginx як API Gateway.
- Налаштування Proxy Pass.
- Взаємодія між Docker-контейнерами.
- Створення REST API на Flask.

## Result
<img width="301" height="26" alt="image" src="https://github.com/user-attachments/assets/12b185b4-3934-4053-a2ae-c9071b761824" />
