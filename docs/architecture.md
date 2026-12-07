# Arquitectura — App personal de finanzas cuantitativas

| Campo | Valor |
|---|---|
| Documento | Arquitectura (fase Shaping, rol Architect) |
| Versión | 1.1 |
| Estado | **Aprobado** por el propietario (1.0 y 1.1 el 2026-12-05) |
| Fecha | 2026-12-05 |
| Entrada | `docs/brief.md` v1.1 y `docs/prd.md` v1.1 (aprobados) |
| Siguiente documento | Épicas e historias (`docs/epicas.md`, `docs/historias/`) |

---

## 0. Cómo leer este documento

Cada decisión es un **ADR** (*Architecture Decision Record*). Un ADR registra el
contexto, la decisión, el porqué y sus consecuencias.

**Las decisiones aprobadas son vinculantes.** Si al implementar una historia algo no
encaja, el desarrollo se detiene y se propone una revisión del ADR afectado. Nunca
se cambia una decisión en silencio. Cada revisión cambia la versión de este
documento y queda en el historial.

## 1. Factores que guían la arquitectura

Estos son los requisitos que más condicionan el diseño:

| Factor | Origen |
|---|---|
| Los datos solo pueden estar en el ordenador del usuario | NFR-01, brief §8 |
| 0 € al mes | NFR-04 |
| Se ejecuta en **Windows** | PRD §10 |
| Todo en **Python**; el propietario no aprenderá otro lenguaje | Decisión del propietario |
| Todo debe poder comprobarse con **pytest** | Metodología |
| Proveedores externos frágiles (bancos, precios, tiendas) | Riesgos R1, R2, R4 y R9 |
| 5 h por semana: simplicidad antes que sofisticación | Riesgo R5 |

## 2. Vista general

```mermaid
flowchart LR
  subgraph PC["Ordenador Windows del usuario"]
    UI["Frontend<br/>Plotly Dash"] -- "HTTP /api/v1 (JSON)" --> API["Backend<br/>FastAPI"]
    API --> APP["Casos de uso"]
    APP --> DOM["Dominio<br/>(cálculos puros)"]
    APP --> PORTS["Puertos (interfaces)"]
    PORTS --> DB[("SQLite<br/>finanzas.db")]
    TAREAS["Tareas programadas<br/>APScheduler"] --> APP
  end
  PORTS -- HTTPS --> EB["Enable Banking<br/>(Sabadell, Revolut)"]
  PORTS -- HTTPS --> FX["Tipos de cambio BCE"]
  PORTS -- HTTPS --> MK["Precios de mercado"]
  PORTS -- HTTPS --> TI["Tiendas<br/>(Amazon.es, PcComponentes)"]
  MOVIL["Móvil (R3)"] -. "Tailscale (red privada)" .-> UI
```

La app es un único programa Python que se arranca en Windows con un comando. Dentro
tiene:

- un **backend**, que expone una API y contiene toda la lógica;
- un **frontend**, que pinta los dashboards pidiendo los datos a esa API;
- **tareas programadas**, que sincronizan bancos y precios.

---

## 3. Decisiones (ADR)

### ADR-001 · Backend FastAPI + frontend Plotly Dash, todo en Python

- **Estado:** decidida por el propietario el 2026-12-05.
- **Contexto:** se quieren dashboards ricos, acceso desde ordenador y móvil y una
  separación real entre backend y frontend, sin aprender otro lenguaje.
- **Decisión:**
  - **FastAPI** para el backend. Es una librería para crear APIs HTTP en Python
    que, además, genera documentación interactiva de la API en `/docs`.
  - **Plotly Dash** para el frontend, con **dash-bootstrap-components** para que
    el diseño se adapte al tamaño de la pantalla.
  - **Regla vinculante:** el frontend **no contiene lógica de negocio**. Solo llama
    a la API y pinta lo que recibe. Todo cálculo vive en el backend y se prueba
    con pytest.
- **Alternativas descartadas:**
  - Streamlit: mezcla backend y frontend.
  - React con TypeScript: el propietario no podría revisar el código.
- **Consecuencias:** cada pantalla necesita su endpoint. Cuesta algo más de código,
  pero cualquier cálculo se prueba sin abrir el navegador.

