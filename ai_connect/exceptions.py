"""Исключения AI Connect."""


class AIConnectError(Exception):
    """Базовое исключение библиотеки."""


class AuthenticationError(AIConnectError):
    """Провайдер отклонил авторизацию."""


class RateLimitError(AIConnectError):
    """Провайдер ограничил частоту запросов."""


class ProviderError(AIConnectError):
    """Ошибка при обращении к API провайдера."""
