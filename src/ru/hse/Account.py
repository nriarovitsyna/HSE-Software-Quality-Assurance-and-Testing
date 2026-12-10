import random
from typing import Optional

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse


class Account:
    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None

        r = random.Random(hash(login))
        for i in range(len(self._private_key)):
            self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"

    def get_login(self) -> str:
        return self.login

    def get_active_session(self):
        return self.active_session

    def withdraw(self, amount):
        storage = self.storage
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        session = self.active_session
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        response = storage.withdraw(self.login, session, amount)
        errors = self._common_errors()
        errors[OperationResponse.INCORRECT_SESSION] = (
            OperationResponse.INCORRECT_SESSION_RESPONSE
        )
        float_codes = (OperationResponse.NO_MONEY, OperationResponse.SUCCEED)
        return self._translate_response(response, errors, float_codes)

    def deposit(self, amount):
        storage = self.storage
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        session = self.active_session
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        response = storage.deposit(self.login, session, amount)
        errors = self._common_errors()
        float_codes = (OperationResponse.SUCCEED,)
        return self._translate_response(response, errors, float_codes)

    def get_balance(self):
        storage = self.storage
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        session = self.active_session
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        response = storage.get_balance(self.login, session)
        errors = self._common_errors()
        errors[OperationResponse.INCORRECT_SESSION] = OperationResponse(
            OperationResponse.INCORRECT_SESSION
        )
        float_codes = (OperationResponse.SUCCEED,)
        return self._translate_response(response, errors, float_codes)

    @staticmethod
    def _common_errors():
        return {
            OperationResponse.CONNECTION_ERROR: (
                OperationResponse.CONNECTION_ERROR_RESPONSE
            ),
            OperationResponse.NOT_LOGGED: OperationResponse.NOT_LOGGED_RESPONSE,
        }

    @staticmethod
    def _translate_response(response, fixed_answers, float_codes):
        code = response.code
        if code in fixed_answers:
            return fixed_answers[code]
        if code == OperationResponse.UNDEFINED_ERROR:
            return response
        if code in float_codes and isinstance(response.body, float):
            return OperationResponse(code, response.body)
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def init_data_storage(self, accounts_data):
        self.storage = accounts_data
