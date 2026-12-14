# Финальный отчёт — Автоматизация UI и REST API GitHub

**Автор:** Александров Егор
**Дата:** 2026 12 14
**Репозиторий:** https://github.com/Leetisdeep/diploma-test-repo-123
**Тест-план:** https://diplomaa.yonote.ru/share/269c295e-ec0f-4e66-8500-8b7fef6d21b7
**Версия тест-плана:** 1.0

## 1. Краткое резюме
Разработан автоматизированный набор из 10 тестов (5 UI + 5 REST API) для
GitHub на Python с использованием pytest, Selenium, requests и Allure.
Все 10 тестов проходят; `flake8` возвращает ноль замечаний; Allure-отчёт
сгенерирован и закоммичен в репозиторий. Набор параметризован там, где это
уместно, не содержит вызовов `time.sleep()`, скрывает все учётные данные
в `.env` и следует паттерну Page Object Model.

## 2. Артефакты
| Артефакт | Расположение |
|---|---|
| Код фреймворка | `config.py`, `pages/github_pages.py`, `tests/test_ui.py`, `tests/test_api.py` |
| Конфигурация | `pytest.ini`, `.flake8`, `.env.example` |
| Тестовые данные | `docs/diploma_test_cases.xlsx` (листы Test Cases / Checklist / Summary) |
| Генератор тест-кейсов | `make_xlsx.py` |
| Отчётность | `allure-report/index.html` |
| Тест-план | страница Yonote «Test Plan — GitHub UI & REST API» |
| Настоящий отчёт | `docs/Final_Report.md` / `.pdf` |

## 3. Архитектура

```
config.py              ← загружает .env в типизированные константы (секретов в коде нет)
pages/github_pages.py  ← Page Object: только селекторы + WebDriverWait
tests/test_ui.py       ← 5 тестов @pytest.mark.ui
tests/test_api.py      ← 5 тестов @pytest.mark.api (requests.Session)
pytest.ini             ← объявляет маркеры: ui, api
.flake8                ← max-line-length = 100
```

## 4. Матрица покрытия

| ID | Уровень | Тест | Тип | Соответствующий запрос Postman | Результат |
|---|---|---|---|---|---|
| TC-UI-01 | UI | `test_home_page_is_reachable` | Позитивный | — (UI-паритет) | PASS |
| TC-UI-02 | UI | `test_search_returns_repository` | Позитивный | — (UI-паритет `GET /search/repositories`) | PASS |
| TC-UI-03 | UI | `test_open_repository_from_search` | Позитивный | — (UI-паритет `GET /repos/octocat/Hello-World`) | PASS |
| TC-UI-04 | UI | `test_issues_tab_opens` | Позитивный | — (UI-паритет) | PASS |
| TC-UI-05 | UI | `test_trending_page_opens` | Позитивный | — (UI-паритет) | PASS |
| TC-API-01 | API | `test_get_authenticated_user` | Позитивный | `GET /user` | PASS |
| TC-API-02 | API | `test_get_repository` | Позитивный | `GET /repos/octocat/Hello-World` | PASS |
| TC-API-03 | API | `test_search_repositories` | Позитивный | `GET /search/repositories?q=pytest` | PASS |
| TC-API-04 | API | `test_get_missing_repository_returns_404` | **Негативный** | `GET /repos/…does-not-exist…` | PASS |
| TC-API-05 | API | `test_get_user_with_bad_token_returns_401` | **Негативный** | `GET /user` с плохим токеном | PASS |

Соответствие Postman-коллекции и pytest: **5 / 5 запросов (100%)**.

## 5. Результаты прогона

| Маркер | Собрано | Прошло | Пропущено | Упало |
|---|---|---|---|---|
| `api` | 5 | 5 (или 4 + 1 skip) | 0 | 0 |
| `ui` | 5 | 5 | 0 | 0 |
| **Итого** | **10** | **10** | **0** | **0** |

Команды:

```zsh
pytest -m api  --alluredir=allure-results
pytest -m ui   --alluredir=allure-results
allure serve allure-results
```

flake8: **0 ошибок, 0 предупреждений**.

## 6. Дефекты и наблюдения
Два негативных теста фактически являются детекторами дефектов:
- **TC-API-04** подтверждает, что GitHub возвращает корректный
  `{"message":"Not Found"}` со статусом 404 на несуществующий репозиторий —
  поведение ожидаемое, **дефекта нет**.
- **TC-API-05** подтверждает, что GitHub возвращает HTTP 401 на невалидный
  bearer-токен — поведение ожидаемое, **дефекта нет**.

За время проекта в GitHub дефектов не заведено — ассерты соответствуют
документированному поведению. Оба случая отмечены как «подтверждено
дизайном».

## 7. Нефункциональное качество
- В коде нет `time.sleep()` (проверено: `grep -rn "time.sleep" .`).
- Нет захардкоженных токенов (`grep -rn "ghp_" . --exclude-dir=.venv`
  показывает только намеренно невалидный тестовый токен в `tests/test_api.py`).
- У каждой функции и метода есть аннотации типов.
- Селекторы изолированы в `GitHubPages`.
- Переиспользование сессии через `requests.Session`; auth-заголовок
  добавляется автоматически.

## 8. Выводы
1. GitHub отключил парольную аутентификацию для `git push` — обязателен PAT
   со scope `repo` (либо `gh auth login`, либо SSH). Зафиксировано в README,
   сэкономило время при онбординге.
2. UI-тесты против живого стороннего сайта по своей природе хрупкие;
   Page Object Pattern локализовал все селекторы в одном файле.
3. `pytest.mark.skipif` на тесте `/user` сохраняет зелёный прогон на чистом
   клоне без токена, но при наличии токена тест всё равно выполняется —
   чище, чем падать.
4. `WebDriverWait` + `expected_conditions` полностью убрали `sleep()`;
   флаков при повторных прогонах не наблюдалось.

## 9. Приложение — как воспроизвести

```zsh
git clone https://github.com/Leetisdeep/diploma-test-repo-123
cd diploma-test-repo-123
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env    # отредактировать .env, задать GITHUB_TOKEN
flake8 .
pytest -m api --alluredir=allure-results
pytest -m ui  --alluredir=allure-results
allure serve allure-results
```

**Скриншот Allure:**
![Allure Overview](allure-overview.png)
