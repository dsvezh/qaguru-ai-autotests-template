# Спека фичи: минимальная длина пароля при входе

Связанное правило — [BS-12](../../requirements.md#bs-12-вход-длина-пароля). Эндпоинт — `POST /practice/login`.

## Критерии приемки

**AC-1. Пароль короче минимума (BS-12)**

- Given непустой `username` и `password` из 7 символов.
- When отправляем `POST /practice/login` с этими полями в JSON.
- Then сервис возвращает HTTP `422`.

**AC-2. Пароль минимальной длины (BS-12)**

- Given непустой `username` и `password` из 8 символов.
- When отправляем `POST /practice/login` с этими полями в JSON.
- Then сервис возвращает HTTP `200` и `{"status": "ok"}`.

**AC-3. Пароль на один символ длиннее минимума (BS-12)**

- Given непустой `username` и `password` из 9 символов.
- When отправляем `POST /practice/login` с этими полями в JSON.
- Then сервис возвращает HTTP `200` и `{"status": "ok"}`.

**AC-4. Пустой пароль (BS-12)**

- Given непустой `username` и `password` со значением `""`.
- When отправляем `POST /practice/login` с этими полями в JSON.
- Then сервис возвращает HTTP `422`.
