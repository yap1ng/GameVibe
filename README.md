# GameVibe

GameVibe учебный Django-проект игрового сообщества с публикациями об
играх, категориями, тегами, комментариями, лайками и избранным.

## Технологии

-   Python 3.13
-   Django
-   SQLite
-   Pillow
-   Docker и Docker Compose

## Что нужно установить

На компьютере, где запускается проект:

1.  Установить Docker Desktop.
2.  Запустить Docker Desktop и дождаться запуска Docker Engine.
3.  Установить Git, если проект скачивается из GitHub.

Проверка Docker:

``` powershell
docker --version
docker compose version
```

## Важные файлы

-   `Dockerfile` --- сборка образа приложения.
-   `docker-compose.yml` --- запуск контейнера.
-   `requirements.txt` --- Python-зависимости.
-   `db.sqlite3` --- база данных со статьями и учётными записями.
-   `media/` --- загруженные изображения.

**Важно:** для переноса тех же статей, пользователей и изображений на
другой компьютер передайте вместе с кодом актуальные `db.sqlite3` и
папку `media/`. Если база не включена в GitHub, передайте её отдельно и
положите в корень проекта перед сборкой.

Не публикуйте базу с реальными персональными данными или паролями. Для
публичного репозитория используйте демонстрационную базу.

## Запуск через Docker

Откройте PowerShell в папке проекта --- там, где находятся `Dockerfile`
и `docker-compose.yml`.

Сборка и запуск:

``` powershell
docker compose up --build
```

После успешного запуска откройте **http://localhost:8000/**.

Остановка: `Ctrl + C` в терминале.

Запуск в фоне:

``` powershell
docker compose up -d
```

Остановка:

``` powershell
docker compose down
```

Просмотр логов:

``` powershell
docker compose logs -f web
```

## Хранение данных

В текущей конфигурации база хранится в именованном Docker volume
`gamevibe_data`. При первом создании пустого volume Docker копирует в
него содержимое `/app/data` из образа. Образ получает базу из
`db.sqlite3` в корне проекта во время сборки.

Поэтому при первом запуске на новом компьютере `db.sqlite3` должна
находиться в корне проекта до выполнения `docker compose up --build`.

Обычная команда `docker compose down` не удаляет volume с базой.

**Не используйте `docker compose down -v`, если хотите сохранить
данные:** параметр `-v` удаляет именованные volumes, включая базу
контейнера.

Если исходная `db.sqlite3` изменилась после создания volume, простая
пересборка образа не обновит существующий volume. Для переноса
обновлённой базы передайте актуальный файл и отдельно решите вопрос с
уже созданным volume. Перед любыми удалениями сделайте резервную копию.

## Админ-панель

Если в переданной базе уже есть администратор, используйте его учётные
данные.

Если администратора нет, создайте его командой:

``` powershell
docker compose exec web python manage.py createsuperuser
```

Админ-панель: **http://localhost:8000/admin/**

## Частые проблемы

### Docker Engine недоступен

Откройте Docker Desktop и дождитесь запуска Docker Engine.

### Порт 8000 занят

Измените порт в `docker-compose.yml`, например на `"8001:8000"`. Тогда
сайт будет доступен по адресу `http://localhost:8001/`.

### Нет статей или изображений

Проверьте, что переданы правильные `db.sqlite3` и папка `media/`. Если
Docker volume уже был создан с другой базой, он продолжит использовать
своё содержимое.

### Изменения кода не появились

``` powershell
docker compose down
docker compose up --build
```

## команды

``` powershell
docker compose up --build
docker compose up -d
docker compose down
docker compose logs -f web
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py check
```

