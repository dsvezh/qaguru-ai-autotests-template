# Трассировка: минимальная длина пароля при входе

| BS | Критерий | Кейс | Автотест |
|---|---|---|---|
| BS-12 | AC-1 | TD-LOGIN-01 | `test_login_rejects_seven_character_password` (`known_bug`) |
| BS-12 | AC-2 | TD-LOGIN-02 | `test_login_accepts_password_at_or_above_minimum[8]` |
| BS-12 | AC-3 | TD-LOGIN-03 | `test_login_accepts_password_at_or_above_minimum[9]` |
| BS-12 | AC-4 | TD-LOGIN-04 | `test_login_rejects_empty_password` (`known_bug`) |
