# Épicas e historias

| Campo | Valor |
|---|---|
| Documento | Épicas e historias (fase Shaping, rol PM / Scrum Master) |
| Versión | 1.0 |
| Estado | **Aprobado** por el propietario (2026-12-07), incluidas las excepciones de verificación por evidencia y el commit de arranque |
| Fecha | 2026-12-05 |
| Entrada | `docs/prd.md` v1.2, `docs/architecture.md` v1.1, `docs/ux-spec.md` v1.1, sistema de diseño **Kairós** y lienzo **Kairós · Mockups** (aprobados) |

---

## 1. Conceptos

- **Épica:** bloque de trabajo con un objetivo propio que se entrega completo y
  termina con una retrospectiva. Cada entrega (R1…R5) se compone de varias épicas.
- **Historia:** unidad mínima de trabajo con valor comprobable. Le corresponden
  **una rama, un PR y unos tests**. Se escribe así: *Como… quiero… para…*
- **Criterio de aceptación (CA):** condición comprobable con formato
  *Dado… / Cuando… / Entonces…*. Cada CA se convierte en uno o varios tests
  marcados con `@pytest.mark.criterio("Hx.y-CAz")` (ADR-016).

## 2. Reglas del proceso

1. **Detalle justo a tiempo.** Antes de empezar una épica, sus historias se
   detallan en `docs/historias/` y las aprueba el propietario. Las épicas futuras
   solo tienen la lista de historias, que puede cambiar con lo aprendido en las
   retrospectivas.
2. **Lista para empezar (Definition of Ready):** la historia tiene sus CA
   aprobados, sus requisitos y ADR enlazados y ninguna dependencia bloqueante.
3. **Hecha (Definition of Done)** (ADR-016):
   - todos los CA tienen tests en verde en CI sobre Windows;
   - ruff, mypy e import-linter pasan sin errores;
   - la cobertura del dominio es ≥ 80 %;
   - el PR tiene descripción y evidencia;
   - el propietario ha comentado "Aprobado" y se ha hecho el merge.
4. **Tipos de verificación de los CA:**
   - **[auto]**: test de pytest. Es el tipo por defecto y el obligatorio siempre
     que sea posible.
   - **[evidencia]**: **solo** en dos casos, y la evidencia (captura, enlace o
     salida de consola) se adjunta al PR:
     - la configuración de GitHub o de servicios externos, que pytest no puede
       comprobar sin red (ADR-010). Ejemplos: que `main` rechace un push
       directo, o que CI se ponga en rojo;
     - la **fidelidad visual** de una pantalla frente a su mockup aprobado:
       capturas en los temas Egeo y Santorini junto al artboard P-xx. El
       comportamiento de esa misma pantalla sí se prueba con tests e2e [auto].
5. **Retrospectiva** al cerrar cada épica, en `docs/retros/E<n>.md`.

## 3. Mapa de épicas

| Épica | Entrega | Objetivo | Requisitos y diseño | Estado |
|---|---|---|---|---|
| **E0 Cimientos** | R1 | Repositorio, herramientas, CI y una app vacía que arranca en Windows | NFR-01/02/03/05/11/12, ADR-001…019 | **Detallada** |
| **E1 Ingesta de movimientos** | R1 | Importar CSV de Sabadell y Revolut sin duplicados, con divisas y transferencias propias | FR-04, 05, 07, 11 · P-04 | Lista |
| **E2 Conexión bancaria automática** | R1 | Sincronizar con Enable Banking a diario, con avisos de consentimiento | FR-01, 02, 03, 06; NFR-10 · P-07 | Lista |
| **E3 Categorías y presupuestos** | R1 | Reglas, correcciones y presupuestos con avisos | FR-08, 09, 10, 15 · P-05, P-06 | Lista |
| **E4 Interfaz de R1** | R1 | Tema Egeo/Santorini, logotipo, navegación, Panorama, Movimientos y copias de seguridad | FR-12, 13, 14; NFR-09, 12, 13 · P-01, P-02, P-03, P-08 | Lista |
| E5 Colchón y capacidad | R2 | Colchón por regla y por riesgo, capacidad mensual, dónde aparcarlo | FR-20, 21, 22, 80, 83 · P-09, P-10 | Pendiente |
| E6 Simulador | R2 | Monte Carlo GBM y colas gruesas, tres horizontes, aportación necesaria | FR-23…29, 82 · P-11 | Pendiente |
| E7 Inflación personal e intereses | R2 | Tu IPC frente al oficial; intereses y retenciones del año | FR-81, 84, 93; ADR-019 | Pendiente |
| E8 Asistente de compras | R2 | Productos, precios, puntuación y recomendación | FR-60…67; NFR-14 · P-12, P-13 | Pendiente |
| E9 Acceso móvil | R3 | Pantallas en el móvil por Tailscale | FR-30, 31, 32 · P-01 y P-13 móvil | Pendiente |
| E10 Cartera y datos de mercado | R4 | Registro de cartera y precios | FR-40, 41 | Pendiente |
| E11 Riesgo de cartera | R4 | Volatilidad, drawdown, VaR/CVaR, correlaciones | FR-42 | Pendiente |
| E12 Cartera simulada y backtesting | R4 | Paper trading y walk-forward | FR-43, 44 | Pendiente |
| E13 Construcción, comisiones y rebalanceo | R4 | Markowitz/risk parity/HRP, coste de comisiones, rebalanceo con aportaciones | FR-45, 85, 86 | Pendiente |
| E14 Fiscalidad de inversiones | R4 | Plusvalías, simulador de venta, compensación, fondos frente a ETFs, resumen y renta | FR-87…93; NFR-15 | Pendiente |
| E15 Banco de pruebas de modelos | R5 | Interfaz común, walk-forward, métricas, informes | FR-50, 51, 57; NFR-07 | Pendiente |
| E16 Previsión y anomalías | R5 | Saldo probabilístico y anomalías | FR-52, 53 | Pendiente |
| E17 Volatilidad y regímenes | R5 | GARCH frente a DL, HMM | FR-54, 55 | Pendiente |
| E18 Clasificador de categorías | R5 | Modelo entrenado con tus correcciones | FR-56 | Pendiente |
| E19 Compras inteligentes | R5 | Previsión de precio, calendario, parada óptima | FR-68, 69, 70 | Pendiente |

