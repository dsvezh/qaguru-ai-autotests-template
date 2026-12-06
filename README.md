# Автотесты UI + API, готовые к работе с AI-агентом

[![tests](https://github.com/yugoru/qaguru-ai-autotests-template/actions/workflows/tests.yml/badge.svg)](https://github.com/yugoru/qaguru-ai-autotests-template/actions/workflows/tests.yml)
[![Allure 3](https://img.shields.io/badge/отчет-Allure%203-orange)](https://yugoru.github.io/qaguru-ai-autotests-template/)
![Python](https://img.shields.io/badge/python-3.12+-blue)
![Playwright](https://img.shields.io/badge/UI-Playwright-2EAD33)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Шаблон проекта автотестов курса QA.GURU "AI-First QA Engineer". Тестов здесь немного - семь. Главное в шаблоне - как устроено рабочее пространство: где лежат требования, правила для агента, скиллы, проверки и отчеты, чтобы агент писал тесты, которые проверяют требования, а не просто зеленеют.

Тесты идут против живого публичного сервиса - [BookShelf API Trainer](https://qahacking.up.railway.app): REST API со [Swagger](https://qahacking.up.railway.app/docs) и [витрина](https://qahacking.up.railway.app/library), которую рисует тот же API. Поднимать ничего не нужно: склонировал, поставил, запустил. Свежий отчет последнего прогона CI - [на GitHub Pages](https://yugoru.github.io/qaguru-ai-autotests-template/).

Чтобы начать свой проект, нажми **Use this template** вверху страницы.

## Быстрый старт

Нужны Python 3.12+, [uv](https://docs.astral.sh/uv/) (или pip), `make` и Node.js 18+ для отчета Allure 3.

```bash
git clone https://github.com/yugoru/qaguru-ai-autotests-template.git
cd qaguru-ai-autotests-template
make install      # зависимости, Chromium для Playwright, Allure 3
make doctor       # окружение и доступность стенда
make test         # 6 тестов API и UI против живого сервиса
make report       # отчет Allure 3 в браузере
```

Без `make`: `uv sync`, `uv run playwright install chromium`, `npm install`, `uv run pytest --alluredir=allure-results`, `npx allure generate allure-results`, `npx allure open`.

## Что проверяют тесты

| Тест | Уровень | Правило | Что показывает |
|---|---|---|---|
| Созданная книга читается по id | API | BS-1 | проверка сути, а не только кода 201 |
| Несуществующая книга - 404 | API | BS-2 | негативный сценарий |
| ISBN из 3 цифр - 422 по полю isbn | API | BS-3 | валидация и разбор тела ошибки |
| Поиск находит книгу, созданную через API | UI + API | BS-1, BS-4 | данные готовит API, проверяет UI |
| Книга без остатка - купить нельзя | UI | BS-5 | проверка состояния, а не перевода текста |
| Поиск виден в журнале запросов витрины | UI | BS-6 | связь интерфейса и API |
| Скидка 20% от 1000 - итог 800 | API | BS-7 | **известный баг сервиса**: тест красный |

Правила BS-1..BS-7 - в [specs/requirements.md](specs/requirements.md), ожидания берутся оттуда. В сервисе намеренно заложены баги. Тест на баг лежит в `tests/known_bugs/`, в обычный прогон не входит и запускается отдельно: `make test-bugs`. Он остается красным, пока баг не исправят. Ожидание под баг не подгоняется.

Стенд общий для всех: каждый тест создает свои данные с префиксом `autotest` и удаляет их после себя.

## Карта репозитория

```
AGENTS.md                  правила для любого AI-агента: команды, границы, когда задача готова
CLAUDE.md                  одна строка @AGENTS.md - адаптер для Claude Code
.agents/skills/            скиллы (стандарт Agent Skills)
  create-test/             правило BS-x -> API- или UI-тест в стиле проекта
  triage-failure/          упавший прогон -> вердикт по каждому падению и черновик бага
  review-test/             "это тест или код, который зеленеет"
.claude/
  skills -> ../.agents/skills   симлинк: Claude Code читает скиллы только отсюда
  settings.json            хуки: запрет commit/push агентом, линтер после записи теста
specs/
  requirements.md          правила BS-1..BS-7 - источник ожиданий
  openapi.json             снимок контракта сервиса; make contract сверяет его с живым API
tests/
  AGENTS.md                что делает автотест тестом (только то, что не ловит линтер)
  api/  ui/                тесты; ui/AGENTS.md - правила для Playwright
  known_bugs/              тесты на известные баги сервиса (make test-bugs)
  support/                 клиент API, фабрика данных с уборкой, Page Object витрины
  _bad_examples/           плохие тесты, на которых проверяется линтер
tools/
  lint_tests.py            14 детерминированных правил для тестов (T001-T014)
  check_contract.py        изменился ли API сервиса с момента снимка
  audit_instructions.py    сколько текста видит агент и во что он обходится
  session_reads.py         что агент реально читал в сессиях Claude Code
  hooks/                   скрипты хуков
allurerc.mjs               настройки отчета Allure 3
.github/workflows/         CI: тесты на каждый push и каждую ночь, отчет на GitHub Pages
```

## Как здесь работает агент

Слои от просьбы к гарантии:

| Слой | Где | Гарантия |
|---|---|---|
| Правила | `AGENTS.md`, `tests/AGENTS.md`, `tests/ui/AGENTS.md` | просьба: модель может не выполнить |
| Скиллы | `.agents/skills/` | готовая процедура, подгружается по описанию |
| Линтер и проверки | `tools/lint_tests.py`, `make check` | детерминированно, если запущены |
| Хуки | `.claude/settings.json` | гарантия: код, который запускает сама обвязка агента |

Все, что можно проверить кодом, проверяет код: в `tests/AGENTS.md` остались только суждения, которые линтер проверить не может. `make audit` показывает, сколько текста агент получает в каждой сессии, `make reads` - какие файлы он на самом деле открывал.

Правила и скиллы - в одном месте для всех агентов: Claude Code, Codex, Cursor, Antigravity, Copilot, OpenCode, Qwen Code. Что какой агент читает - [docs/compatibility.md](docs/compatibility.md).

Попробуй: открой проект в своем агенте и попроси "напиши UI-тест на BS-4: поиск по части названия". Агент подхватит скилл `create-test`, напишет тест через Page Object, а хук прогонит линтер после записи файла.

## Отчет Allure 3

Тесты пишут результаты в `allure-results/`. Каждый запрос API - шаг с вложениями "Запрос" и "Ответ", у UI-теста при падении - скриншот страницы. Номера правил BS-x - теги теста.

```bash
make report                                 # собрать и открыть
npx allure agent --help                     # режим для анализа прогона AI-агентом
```

В CI отчет собирается после каждого прогона и публикуется на GitHub Pages; известные баги в нем видны как красные тесты в разделе "Учебные баги".

## Свой проект на этом шаблоне

1. **Use this template** -> новый репозиторий.
2. `BOOKSHELF_URL` в `.env` - адрес своего стенда; клиент и Page Object в `tests/support/` - под свой продукт.
3. Требования - в `specs/requirements.md` со своими номерами (`ABC-1`): линтер принимает любой префикс.
4. Снимок контракта - `python tools/check_contract.py --update` (скрипт берет `<BOOKSHELF_URL>/openapi.json`; другой путь - поправь в скрипте).
5. Удали тесты BookShelf и `tests/known_bugs/`, оставь структуру, правила и проверки.

## Все команды

```bash
make help
```

## Лицензия и авторство

MIT, см. [LICENSE](LICENSE). Учебный шаблон курса QA.GURU "AI-First QA Engineer". Стенд - BookShelf API Trainer из [QAHacking](https://qahacking.ru/).