```python
# api/rutas/resumen.py — backend
@router.get("/resumen/patrimonio", response_model=PatrimonioOut)
def patrimonio(servicio: ServicioResumen = Depends(obtener_servicio)) -> PatrimonioOut:
    return servicio.patrimonio_actual()

# ui/paginas/resumen.py — frontend: solo pide y pinta
@callback(Output("grafico-patrimonio", "figure"), Input("intervalo", "n_intervals"))
def pintar_patrimonio(_):
    datos = cliente_api.get("/resumen/patrimonio")
    return figura_patrimonio(datos)
```

### ADR-002 · Un solo proceso: Dash montado dentro de FastAPI

- **Contexto:** en Windows es más sencillo arrancar y mantener un único programa.
  Para el acceso móvil (R3), además, es más simple tener un único puerto.
- **Decisión:**
  - Dash se **monta** dentro de la aplicación FastAPI. La API vive en `/api/v1` y
    los dashboards en `/`.
  - Todo escucha en un único puerto (8000) y **solo en `127.0.0.1`**, la dirección
    del propio ordenador. Ningún otro dispositivo de la red puede conectarse.
  - Se arranca con `uv run finanzas`.
  - Aunque estén en el mismo proceso, el frontend llama a la API **por HTTP**
    mediante un cliente (`ClienteAPI`). Así la separación es real.
- **Alternativa:** dos procesos con dos puertos. Se descarta por la complejidad
  añadida en Windows.
- **Riesgo:** que un proceso se llame a sí mismo por HTTP puede dar problemas de
  concurrencia. Se valida en la primera historia de la épica de cimientos. Si
  falla, se propone revisar este ADR y pasar a dos procesos.

### ADR-003 · Arquitectura interna hexagonal (puertos y adaptadores)

- **Contexto:**
  - Los proveedores externos (bancos, mercado, tiendas) son frágiles y pueden
    cambiar.
  - Los cálculos financieros deben poder probarse sin red ni base de datos.
- **Decisión:** el código se organiza en cuatro capas con una **regla de
  dependencias**:

| Capa | Contiene | Puede importar |
|---|---|---|
| `dominio` | Entidades y cálculos puros: dinero, movimientos, categorización, presupuestos, colchón, Monte Carlo, riesgo, compras. Sin red, disco ni base de datos. | Solo la librería estándar, numpy, pandas y scipy |
| `puertos` | Interfaces: *qué* se necesita del exterior, sin decir *cómo* | `dominio` |
| `aplicacion` | Casos de uso que combinan dominio y puertos (p. ej. "sincronizar cuenta") | `dominio`, `puertos` |
| `adaptadores`, `api`, `ui`, `tareas` | Implementaciones concretas: SQLite, Enable Banking, tiendas, FastAPI, Dash | Todo lo anterior |

  Un **puerto** es una interfaz que dice qué operaciones necesita la aplicación. Un
  **adaptador** es una clase concreta que la cumple. En Python se expresan con
  `typing.Protocol`:

```python
# puertos/bancos.py
class ProveedorBancario(Protocol):
    def obtener_movimientos(self, cuenta_id: str, desde: date) -> list[MovimientoBruto]: ...

# adaptadores/bancos/enable_banking.py — el real, usa la red
class ProveedorEnableBanking:
    def obtener_movimientos(self, cuenta_id, desde): ...  # llamada HTTPS

# adaptadores/bancos/falso.py — para tests y desarrollo, sin red
class ProveedorBancarioFalso:
    def __init__(self, movimientos): self._movs = movimientos
    def obtener_movimientos(self, cuenta_id, desde):
        return [m for m in self._movs if m.fecha >= desde]

# aplicacion/sincronizar.py — no sabe cuál de los dos recibe
def sincronizar(proveedor: ProveedorBancario, repo: RepositorioMovimientos,
                cuenta_id: str, desde: date) -> ResultadoSync: ...
```

- **Consecuencias:**
  - Cambiar de agregador o de tienda solo afecta a un adaptador.
  - Los tests usan adaptadores falsos.
  - La regla de dependencias se **comprueba automáticamente** con `import-linter`
    en cada ejecución de los tests de CI.

### ADR-004 · Persistencia en SQLite con SQLAlchemy y Alembic