## 4. E0 — Cimientos (detallada)

**Objetivo:** al terminar, el propietario clona el repositorio en Windows, ejecuta
`uv run finanzas` y ve en el navegador una página que muestra "Backend: ok". La
página obtiene ese dato de la API. Además, `main` está protegida y CI está en verde.

| Historia | Título | Depende de |
|---|---|---|
| [H0.1](historias/H0.1-repositorio.md) | Repositorio, documentación base y protección de `main` | — |
| [H0.2](historias/H0.2-proyecto-python.md) | Proyecto Python con uv y herramientas de calidad | H0.1 |
| [H0.3](historias/H0.3-ci.md) | CI en GitHub Actions sobre Windows | H0.2 |
| [H0.4](historias/H0.4-dinero.md) | Tipo `Dinero` exacto y formato español | H0.2 |
| [H0.5](historias/H0.5-configuracion.md) | Configuración y carpeta de datos local | H0.2 |
| [H0.6](historias/H0.6-base-de-datos.md) | Base de datos SQLite con migraciones | H0.5 |
| [H0.7](historias/H0.7-cliente-http.md) | Cliente HTTP con lista blanca y red bloqueada en tests | H0.5 |
| [H0.8](historias/H0.8-esqueleto-app.md) | Esqueleto de la app: FastAPI + Dash en un proceso | H0.5 |

**Tareas del propietario en E0:**

- crear el repositorio vacío en GitHub;
- instalar Git y uv en Windows (el README lo explicará paso a paso);
- revisar cada PR;
- en H0.8, ejecutar la app en su PC y adjuntar una captura.

## 5. Listas de historias de E1–E4

Se detallarán antes de empezar cada épica.

**E1 Ingesta de movimientos**

- H1.1 Modelo de `Cuenta` y `Movimiento`, y su persistencia.
- [H1.2](historias/H1.2-datos-sinteticos.md) Generador de datos sintéticos
  (ADR-018). *Ya detallada; se movió aquí desde E0.*
- H1.3 Huella única de movimiento e ingesta idempotente (FR-05).
- H1.4 Importador CSV de Banco Sabadell (FR-04). *Necesita del propietario los
  nombres de columna del CSV y dos filas inventadas con el mismo formato.*
- H1.5 Importador CSV de Revolut (FR-04). *Necesita lo mismo.*
- H1.6 Tipos de cambio del BCE con caché y conversión a EUR (FR-07, ADR-007).
- H1.7 Detección de transferencias entre cuentas propias (FR-11).
- H1.8 Pantalla de importación de ficheros.

**E2 Conexión bancaria automática**

- H2.1 Adaptador Enable Banking: autenticación JWT y listado de cuentas (ADR-006).
- H2.2 Flujo de consentimiento y vinculación de cuentas desde la app (FR-01, FR-02).
- H2.3 Sincronización a petición con estado y fecha del último dato (FR-03, NFR-10).
- H2.4 Sincronización programada y puesta al día al arrancar (FR-03, ADR-012).
- H2.5 Aviso de caducidad del consentimiento (FR-06).
- H2.6 Arranque automático con Windows (ADR-012).

**E3 Categorías y presupuestos**

- H3.1 Categorías estándar editables (FR-08).
- H3.2 Reglas de categorización y aplicación retroactiva (FR-09).
- H3.3 Corrección manual con prioridad sobre las reglas (FR-10).
- H3.4 Presupuestos mensuales por categoría (FR-15).
- H3.5 Avisos al 80 % y al 100 % del presupuesto (FR-15).

**E4 Interfaz de R1**

Cada historia de pantalla referencia su artboard. Su fidelidad visual es un
criterio [evidencia] y su comportamiento, tests e2e.

- H4.1 Tema: tokens → CSS y plantilla Plotly, conmutador Egeo/Santorini,
  fuentes locales, logotipo e icono (sistema de diseño Kairós).
- H4.2 Estructura: barra lateral, cabecera, búsqueda y avisos (marco de P-01).
- H4.3 Panorama: bloque destacado, KPIs, evolución, avisos y últimos
  movimientos (P-01).
- H4.4 Panorama: gasto por categoría, e ingresos y gastos de 12 meses (P-01).
- H4.5 Movimientos: filtros, totales y tabla (P-02).
- H4.6 Detalle de movimiento (P-03).
- H4.7 Ajustes y datos: exportar y restaurar (P-08, NFR-13).
- H4.8 Tests de rendimiento con 5 años de datos (NFR-09).
