# Codex

**Поставить:** Codex CLI или расширение IDE, документация https://learn.chatgpt.com/docs (бывший developers.openai.com/codex).

**Подхватывается само:**
- `AGENTS.md` в корне [1];
- вложенные `AGENTS.md` - только на пути от корня репозитория до папки, где запущен Codex, и только при старте [1]. `tests/AGENTS.md` подхватится, если запустить Codex из `tests/`; из корня он его не увидит, но корневой `AGENTS.md` велит прочитать его явно;
- скиллы из `.agents/skills` [2].

**Руками:** ничего. Личные скиллы - в `~/.agents/skills` [2].

**Проверить:** спросить "какие инструкции и скиллы ты загрузил?" - в ответе `AGENTS.md` и пять скиллов.

**Хук Git.** `.codex/hooks.json` подключает `tools/hooks/guard_git.py` к `PreToolUse`. Скрипт возвращает `permissionDecision: "deny"` для запрещённых команд. Проверь хук и подтверди доверие в **Settings → Hooks** в Codex Desktop или через `/hooks` в CLI [3].

Если файл хука появился после начала чата, открой новый чат в том же проекте. Попроси агента выполнить `git commit --dry-run -m demo-hook`. Сообщение `Command blocked by PreToolUse hook: BLOCKED: git commit` подтверждает блокировку. Ошибка доступа к `.git/index.lock` означает, что Git уже запустился.

**Типовые проблемы:** изменения в `AGENTS.md` не видны - Codex читает их при старте, перезапусти сессию. Лимит размера инструкций - 32 КБ (`project_doc_max_bytes`) [1].

1. https://learn.chatgpt.com/docs/agent-configuration/agents-md
2. https://learn.chatgpt.com/docs/build-skills
3. https://learn.chatgpt.com/docs/hooks
