import allure
import pytest

from tests.support.asserts import assert_status

pytestmark = [allure.epic("BookShelf API"), allure.feature("Вход")]


@allure.title("Вход: пароль из {password_length} символов - статус ok")
@pytest.mark.req("BS-12")
@pytest.mark.parametrize("password_length", [8, 9])
def test_login_accepts_password_at_or_above_minimum(api, password_length):
    password = "a" * password_length

    response = api.practice_login(username="autotest_bs12", password=password)

    assert_status(response, 200)
    assert response.json() == {"status": "ok"}


@allure.title("Вход: пустой пароль - ошибка 422")
@pytest.mark.req("BS-12")
def test_login_rejects_empty_password(api):
    response = api.practice_login(username="autotest_bs12", password="")

    assert_status(response, 422)
