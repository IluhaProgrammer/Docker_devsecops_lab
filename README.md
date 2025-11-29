# 🧪 Mini-Production Docker Project

## 🚀 Overview
Этот проект представляет собой полноценную mini-production инфраструктуру, построенную с использованием Docker и Docker Compose. Он включает в себя API на FastAPI, Gunicorn в качестве WSGI-сервера, Nginx как обратный прокси, а также PostgreSQL, Redis и локальный private Docker registry.

Проект создан в рамках финальной лабораторной работы по Docker и покрывает ключевые навыки DevOps/DevSecOps: контейнеризация, мультистейдж сборка, работа с сетями, volume, оптимизация образов, ресурсные лимиты, сканирование на уязвимости и работа с частным registry.

---

## 🏗 Архитектура
```
                           ┌───────────────┐
                           │    Internet    │
                           └───────┬───────┘
                                   │
                              ┌────▼─────┐
                              │  Nginx   │
                              └────┬─────┘
                                   │ reverse proxy
                              ┌────▼───────┐
                              │ FastAPI    │
                              │ (Gunicorn) │
                              └────┬───────┘
         ┌─────────────────────────┼────────────────────────┐
         │                         │                        │
   ┌─────▼──────┐          ┌──────▼────┐            ┌──────▼──────┐
   │ PostgreSQL │          │  Redis    │            │ Private Reg │
   └────────────┘          └───────────┘            └──────────────┘
```

---

## 📦 Сервисы
### **API (FastAPI + Gunicorn)**
- Мультистейдж Dockerfile
- Non-root пользователь
- Оптимизированный Python-образ
- Gunicorn как entrypoint
- Healthcheck `/health`
- Подключение к PostgreSQL и Redis

### **Nginx**
- Кастомная конфигурация
- Проксирование на API:8000
- Собственный Dockerfile

### **PostgreSQL**
- Использует volume `pgdata` для постоянства данных
- Healthcheck через `pg_isready`

### **Redis**
- Лёгкая конфигурация без аутентификации
- Healthcheck `redis-cli ping`

### **Private Registry**
- Запуск через Docker
- Push/pull локальных образов

---

## 🧩 Docker Compose
В проекте используется Compose со следующими возможностями:
- Несколько сетей: `frontend` и `backend`
- Тома для PostgreSQL
- Зависимости между сервисами (`depends_on`)
- Переменные окружения для API и БД
- Healthchecks
- Ограничения ресурсов (CPU, RAM, PIDs)

---

## ⚙️ Ограничение ресурсов
API-контейнер ограничен через:
- `cpus: "0.5"`
- `mem_limit: 300m`
- `pids_limit: 100`

Это имитирует реальные продакшен-ограничения.

---

## 🛡 DevSecOps: Trivy Security Scan
Образы сканируются на уязвимости через Trivy:
```
trivy image api
trivy image nginx-custom
```
Цель — отсутствие уязвимостей уровня **CRITICAL/HIGH**.

---

## 📥 Private Docker Registry
Локальный registry запускается командой:
```
docker run -d -p 5000:5000 --name registry registry:2
```
Push образа:
```
docker tag api localhost:5000/api:v1
docker push localhost:5000/api:v1
```
Проверка:
```
curl http://localhost:5000/v2/_catalog
```

---

## 🧱 Запуск проекта
```
docker compose up -d --build
```
Проверка:
- API через Nginx: http://localhost/
- Healthcheck API: http://localhost/health
- DB test: http://localhost/db
- Redis test: http://localhost/cache

---

## 🧹 Структура проекта
```
mini-prod/
├─ api/
│  ├─ app/
│  │  └─ main.py
│  ├─ gunicorn_conf.py
│  ├─ requirements.txt
│  └─ Dockerfile
├─ nginx/
│  ├─ nginx.conf
│  └─ Dockerfile
├─ docker-compose.yml
├─ .dockerignore
└─ README.md
```

---

## 🎯 Цели и задачи проекта
Этот проект демонстрирует:
- Контейнеризацию Python-приложения
- Мультилейерную оптимизированную сборку
- Настройку обратного прокси (Nginx → Gunicorn → FastAPI)
- Интеграцию PostgreSQL и Redis
- Работа с volume и сохранением данных
- Использование healthcheck-ов
- Создание собственного Docker registry
- Сканирование на уязвимости (Trivy)
- Ограничение ресурсов контейнера
- Продвинутую конфигурацию Docker Compose

---

## 🏁 Итог
Этот mini-production стек покрывает ~80% базовых навыков DevOps/DevSecOps: от контейнеризации и сборки образов, до сетей, проксирования, безопасности и управления ресурсами.

Проект можно использовать как учебный стенд, шаблон для будущих микросервисов или платформу для CI/CD экспериментов.

---

## 📫 Автор
**PoolYard** – практикующий DevSecOps-инженер-обучающийся.

Проект создан для закрепления Docker-навыков и демонстрации реального подхода к сборке мини-продакшен окружений.

