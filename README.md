# Kotbuz — приют для собак

Первая работа по облачным технологиям. API на Python 3.12 и Flask возвращает учебные данные о трёх собаках. Поле `available` показывает, можно ли взять собаку домой. Список доступен только для чтения. Для запуска достаточно Docker Desktop в режиме Linux-контейнеров. Команды ниже выполняются в PowerShell из корня проекта.

## Запуск и демонстрация

Проверьте окружение. Python на компьютере нужен только для автоматических тестов.

```powershell
docker --version
docker compose version
python --version
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
docker compose up -d --build
docker compose ps -a
docker compose logs dog-checker
```

У API должен быть статус `healthy`. Клиент `dog-checker` ждёт готовности API, запрашивает `http://kotbuz-api:8000/dogs` по имени сервиса в сети `shelter-net` и печатает JSON в лог. Статус `Exited (0)` означает, что запрос выполнен успешно. Для повторной проверки используйте `docker compose run --rm dog-checker`.

| Запрос из браузера | Ожидаемый результат |
|---|---|
| [GET /health](http://localhost:8080/health) | Статус ok, имя сервиса и среда compose-local |
| [GET /dogs](http://localhost:8080/dogs) | Название приюта и список собак |
| [GET /dogs/1](http://localhost:8080/dogs/1) | Карточка Бима |
| [GET /dogs/999999](http://localhost:8080/dogs/999999) | HTTP 404 и сообщение об ошибке |

Проверить ответы и остановить проект можно командами

```powershell
python test_api.py -v
docker compose down
```

## Конфигурация

Compose читает локальный `.env`. В Git хранится только шаблон `.env.example`. Сервису не нужны ключи или пароли.

| Переменная | Назначение |
|---|---|
| APP_ENV | Имя среды в ответе /health |
| SERVICE_NAME | Имя приложения в ответе /health |
| SHELTER_NAME | Название приюта в ответах /dogs и /dogs/1 |
| APP_PORT | Порт Flask внутри сети Docker, по умолчанию 8000 |
| HOST_PORT | Порт на компьютере, по умолчанию 8080 |

Чтобы показать работу переменных, измените `SHELTER_NAME` в `.env`, выполните `docker compose up -d` и обновите страницу /dogs. Пересборка образа не нужна. Если меняете HOST_PORT, укажите такой же порт в адресах и перед тестами задайте его в PowerShell, например `$env:HOST_PORT = "8081"`.

## Ручная сборка по методичке

Для отдельной проверки образа без Compose выполните

```powershell
docker build -t kotbuz-app:w1 ./app
docker run -d --rm --name kotbuz-test -p 127.0.0.1:8000:8000 -e APP_ENV=dev kotbuz-app:w1
curl.exe --retry 5 --retry-connrefused http://localhost:8000/health
curl.exe http://localhost:8000/dogs
docker stop kotbuz-test
```

В ответе /health ожидаются `status=ok` и `env=dev`. Флаг `--rm` удаляет тестовый контейнер после остановки.
