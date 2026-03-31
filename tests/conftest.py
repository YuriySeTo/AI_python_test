import pytest

# Фикстура для учетных данных стандартного пользователя
@pytest.fixture
def standard_user():
    """
    Предоставляет учетные данные для стандартного пользователя.
    """
    return "standard_user", "secret_sauce"

# Фикстура для учетных данных заблокированного пользователя
@pytest.fixture
def locked_out_user():
    """
    Предоставляет учетные данные для заблокированного пользователя.
    """
    return "locked_out_user", "secret_sauce"

# Фикстура для информации при оформлении заказа
@pytest.fixture
def checkout_info():
    """
    Предоставляет данные пользователя для процесса оформления заказа.
    """
    return "John", "Doe", "12345"