- **Contexto:**
  - Hay un solo usuario y datos locales (NFR-01).
  - Volumen modesto: decenas de miles de movimientos.
  - El coste debe ser 0 € y la instalación lo más simple posible en Windows.
- **Decisión:**
  - **SQLite**: una base de datos completa guardada en **un único fichero**
    (`finanzas.db`), sin servidor que instalar. Viene incluida en Python
    (`import sqlite3`).
  - **SQLAlchemy 2.0** como **ORM**, una librería que traduce entre clases Python y
    tablas SQL.
  - **Alembic** para las **migraciones**: scripts versionados que cambian la
    estructura de la base de datos sin perder datos cuando la app evoluciona.
- **Ubicación de los datos:**
  - Todos los datos viven en `%LOCALAPPDATA%\FinanzasQuant\`: base de datos,
    caché, copias de seguridad y logs.
  - Esta carpeta está **fuera del repositorio**.
  - La ruta se obtiene con `platformdirs`.
- **Alternativas descartadas:** PostgreSQL (exige instalar y administrar un
  servidor) y DuckDB (excelente para análisis, pero innecesario por ahora).
- **Consecuencias:**
  - Una copia de seguridad es copiar el fichero, lo que facilita NFR-13.
  - Los tests de integración usan una base SQLite temporal.

### ADR-005 · Representación exacta del dinero

- **Contexto:** NFR-05. Los números de coma flotante no representan exactamente
  los decimales:

```python
>>> 0.1 + 0.2 == 0.3
False
>>> from decimal import Decimal
>>> Decimal("0.1") + Decimal("0.2") == Decimal("0.3")
True
```

- **Decisión:**
  - En el dominio, el tipo inmutable `Dinero(importe: Decimal, divisa: str)`
    representa todo importe de **contabilidad**: movimientos, saldos, presupuestos,
    precios de productos.
  - En la base de datos, los importes se guardan como **céntimos enteros**
    (`INTEGER`).
  - **Frontera explícita:** los cálculos **cuantitativos** sobre series (precios de
    activos, rentabilidades, Monte Carlo, modelos) usan `float64` de numpy. Son
    estimaciones estadísticas, no contabilidad.
  - El paso de `Dinero` a `float` y de vuelta se hace solo en funciones de
    conversión probadas.
- **Consecuencias:** sumar `float` a `Dinero` lanza un error. Así, una mezcla
  accidental falla en los tests en lugar de pasar desapercibida.

### ADR-006 · Agregador bancario: Enable Banking en modo restringido

- **Contexto:**
  - GoCardless (Nordigen) ya no admite registros nuevos.
  - Enable Banking ofrece un **modo restringido gratuito**: se registra una
    aplicación de producción y, al vincular las cuentas propias, queda activa,
    pero solo puede leer esas cuentas vinculadas.
  - Cubre Sabadell y Revolut.
- **Decisión:**
  - Adaptador `ProveedorEnableBanking` que implementa el puerto
    `ProveedorBancario`.
  - La autenticación usa un **JWT** firmado con la **clave privada** de la
    aplicación. Un JWT es un token firmado que demuestra quién hace la petición.
  - La clave privada se guarda como un fichero `.pem` en la carpeta de datos local,
    **nunca en el repositorio**.
  - Plan B (FR-04): adaptadores `ImportadorCSVSabadell` e `ImportadorCSVRevolut`,
    que implementan el mismo puerto.
- **Acción previa (propietario):** leer la sección *Restriction of Use* de los
  términos de Enable Banking, para confirmar que el uso personal en modo
  restringido está permitido. Si no lo estuviera, se revisa este ADR.
- **Consecuencias:**
  - El consentimiento con cada banco caduca y hay que renovarlo (FR-06).
  - Cada sincronización es **idempotente** (FR-05). Para eso, cada movimiento
    recibe una huella única: el identificador del banco o, si no lo hay, un hash
    de fecha, importe, concepto y cuenta.

### ADR-007 · Tipos de cambio: BCE vía Frankfurter

- **Decisión:**
  - Tipos de referencia diarios del **Banco Central Europeo**, obtenidos con la API
    gratuita Frankfurter.
  - Se guardan en caché en SQLite: cada día se descarga una sola vez.
  - Puerto `ProveedorTiposCambio`.
- **Motivo:** es la fuente oficial, gratuita y sin registro (FR-07).

### ADR-008 · Precios de mercado: yfinance con caché y fuente alternativa

- **Contexto:** no hay una fuente oficial gratuita de precios históricos de ETFs y
  acciones (riesgo R4).
- **Decisión:**
  - Puerto `ProveedorPreciosMercado`.
  - Adaptador principal: **yfinance**, una librería no oficial que lee los datos de
    Yahoo Finance.
  - Adaptador alternativo: **Stooq**, que ofrece descargas CSV gratuitas.
  - Todo precio descargado se guarda en SQLite, y solo se descarga lo que falta.
- **Consecuencias:** si yfinance deja de funcionar, se cambia de adaptador sin
  tocar el dominio. Se usa a partir de R2 (bootstrap del Monte Carlo) y en R4.

### ADR-009 · Precios de tiendas: un adaptador por tienda, sin evasión anti-bot

- **Contexto:** FR-62 y NFR-14, riesgo R9 aceptado por el propietario.
- **Decisión:**
  - Puerto `ProveedorPrecioTienda`, con un adaptador por tienda: `AmazonES` y
    `PcComponentes`.
  - Cada adaptador pide la página con **httpx**, una librería de peticiones HTTP, y
    extrae el precio con **selectolax**, un analizador de HTML. Primero busca
    datos estructurados (JSON-LD o metadatos) y, si no los hay, selectores CSS.
  - Un limitador de frecuencia, que consulta en la base de datos la fecha de la
    última petición, garantiza un máximo de una petición diaria por producto y
    tienda.
  - Si la tienda responde con un CAPTCHA o un bloqueo, el adaptador devuelve
    `Bloqueado`. No se reintenta ni se evade, y el producto pasa a registro
    manual (FR-61).
  - Los tests usan **HTML guardado** de páginas reales en `tests/fixtures/`, nunca
    la red.
- **Riesgo conocido:** Amazon bloquea con frecuencia las peticiones automáticas.
  Es probable que, para Amazon, el registro manual sea la vía habitual.

### ADR-010 · Comunicaciones externas: lista blanca y red cerrada en los tests

- **Decisión:**
  - Toda petición HTTP sale de una única función, `crear_cliente_http()`, que
    rechaza cualquier dominio que no esté en una **lista blanca** de configuración
    (NFR-02).
  - En los tests, el acceso a la red está **bloqueado** con `pytest-socket`. Un test
    que intente conectarse a internet falla.
- **Consecuencias:** la privacidad se comprueba con tests, no con promesas.

### ADR-011 · Secretos y configuración

- **Decisión:**
  - La configuración se carga con **pydantic-settings**: valores por defecto, más un
    fichero `config.toml` en la carpeta de datos local.
  - Los secretos se guardan en el **Administrador de credenciales de Windows**
    mediante la librería `keyring`. Son el identificador de la aplicación de
    Enable Banking y la ruta de su clave.
  - La clave `.pem` vive en la carpeta de datos local.
  - `.gitignore` excluye `*.pem`, `*.db`, `.env` y `config.toml`.
  - **gitleaks** busca secretos antes de cada commit y también en CI (NFR-03).

### ADR-012 · Tareas programadas: APScheduler más el arranque de Windows

- **Contexto:** FR-03 y FR-62 piden sincronizar a diario, pero el ordenador no está
  siempre encendido.
- **Decisión:**
  - **APScheduler**, una librería de tareas programadas que se ejecuta dentro de la
    propia app.
  - Tareas: sincronización bancaria diaria, precios de tiendas y precios de mercado.
  - **Puesta al día al arrancar:** si la última sincronización tiene más de 24 h,
    se lanza al iniciar la app.
  - El **Programador de tareas de Windows** arranca la app, minimizada, al iniciar
    sesión. Se configura con un script incluido en el repositorio.
- **Consecuencias:** con el ordenador apagado no se sincroniza nada (riesgo R8,
  aceptado).

### ADR-013 · Acceso móvil (R3): Tailscale

- **Contexto:** los datos están solo en el PC (NFR-01), el coste debe ser 0 € y el
  acceso tiene que ser privado (FR-31).
- **Decisión:**
  - **Tailscale**, una VPN que crea una red privada cifrada entre los dispositivos
    del usuario. Su plan Personal es gratuito para uso no comercial.
  - `tailscale serve` publica el puerto 8000 **solo** dentro de esa red privada.
    No se abre ningún puerto a internet.
  - La app sigue escuchando solo en `127.0.0.1`.
- **Se implementa en R3.** Se decide ahora para que nada de R1 y R2 lo impida.

### ADR-014 · Stack cuantitativo y de machine learning, por fases

- **Decisión:**
  - **R1 y R2:** numpy, pandas, scipy. El Monte Carlo se vectoriza con numpy, y la
    reproducibilidad se consigue con `np.random.default_rng(semilla)` (NFR-08).
  - **R4:** statsmodels y PyPortfolioOpt (o implementación propia de HRP, a decidir
    en la historia).
  - **R5:** scikit-learn, arch (GARCH), hmmlearn (HMM), PyTorch en CPU por defecto
    y modelos foundation (Chronos o TimesFM) si caben en el equipo.
  - Las librerías de cada fase se agrupan en `pyproject.toml` (grupos `quant` y
    `ml`). Así la instalación de R1 es ligera.
- **Revisión obligatoria antes de R5:** este ADR se revisará con el hardware real
  del propietario (GPU sí o no, memoria) y con la gestión de experimentos.

### ADR-015 · Entorno y herramientas de proyecto

| Herramienta | Para qué |
|---|---|
| **Python 3.12** | Versión del lenguaje |
| **uv** | Crea el entorno aislado del proyecto, instala dependencias y fija sus versiones exactas en `uv.lock`, para que funcione igual en todos los ordenadores |
| **ruff** | Revisa el estilo y los errores comunes del código y lo formatea |
| **mypy** | Comprueba los tipos (modo estricto en `dominio`) |
| **pytest**, pytest-cov | Tests y cobertura |
| **hypothesis** | Tests basados en propiedades: genera cientos de entradas aleatorias para comprobar invariantes, p. ej. "la suma de categorías = gasto total" |
| **pytest-socket** | Bloquea la red en los tests (ADR-010) |
| **time-machine** | Fija la fecha en los tests ("hoy es 2026-12-31") |
| **Playwright** (pytest-playwright) | Tests de extremo a extremo de las pantallas: abre la app en un navegador automático |
| **import-linter** | Verifica la regla de dependencias (ADR-003) |
| **pre-commit** | Ejecuta ruff, gitleaks y otras comprobaciones antes de cada commit |

### ADR-016 · Estrategia de tests y trazabilidad

- **Niveles:**
  1. **Unitarios** (`tests/unit/`): dominio puro. Rápidos, la mayoría de los tests.
  2. **Integración** (`tests/integration/`): adaptadores con SQLite temporal y
     respuestas o HTML grabados.
  3. **API** (`tests/api/`): endpoints con el `TestClient` de FastAPI.
  4. **Extremo a extremo** (`tests/e2e/`): flujos clave de pantalla con
     Playwright.
- **Trazabilidad:** cada criterio de aceptación tiene al menos un test marcado con
  su identificador. Así se puede listar qué tests cubren una historia:

```python
@pytest.mark.criterio("H1.3-CA2")
def test_importar_dos_veces_no_duplica(repo_temporal, movimientos_ejemplo):
    importar(repo_temporal, movimientos_ejemplo)
    importar(repo_temporal, movimientos_ejemplo)
    assert repo_temporal.contar() == len(movimientos_ejemplo)
