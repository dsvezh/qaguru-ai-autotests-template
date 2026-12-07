# Модели

Claude Code - это обвязка: агент, инструменты, правила, скиллы, хуки. Модель под ним меняется переменными окружения. Готовые профили лежат в `scripts/run/`, каждый печатает, какой адрес и какая модель используются. Ключи берутся из `.env`.

| Способ | Файл | Профиль | Для слабого ноутбука |
|---|---|---|---|
| Anthropic | [anthropic.md](anthropic.md) | `scripts/run/claude-anthropic.sh` | да, считает облако |
| DeepSeek | [deepseek.md](deepseek.md) | `scripts/run/claude-deepseek.sh` | да, считает облако |
| Ollama локально | [ollama-local.md](ollama-local.md) | `scripts/run/claude-ollama.sh` | нет, нужна видеокарта или много памяти |
| Ollama Cloud | [ollama-cloud.md](ollama-cloud.md) | `OLLAMA_MODEL=<модель>:cloud scripts/run/claude-ollama.sh` | да, считает облако |

Важно: Anthropic официально не поддерживает работу Claude Code с моделями не Claude через шлюзы [1]. Профили DeepSeek и Ollama работают, но если что-то сломается, поддержки со стороны Anthropic не будет.

Модели слабее Claude хуже следуют скиллам и хуже работают с инструментами: пропускают шаги, путают аргументы, забывают про "Готово, когда". Для урока это полезно: разница видна на `bench/`.

## OpenCode и Qwen Code

У них модель подключается их собственными настройками, профили `scripts/run/` не нужны:
- OpenCode: объект `providers` в `opencode.jsonc` (в документации V1 - `provider`), команды `/connect` и `/models`, Ollama находится сама на `http://127.0.0.1:11434`. https://opencode.ai/docs/providers/
- Qwen Code: `modelProviders` в `settings.json`, переменные `OPENAI_API_KEY`, `OPENAI_BASE_URL`, `OPENAI_MODEL`. https://qwenlm.github.io/qwen-code-docs/en/users/configuration/model-providers/

1. https://code.claude.com/docs/en/llm-gateway
