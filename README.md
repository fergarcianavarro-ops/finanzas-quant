# Kairós

> El momento oportuno para tu dinero.

Kairós es una app personal de finanzas cuantitativas. Hace tres cosas:

- agrega las cuentas de Banco Sabadell y Revolut;
- muestra tu situación en dashboards;
- aplica finanzas cuantitativas y series temporales (Monte Carlo, riesgo de
  cartera y, más adelante, modelos de deep learning) para ayudarte a decidir.

Funciona **solo en tu ordenador**: tus datos no salen de él.

> **Estado:** en construcción, épica E0 (Cimientos). Las instrucciones para
> instalar y arrancar la app se completarán en las historias H0.2 (entorno
> Python) y H0.8 (primera pantalla).

## Documentación

Todo el proyecto se define antes de construirse (Spec-Driven Development):

| Documento | Contenido |
|---|---|
| [`docs/brief.md`](docs/brief.md) | Problema, visión, alcance y esencia de Kairós |
| [`docs/prd.md`](docs/prd.md) | Requisitos funcionales y no funcionales, y plan de entregas R1–R5 |
| [`docs/architecture.md`](docs/architecture.md) | Decisiones de arquitectura (ADR-001 a ADR-019) |
| [`docs/ux-spec.md`](docs/ux-spec.md) | Especificación de interfaz, temas Egeo y Santorini |
| [`docs/diseno/tokens.json`](docs/diseno/tokens.json) | Tokens del sistema de diseño Kairós |
| [`docs/epicas.md`](docs/epicas.md) | Épicas E0–E19 y proceso de trabajo |
| [`docs/historias/`](docs/historias/) | Una historia por fichero, con sus criterios de aceptación |
| [`AGENTS.md`](AGENTS.md) | Reglas del proyecto |

## Cómo arrancarlo

Por ahora solo se pueden ejecutar los tests de estructura del repositorio.
Necesitas **Git** y **Python 3.12** instalados.

```powershell
git clone https://github.com/fergarcianavarro-ops/finanzas-quant.git
cd finanzas-quant
python -m pip install pytest
python -m pytest
```

A partir de H0.2 el entorno se gestionará con **uv**, y el arranque será
`uv run finanzas`.

## Cómo se trabaja

Una rama y un PR por historia, con sus tests en verde y la revisión del
propietario antes del merge. El detalle está en [`AGENTS.md`](AGENTS.md).
