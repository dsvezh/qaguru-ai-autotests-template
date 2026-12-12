# Codex

**Поставить:** Codex CLI или расширение IDE, документация https://learn.chatgpt.com/docs (бывший developers.openai.com/codex).

**Подхватывается само:**
- `AGENTS.md` в корне [1];
- вложенные `AGENTS.md` - только на пути от корня репозитория до папки, где запущен Codex, и только при старте [1]. `tests/AGENTS.md` подхватится, если запустить Codex из `tests/`; из корня он его не увидит, но корневой `AGENTS.md` велит прочитать его явно;
- скиллы из `.agents/skills` [2].

**Руками:** ничего. Личные скиллы - в `~/.agents/skills` [2].

**Проверить:** спросить "какие инструкции и скиллы ты загрузил?" - в ответе `AGENTS.md` и четыре скилла.

**Хук Git:** `.codex/hooks.json` подключает `tools/hooks/guard_git.py` к `PreToolUse`. Чтобы включить хук, проверь его и подтверди доверие в разделе **Settings → Hooks** в Codex Desktop или через `/hooks` в CLI [3]. Для демонстрации попроси агента вызвать `git commit --dry-run -m demo-hook`. При активном хуке Codex остановит вызов с сообщением `BLOCKED: git commit`.

**Типовые проблемы:** изменения в `AGENTS.md` не видны - Codex читает их при старте, перезапусти сессию. Лимит размера инструкций - 32 КБ (`project_doc_max_bytes`) [1].

1. https://learn.chatgpt.com/docs/agent-configuration/agents-md
2. https://learn.chatgpt.com/docs/build-skills
3. https://learn.chatgpt.com/docs/hooks