```

  Con `pytest -m criterio -k H1.3` se ejecutan solo los tests de esa historia.
- **Definición de "hecho":** todos los criterios de la historia tienen tests en
  verde en CI; cobertura del dominio ≥ 80 % (NFR-11); ruff, mypy e import-linter
  sin errores.

### ADR-017 · Git, GitHub y CI

- **Repositorio:** `github.com/fergarcianavarro-ops/finanzas-quant`, **público**
  (nombre confirmado por el propietario el 2026-12-05).
- **CI** (*Integración Continua*): **GitHub Actions** ejecuta automáticamente, en
  cada PR y en cada cambio de `main`, ruff, mypy, import-linter, gitleaks y pytest
  con cobertura, sobre **`windows-latest`** (el sistema operativo real de la app).
  Es gratuito en repositorios públicos. El resultado verde o rojo es la evidencia
  que exige la definición de "hecho".
- **Protección de `main`** (ruleset de GitHub):
  - prohibido hacer push directo;
  - prohibido el *force push* y el borrado;
  - merge solo mediante PR;
  - CI en verde obligatorio.
- **Revisión:** GitHub no permite aprobar un PR propio. Por eso la revisión del
  propietario consiste en leer el PR y escribir un comentario "Aprobado" antes de
  hacer el merge. Si los PR llegan a crearse desde una cuenta distinta, se
  exigirá además una aprobación formal.
- **Convenciones:**
  - Ramas: `historia/<épica>.<historia>-<descripcion>`, p. ej.
    `historia/1.3-importacion-csv`.
  - Commits pequeños con prefijo: `feat:`, `fix:`, `test:`, `docs:`,
    `refactor:`, `chore:`.
  - Merge con **squash**: los commits de la rama se agrupan en uno solo en `main`.
  - Plantilla de PR: historia, criterios cubiertos, evidencia de CI y capturas si
    hay cambios de pantalla.

### ADR-018 · Flujo de desarrollo y privacidad de los datos reales

- **Decisión:**
  - Claude desarrolla en su propio espacio de trabajo **solo con datos sintéticos**.
    Un generador (`finanzas.dev.datos_sinteticos`) crea movimientos verosímiles de
    varios años.
  - Los datos y las credenciales reales **solo existen en el PC del propietario**.
  - Ciclo de cada historia:
    1. Claude crea la rama, los tests y el código.
    2. Claude abre el PR con la evidencia de CI.
    3. El propietario revisa y hace el merge.
    4. El propietario ejecuta `git pull` y `uv run finanzas` en su PC.
- **Consecuencia:** algunas comprobaciones con bancos reales (p. ej. la primera
  conexión con Sabadell) **las ejecuta el propietario**. Se guían paso a paso y
  sus resultados se anotan en el PR.

### ADR-019 · Datos fiscales e IPC oficial

- **Contexto:**
  - FR-81 necesita el IPC oficial.
  - FR-84 a FR-93 necesitan tramos y reglas fiscales.
  - NFR-02 limita las comunicaciones externas.
  - NFR-15 exige que las tablas fiscales estén versionadas.
- **Decisión:**
  - **IPC:** API JSON pública y gratuita del **INE**, con un adaptador
    `ProveedorIPC` y caché en SQLite. Su dominio se añade a la lista blanca de
    ADR-010.
  - **Tipos de las Letras del Tesoro y TAE de cuentas:** entrada manual (FR-83).
    No se añade ninguna fuente externa.
  - **Fiscalidad:** módulo puro `dominio/fiscalidad/` (sin red), que lee las
    tablas de `config/fiscal/<ejercicio>.toml`. Las tablas forman parte del
    repositorio porque son públicas y no son datos personales. La versión de la
    tabla se muestra en cada cálculo (FR-93).
- **Consecuencia:** cada cambio normativo es un cambio de configuración más sus
  tests con ejemplos de la AEAT, no un cambio de código.

---

## 4. Estructura del repositorio

```text
finanzas-quant/
├── AGENTS.md                 # reglas del proyecto para agentes (y personas)
├── README.md                 # cómo instalar y arrancar en Windows
├── pyproject.toml            # dependencias y configuración de herramientas
├── uv.lock                   # versiones exactas fijadas
├── .pre-commit-config.yaml
├── .github/
│   ├── workflows/ci.yml
│   └── pull_request_template.md
├── docs/
│   ├── brief.md  prd.md  architecture.md  epicas.md
│   ├── historias/            # una historia por fichero
│   └── retros/               # una retrospectiva por épica
├── scripts/
│   └── instalar_tarea_windows.ps1
├── src/finanzas/
│   ├── dominio/              # dinero, movimientos, categorizacion, presupuestos,
│   │                         # colchon, montecarlo, riesgo, compras
│   ├── puertos/              # Protocols: bancos, repositorios, mercado, tiendas…
│   ├── aplicacion/           # casos de uso
│   ├── adaptadores/
│   │   ├── persistencia/     # SQLAlchemy + migraciones Alembic
│   │   ├── bancos/           # enable_banking, csv_sabadell, csv_revolut, falso
│   │   ├── divisas/          # frankfurter
│   │   ├── mercado/          # yfinance, stooq
│   │   └── tiendas/          # amazon_es, pccomponentes
│   ├── api/                  # FastAPI: rutas y esquemas
│   ├── ui/                   # Dash: páginas, componentes, tema visual
│   ├── tareas/               # APScheduler
│   ├── dev/                  # generador de datos sintéticos
│   ├── config.py
│   └── main.py               # `uv run finanzas`
└── tests/
    ├── unit/  integration/  api/  e2e/
    └── fixtures/             # CSV de ejemplo, JSON y HTML grabados
