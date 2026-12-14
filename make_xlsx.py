"""Генерирует diploma_test_cases.xlsx с листами Test Cases, Checklist, Summary."""

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.worksheet import Worksheet

HEADER_FILL = PatternFill("solid", fgColor="305496")
HEADER_FONT = Font(color="FFFFFF", bold=True)
WRAP = Alignment(wrap_text=True, vertical="top")


def style_header(ws: Worksheet, row: int = 1) -> None:
    """Залить заголовок и заморозить первую строку."""
    for cell in ws[row]:
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
    ws.freeze_panes = "A2"


def autosize(ws: Worksheet, widths: list[int]) -> None:
    """Установить ширину столбцов по индексу."""
    for idx, width in enumerate(widths, start=1):
        ws.column_dimensions[ws.cell(row=1, column=idx).column_letter].width = width


CASES: list[list[str]] = [
    ["ID", "Уровень", "Название", "Предусловия", "Шаги", "Ожидаемый результат", "Маркер", "Статус"],
    ["TC-UI-01", "UI", "Главная страница GitHub доступна",
     "Chrome + chromedriver установлены; сеть OK",
     "1. Открыть https://github.com\n2. Прочитать document.body",
     "URL начинается с https://github.com, title содержит 'GitHub'",
     "ui", "PASS"],
    ["TC-UI-02", "UI", "Поиск репозитория возвращает ожидаемый результат",
     "Как в TC-UI-01",
     "1. Открыть /search?q=Hello-World&type=repositories\n2. Дождаться контейнера результатов\n3. Найти a[href='/octocat/Hello-World']",
     "Ссылка на репозиторий Hello-World отображается в результатах",
     "ui", "PASS"],
    ["TC-UI-03", "UI", "Репозиторий открывается из результатов поиска",
     "Как в TC-UI-01",
     "1. Выполнить поиск из TC-UI-02\n2. Нажать a[href='/octocat/Hello-World']",
     "URL браузера содержит 'octocat/Hello-World'",
     "ui", "PASS"],
    ["TC-UI-04", "UI", "Вкладка Issues доступна",
     "Как в TC-UI-01",
     "1. Открыть /octocat/Hello-World\n2. Нажать ссылку вкладки Issues",
     "URL содержит '/issues', страница Issues загружается",
     "ui", "PASS"],
    ["TC-UI-05", "UI", "Страница GitHub Trending содержит репозитории",
     "Как в TC-UI-01",
     "1. Открыть /trending\n2. Дождаться элементов article.Box-row",
     "URL содержит '/trending', присутствует хотя бы одна карточка репозитория",
     "ui", "PASS"],
    ["TC-API-01", "API", "GET /user возвращает авторизованного пользователя",
     "Валидный GITHUB_TOKEN в .env",
     "1. GET https://api.github.com/user с Authorization: Bearer <token>",
     "HTTP 200, в JSON непустое поле 'login'",
     "api", "PASS"],
    ["TC-API-02", "API", "GET /repos/octocat/Hello-World возвращает репозиторий",
     "Сеть OK",
     "1. GET https://api.github.com/repos/octocat/Hello-World",
     "HTTP 200, body.full_name == 'octocat/Hello-World'",
     "api", "PASS"],
    ["TC-API-03", "API", "GET /search/repositories находит репозитории по 'pytest'",
     "Сеть OK",
     "1. GET /search/repositories?q=pytest&per_page=5",
     "HTTP 200, total_count > 0, items непустой",
     "api", "PASS"],
    ["TC-API-04", "API", "GET несуществующего репозитория возвращает 404",
     "Сеть OK",
     "1. GET /repos/octocat/this-repo-does-not-exist-99999",
     "HTTP 404, body.message == 'Not Found'",
     "api", "PASS"],
    ["TC-API-05", "API", "GET /user с невалидным токеном возвращает 401",
     "Сеть OK",
     "1. GET /user с Authorization: Bearer ghp_invalid_token_for_diploma_project_000000",
     "HTTP 401",
     "api", "PASS"],
]

CHECKLIST: list[list[str]] = [
    ["#", "Пункт smoke-чек-листа", "Кем проверено", "Pass"],
    [1, "Репозиторий склонирован, создан .venv", "Вручную", "☐"],
    [2, "pip install -r requirements.txt выполняется успешно", "Вручную", "☐"],
    [3, ".env создан из .env.example, содержит GITHUB_TOKEN", "Вручную", "☐"],
    [4, ".env игнорируется git (git ls-files | grep .env показывает только .env.example)", "Вручную", "☐"],
    [5, "flake8 . возвращает 0 ошибок / 0 предупреждений", "Вручную", "☐"],
    [6, "pytest -m api проходит (или 4 pass + 1 skip при отсутствии токена)", "TC-API-01..05", "☐"],
    [7, "pytest -m ui проходит", "TC-UI-01..05", "☐"],
    [8, "Результаты Allure сгенерированы (allure-results/ не пуст)", "Вручную", "☐"],
    [9, "HTML-отчёт Allure сгенерирован (allure-report/index.html)", "Вручную", "☐"],
    [10, "Коммит отправлен в https://github.com/Leetisdeep/diploma-test-repo-123", "Вручную", "☐"],
]

SUMMARY: list[list[str]] = [
    ["Метрика", "Значение"],
    ["Всего тест-кейсов", "10"],
    ["UI тест-кейсов", "5"],
    ["API тест-кейсов", "5"],
    ["Позитивных сценариев", "7"],
    ["Негативных сценариев", "2"],
    ["Флакующих / перезапущенных", "0"],
    ["Открытых дефектов", "0"],
    ["Покрытие Postman-коллекции", "5 / 5 (100%)"],
    ["Уровень автоматизации", "10 / 10 (100%)"],
]


def main() -> None:
    """Собрать и сохранить книгу Excel."""
    wb = Workbook()

    ws = wb.active
    ws.title = "Test Cases"
    for row in CASES:
        ws.append(row)
    style_header(ws)
    autosize(ws, [12, 8, 38, 30, 48, 42, 10, 10])
    for r in ws.iter_rows(min_row=2):
        for c in r:
            c.alignment = WRAP

    ws2 = wb.create_sheet("Checklist")
    for row in CHECKLIST:
        ws2.append(row)
    style_header(ws2)
    autosize(ws2, [6, 60, 20, 8])

    ws3 = wb.create_sheet("Summary")
    for row in SUMMARY:
        ws3.append(row)
    style_header(ws3)
    autosize(ws3, [34, 24])

    out = "diploma_test_cases.xlsx"
    wb.save(out)
    print(f"Сохранено: {out}")


if __name__ == "__main__":
    main()
