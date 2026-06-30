Сервис доступен на `http://localhost:8080`.
Документация Swagger: `http://localhost:8080/docs`.

Запуск:

pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8080
______________________________________________________________
Структура проекта

Делал по привычке с Java (service (интерфейс через @abstract) + serviceImpl), + MVC паттерн
app/
  controllers/      слой контроллеров (REST endpoints)
  services/         бизнес-логика (интерфейсы + реализации)
  repositories/     доступ к базе данных
  entities/         модели таблиц БД
  dto/              объекты передачи данных
  config.py         конфигурация из переменных окружения
  database.py       подключение к БД
  dependencies.py   связывание компонентов
  main.py           точка входа
______________________________________________________________
APIшка:

1) GET /search

Поиск людей по указанным параметрам.

Параметры: `access_token` (обязательный), `surname`, `name`, `patronymic`,
`date_of_birth`, `document_type` (`passport` или `birth_certificate`),
`document_series`, `document_number`, `document_issue_date`, `snils`, `gender`(бул).

Пример:

GET /search?access_token=12345&surname=Иванов&name=Иван

Коды ответов:
- 400 не передан ни один фильтр
- 401 не передан маркер доступа
- 403 маркер доступа некорректен
- 503 ошибка базы данных

P.s. так то привык через JWT с refresh + access
_______________________________
2) GET /get_by_id

Параметры: `access_token` (обязательный), `id_ern` (обязательный).

Пример:

GET /get_by_id?access_token=12345&id_ern=1234567890


Коды ответов:
- 400 не передан параметр id_ern
- 401 не передан маркер доступа
- 403 маркер доступа некорректен
- 503 ошибка базы данных

______________________________________________________________
Бдшка:

init.sql создает схему, таблицу и тестовую запись для
локального запуска