```

## 5. Modelo de dominio inicial

El esquema detallado se define historia a historia. Estas son las entidades
previstas:

| Entrega | Entidades |
|---|---|
| R1 | `Cuenta`, `Movimiento`, `Categoria`, `ReglaCategorizacion`, `Presupuesto`, `Consentimiento`, `TipoCambio`, `Sincronizacion` |
| R2 | `ObjetivoColchon`, `ParametrosSimulacion`, `ResultadoSimulacion`, `Producto`, `ObservacionPrecio`, `EvaluacionCompra` |
| R4 | `Activo`, `PrecioActivo`, `Cartera`, `Posicion`, `Operacion`, `CarteraSimulada` |
| R5 | `Experimento`, `ResultadoEvaluacion`, `EventoDescuento` |

## 6. Trazabilidad de requisitos no funcionales

| NFR | ADR |
|---|---|
| NFR-01 Localidad de datos | ADR-004, ADR-018 |
| NFR-02 Comunicaciones limitadas | ADR-010 |
| NFR-03 Secretos fuera de git | ADR-011, ADR-017 |
| NFR-04 Coste 0 € | ADR-004, 006, 007, 008, 013, 017 |
| NFR-05 Exactitud monetaria | ADR-005 |
| NFR-06 Corrección de cálculos | ADR-016 |
| NFR-07 Sin look-ahead | ADR-016 (tests del particionado), ADR-014 |
| NFR-08 Reproducibilidad | ADR-014 |
| NFR-09 Rendimiento | ADR-004, ADR-014; tests de rendimiento en ADR-016 |
| NFR-10 Resiliencia | ADR-003, ADR-008, ADR-009 |
| NFR-11 Calidad | ADR-015, ADR-016, ADR-017 |
| NFR-12 Idioma y formato | Módulo `ui/formato.py` con tests |
| NFR-13 Copias de seguridad | ADR-004 |
| NFR-14 Precios de tiendas | ADR-009 |

## 7. Riesgos técnicos abiertos

| # | Riesgo | Cuándo se resuelve |
|---|---|---|
| T1 | Que el proceso se llame a sí mismo por HTTP (ADR-002) | Primera historia de cimientos |
| T2 | Términos de uso de Enable Banking en modo restringido (ADR-006) | Antes de la épica de agregación bancaria (lo comprueba el propietario) |
| T3 | Bloqueos de Amazon (ADR-009) | Historia de obtención de precios (R2) |
| T4 | Hardware para deep learning (ADR-014) | Revisión antes de R5 |

## 8. Glosario (adiciones)

| Término | Definición |
|---|---|
| **ADR** | Registro de una decisión de arquitectura: contexto, decisión, motivo y consecuencias. |
| **Endpoint** | Una URL concreta de una API que responde a un tipo de petición (p. ej. `GET /api/v1/resumen/patrimonio`). |
| **Puerto / adaptador** | Interfaz que declara lo que la aplicación necesita del exterior / clase concreta que la implementa. |
| **ORM** | Librería que traduce entre objetos Python y filas de tablas SQL. |
| **Migración** | Script versionado que modifica la estructura de la base de datos conservando los datos. |
| **JWT** | JSON Web Token: un conjunto de datos firmado con una clave privada que demuestra la identidad de quien hace la petición. |
| **CI** | Integración Continua: ejecución automática de comprobaciones y tests en cada cambio propuesto. |
| **VPN** | Red privada virtual: conecta dispositivos de forma cifrada como si estuvieran en la misma red local. |
| **Test de extremo a extremo (e2e)** | Test que ejercita la app completa como lo haría el usuario, desde la pantalla hasta la base de datos. |
