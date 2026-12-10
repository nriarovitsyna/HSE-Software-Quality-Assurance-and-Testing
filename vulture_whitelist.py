"""Белый список vulture: публичный API, который не вызывается внутри src."""

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.Client import Client

Client  # фасад библиотеки, используется тестами и внешним кодом
Client.get_account_manager  # доступ к менеджеру

# Каталог готовых ответов: публичные константы OperationResponse.
OperationResponse.ACCOUNT_MANAGER_RESPONSE
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE
OperationResponse.UNDEFINED_ERROR_RESPONSE
OperationResponse.SUCCEED_RESPONSE
OperationResponse.NO_MONEY_RESPONSE
OperationResponse.ENCODING_ERROR_RESPONSE
OperationResponse.ALREADY_INITIATED_RESPONSE
OperationResponse.NULL_ARGUMENT_EXCEPTION