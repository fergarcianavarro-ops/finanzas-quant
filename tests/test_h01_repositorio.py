"""Tests de la historia H0.1: repositorio, documentación base y protección de main."""

import subprocess
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent


@pytest.mark.criterio("H0.1-CA1")
@pytest.mark.parametrize("ruta", ["clave.pem", "finanzas.db", ".env", "config.toml", ".venv/"])
def test_git_ignora_datos_y_secretos(ruta: str) -> None:
    resultado = subprocess.run(
        ["git", "check-ignore", "--quiet", "--no-index", ruta],
        cwd=RAIZ,
        check=False,
    )
    assert resultado.returncode == 0, f"git no ignora {ruta}"


@pytest.mark.criterio("H0.1-CA2")
@pytest.mark.parametrize(
    "ruta",
    [
        "README.md",
        "AGENTS.md",
        ".github/pull_request_template.md",
        "docs/brief.md",
        "docs/prd.md",
        "docs/architecture.md",
        "docs/epicas.md",
    ],
)
def test_existen_los_ficheros_base(ruta: str) -> None:
    assert (RAIZ / ruta).is_file(), f"falta {ruta}"


@pytest.mark.criterio("H0.1-CA3")
@pytest.mark.parametrize(
    "seccion",
    ["Metodología", "Reglas de arquitectura", "Git y PR", "Tests", "Privacidad de datos"],
)
def test_agents_md_contiene_las_secciones(seccion: str) -> None:
    contenido = (RAIZ / "AGENTS.md").read_text(encoding="utf-8")
    assert f"## {seccion}" in contenido, f"AGENTS.md no tiene la sección «{seccion}»"
