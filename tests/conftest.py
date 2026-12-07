"""Configuración común de pytest.

El marcador `criterio` enlaza cada test con el criterio de aceptación que
verifica (ADR-016). En H0.2 su registro pasa a `pyproject.toml`.
"""


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "criterio(id): criterio de aceptación que verifica el test, p. ej. 'H0.1-CA1'"
    )
