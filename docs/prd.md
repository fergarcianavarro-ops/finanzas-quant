# PRD — App personal de finanzas cuantitativas

| Campo | Valor |
|---|---|
| Documento | PRD, Product Requirements Document (fase Shaping, rol PM) |
| Versión | 1.2 |
| Estado | **Aprobado** por el propietario (1.0–1.2 el 2026-12-05) |
| Fecha | 2026-12-05 |
| Entrada | `docs/brief.md` v1.1 |

### Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2026-12-05 | Versión inicial aprobada. |
| 1.2 | 2026-12-05 | Herramientas cuantitativas personales y fiscalidad (brief línea E): FR-80 a FR-93, NFR-15. |
| 1.1 | 2026-12-05 | Asistente de compras (línea D del brief): FR-60 a FR-70 repartidos entre R2 y R5, NFR-02 ampliado, NFR-14 nuevo, métrica de R2 y glosario. |
| Siguiente documento | Arquitectura (`docs/architecture.md`) |

---

## 1. Propósito del documento

El PRD define **qué** debe hacer la app y **qué propiedades** debe cumplir. No
define **cómo** se construye: eso corresponde al documento de arquitectura.

Todos los requisitos deben ser **comprobables**. En la fase de historias, cada
requisito se descompone en criterios de aceptación, y cada criterio se convierte
en un test de pytest.

### Convenciones

- **FR-xx**: requisito funcional, algo que la app hace.
- **NFR-xx**: requisito no funcional, una propiedad que la app cumple
  (privacidad, rendimiento, coste…).
- **Prioridad (MoSCoW)** dentro de cada entrega:
  - **Must**: sin esto la entrega no se considera terminada.
  - **Should**: importante; se hace salvo que haya un motivo para aplazarlo.
  - **Could**: deseable, solo si sobra tiempo.
  - **Won't (por ahora)**: descartado de forma explícita en esta versión.
- **Trazabilidad:** la columna "Brief" indica de qué línea del brief sale cada
  requisito (A1…C1, T1, T2).

## 2. Objetivos y métricas de éxito

Se heredan del brief (sección 5, objetivos O1–O5, y sección 11). Para cada
entrega se concretan así:

| Entrega | Métrica de éxito |
|---|---|
| R1 | El usuario consulta su situación global en la app y no en las apps de sus bancos. Al menos el 90 % de los movimientos de un mes quedan categorizados sin intervención manual tras el primer mes de reglas. |
| R2 | El usuario conoce su objetivo de fondo de emergencia y cuánto puede invertir al mes, y ha simulado al menos un plan en cada horizonte. Consulta el asistente de compras antes de cualquier compra de más de 100 €. |
| R3 | El usuario consulta los dashboards desde el móvil. |
| R4 | Antes de su primera inversión real, el usuario ha evaluado su cartera en el panel de riesgo y en la cartera simulada. |
| R5 | Cada modelo tiene un informe de evaluación walk-forward frente a sus referencias naive. |

## 3. Usuario y escenarios principales

**Usuario único:** el propietario. Es físico y programa en Python. Empieza a
trabajar, todavía **no tiene colchón de emergencia ni objetivos de inversión
definidos**, y quiere razonar a **corto, medio y largo plazo**.

| # | Escenario |
|---|---|
| E1 | "Abro la app y veo cuánto dinero tengo en total, cuánto he gastado este mes y en qué." |
| E2 | "Recibo un aviso porque este mes llevo gastado más de lo presupuestado en ocio." |
| E3 | "La app me dice cuánto me falta para completar mi colchón de emergencia y a qué ritmo lo estoy llenando." |
| E4 | "Simulo qué pasaría si invierto 200 € al mes durante 2, 7 o 25 años, y veo el rango de resultados posibles, no solo una media." |
| E5 | "Antes de comprar un ETF, lo añado a una cartera simulada y veo su riesgo y cómo se habría comportado." |
| E6 | "Entreno un modelo nuevo y el laboratorio me dice, con números, si gana a la referencia ingenua." |
| E7 | "Quiero unos auriculares. Los doy de alta y la app me dice si mis finanzas me lo permiten ahora y si su precio está bajo o me conviene esperar." |

### Definición de horizontes

Se usarán en todo el producto:

| Horizonte | Plazo |
|---|---|
| Corto | ≤ 3 años |
| Medio | > 3 y ≤ 10 años |
| Largo | > 10 años |

## 4. Plan de entregas (releases)

Cada entrega deja la app en un estado usable. El orden fue aprobado por el
usuario el 2026-12-05.

| Entrega | Nombre | Contenido (brief) | Motivo del orden |
|---|---|---|---|
| **R1** | Mi dinero en un sitio | A1, A2 (reglas), T1 (dashboards base), presupuestos | Base de datos limpia para todo lo demás. Valor inmediato. |
| **R2** | ¿Cuánto puedo invertir? | A5, fondo de emergencia, B1, D1, D3, parte estadística de D2, E1–E4, E7 (intereses) | Es la decisión que el usuario tiene delante. El historial de precios empieza a acumularse cuanto antes. |
| **R3** | Acceso móvil | T2 | Requiere que R1 y R2 existan para tener algo que consultar. |
| **R4** | Mi cartera | B2, B6, B5, E5, E6, E7 (inversiones) | Necesario antes de invertir dinero real de forma continuada. |
| **R5** | Laboratorio | C1, A3, A4, B3, B4, A2 (clasificador ML), D2 (previsión de precio y parada óptima) | El deep learning necesita meses de historial propio y datos limpios. |

## 5. Requisitos funcionales

### R1 — Mi dinero en un sitio

| ID | Requisito | Prioridad | Brief |
|---|---|---|---|
| FR-01 | La app permite conectar las cuentas de **Banco Sabadell** mediante un agregador PSD2, con el flujo de consentimiento del banco. | Must | A1 |
| FR-02 | La app permite conectar las cuentas de **Revolut** mediante el mismo agregador. | Must | A1 |
| FR-03 | La app sincroniza saldos y movimientos **a petición del usuario** y, además, de forma **programada** al menos una vez al día mientras el ordenador está encendido. | Must | A1 |
| FR-04 | La app importa movimientos desde los **ficheros CSV/Excel** que exportan Sabadell y Revolut (plan B). | Must | A1 |
| FR-05 | Importar o sincronizar dos veces los mismos datos **no duplica** movimientos (operación idempotente). | Must | A1 |
| FR-06 | La app avisa del **vencimiento del consentimiento** bancario al menos 7 días antes y guía su renovación. | Should | A1 |
| FR-07 | Los movimientos en **otras divisas** (Revolut) se convierten a EUR con el tipo de cambio oficial del día del movimiento. Se conserva el importe original. | Should | A1 |
| FR-08 | Cada movimiento tiene una **categoría**. La app incluye un conjunto de categorías estándar que el usuario puede renombrar, crear y eliminar. | Must | A2 |
| FR-09 | El usuario define **reglas de categorización** (p. ej. "concepto contiene MERCADONA → Alimentación"), que se aplican a los movimientos nuevos y, si lo pide, a los existentes. | Must | A2 |
| FR-10 | El usuario puede **corregir manualmente** la categoría de un movimiento. La corrección prevalece sobre las reglas y se guarda (servirá de dato de entrenamiento en R5). | Must | A2 |
| FR-11 | Las **transferencias entre cuentas propias** (p. ej. Sabadell → Revolut) se detectan y se excluyen del cómputo de ingresos y gastos. | Must | A1/A2 |
| FR-12 | **Dashboard de resumen:** patrimonio total y por cuenta, y su evolución en el tiempo. | Must | T1 |
| FR-13 | **Dashboard de flujo:** ingresos frente a gastos por mes, tasa de ahorro mensual y gasto por categoría. | Must | T1 |
| FR-14 | **Explorador de movimientos:** tabla con filtros por fecha, cuenta, categoría, importe y texto. | Must | T1 |
| FR-15 | El usuario define un **presupuesto mensual por categoría**. La app muestra el grado de consumo y **avisa dentro de la app** al superar el 80 % y el 100 %. | Should | T1 |

### R2 — ¿Cuánto puedo invertir?

| ID | Requisito | Prioridad | Brief |
|---|---|---|---|
| FR-20 | **Fondo de emergencia:** la app calcula un objetivo igual a N meses de gasto esencial medio, a partir de los datos reales. N es configurable (valor por defecto: 6). El usuario marca qué categorías son esenciales. | Must | A5 |
| FR-21 | La app muestra el **progreso** del fondo de emergencia, el ritmo de llenado y la fecha estimada para completarlo. | Must | A5 |
| FR-22 | **Capacidad de inversión mensual:** la app calcula cuánto se puede invertir cada mes. Usa un ahorro mensual representativo y robusto frente a meses atípicos, y prioriza completar el fondo de emergencia antes de invertir. El método de cálculo se muestra al usuario. | Must | A5 |
| FR-23 | **Simulador Monte Carlo:** dado un capital inicial, una aportación mensual, un horizonte y una cartera de ejemplo (p. ej. renta variable global, renta fija o una mezcla), la app simula trayectorias y muestra la distribución de resultados (percentiles 5, 25, 50, 75 y 95) en un gráfico de abanico. | Must | B1 |
| FR-24 | El simulador ofrece **al menos dos modelos de rentabilidad**: uno gaussiano (movimiento browniano geométrico) y otro con **colas gruesas** (p. ej. bootstrap de rentabilidades históricas o t de Student). Se pueden comparar en la misma pantalla. | Must | B1 |
| FR-25 | El simulador muestra la **probabilidad de pérdida** al final del horizonte y la distribución del **drawdown máximo**. | Must | B1 |
| FR-26 | El usuario puede fijar un **objetivo opcional** (X € en N años). La app muestra la probabilidad de alcanzarlo. Sin objetivo, solo muestra la distribución de resultados. | Should | B1 |
| FR-27 | Los resultados pueden verse en **términos reales**, descontando una inflación configurable. | Should | B1 |
| FR-28 | La app ofrece una vista que compara **los tres horizontes** (corto, medio, largo) para el mismo plan. | Should | B1 |
| FR-29 | Una simulación con la misma **semilla aleatoria** y los mismos parámetros da exactamente el mismo resultado. | Must | B1 |

### R3 — Acceso móvil

| ID | Requisito | Prioridad | Brief |
|---|---|---|---|
| FR-30 | Todos los dashboards de R1 y R2 son consultables desde el **navegador del móvil**, con un diseño que se adapta a la pantalla (responsive). | Must | T2 |
| FR-31 | El acceso desde el móvil es **privado**: solo los dispositivos del usuario pueden llegar a la app. | Must | T2 |
| FR-32 | Si el ordenador está apagado o inaccesible, el móvil muestra un mensaje claro en lugar de un error genérico. | Should | T2 |

### R4 — Mi cartera

| ID | Requisito | Prioridad | Brief |
|---|---|---|---|
| FR-40 | El usuario registra su **cartera real** (posiciones y operaciones) a mano o importando extractos del broker. | Must | B2 |
| FR-41 | La app descarga **precios históricos** de los activos de la cartera desde una fuente gratuita y los guarda en local para no repetir descargas. | Must | B2 |
| FR-42 | **Panel de riesgo:** volatilidad anualizada, drawdown máximo, VaR y CVaR (histórico y paramétrico) a un nivel de confianza configurable, y matriz de correlaciones. | Must | B2 |
| FR-43 | **Cartera simulada (paper trading):** el usuario crea carteras ficticias con operaciones simuladas y sigue su evolución con precios reales. | Must | B6 |
| FR-44 | **Backtesting:** la app evalúa una estrategia de inversión periódica o de rebalanceo con validación walk-forward, **incluyendo comisiones e impuestos** configurables. | Must | B6 |
| FR-45 | **Construcción de cartera:** la app calcula pesos con Markowitz (mínima varianza y máximo Sharpe), risk parity y HRP, y compara sus resultados fuera de muestra. | Should | B5 |

### R5 — Laboratorio

| ID | Requisito | Prioridad | Brief |
|---|---|---|---|
| FR-50 | **Banco de pruebas:** todos los modelos de series temporales se evalúan con la misma interfaz, los mismos datos y validación walk-forward. Las referencias **naive** y **naive estacional** son obligatorias en cada comparación. | Must | C1 |
| FR-51 | El banco de pruebas reporta métricas puntuales (MAE, MASE) y probabilísticas (pinball loss, CRPS) y guarda un **informe** por experimento. | Must | C1 |
| FR-52 | **Previsión probabilística del saldo y el flujo de caja** a 1–3 meses, con percentiles 10, 50 y 90. | Must | A3 |
| FR-53 | **Detección de anomalías** en movimientos, con explicación del motivo (p. ej. "importe 4σ por encima de lo habitual en esta categoría" o "nuevo cargo recurrente"). El usuario la marca como correcta o falsa. | Should | A4 |
| FR-54 | **Previsión de volatilidad:** GARCH frente a al menos un modelo de deep learning, evaluados en el banco de pruebas. | Should | B3 |
| FR-55 | **Regímenes de mercado** con Hidden Markov Models, visualizados sobre la serie de precios. | Should | B4 |
| FR-56 | **Clasificador de categorías** entrenado con las correcciones del usuario (FR-10). Solo se activa si supera a las reglas en un conjunto de validación. | Should | A2 |
| FR-57 | Integración de al menos un **modelo foundation** preentrenado de series temporales (p. ej. Chronos o TimesFM) en el banco de pruebas. | Could | C1 |

### Asistente de compras (repartido entre R2 y R5)

| ID | Requisito | Entrega | Prioridad | Brief |
|---|---|---|---|---|
| FR-60 | El usuario da de alta un **producto deseado**: nombre, una o varias URLs de tienda, categoría de presupuesto, fecha límite opcional y una marca de "es una necesidad". | R2 | Must | D |
| FR-61 | El usuario **registra precios a mano** (fecha, tienda, precio). | R2 | Must | D2 |
| FR-62 | **Obtención automática de precios:** como máximo una vez al día por producto y tienda, la app lee el precio actual de las tiendas soportadas: inicialmente **Amazon.es y PcComponentes**; se añadirán otras bajo demanda. Si falla o la tienda bloquea el acceso, lo registra, avisa y el producto sigue con registro manual. | R2 | Should | D2 |
| FR-63 | **Puntuación de preparación financiera (0–100)** con desglose: colchón de emergencia tras la compra, porcentaje del ahorro mensual libre, consumo del presupuesto de la categoría y meses necesarios para recuperar el importe. | R2 | Must | D1 |
| FR-64 | **Regla dura:** si tras la compra el colchón queda por debajo de su objetivo y el producto no está marcado como necesidad, la recomendación nunca es "comprar ya". | R2 | Must | D1 |
| FR-65 | **Coste de oportunidad:** valor del importe si se invirtiera, a 1, 5 y 10 años (percentiles 5, 50 y 95), calculado con el simulador de FR-23. | R2 | Should | D1 |
| FR-66 | **Estadística de precio:** percentil del precio actual en su historial, mínimo y máximo históricos, e indicador de **confianza** según la cantidad de historial disponible. | R2 | Must | D2 |
| FR-67 | **Puntuación global (0–100) y recomendación** ("comprar ya", "esperar hasta una fecha" o "no es buen momento para tus finanzas"), con una fórmula documentada que combina D1, D2 y D3. El desglose se muestra siempre. | R2 | Must | D |
| FR-68 | **Previsión probabilística del precio** hasta la fecha límite y probabilidad de una bajada ≥ X %. Se evalúa en el banco de pruebas (FR-50). | R5 | Should | D2 |
| FR-69 | **Calendario de eventos de descuento** configurable (Black Friday, Prime Day, rebajas, lanzamientos de modelos), usable como variable por los modelos. | R5 | Should | D2 |
| FR-70 | La recomendación de FR-67 pasa a calcularse por **parada óptima** con fecha límite, usando FR-68. Solo sustituye a la fórmula de R2 si la supera en un backtest sobre el historial de precios acumulado. | R5 | Could | D |

### Herramientas cuantitativas personales y fiscalidad

| ID | Requisito | Entrega | Prioridad | Brief |
|---|---|---|---|---|
| FR-80 | **Colchón por riesgo:** objetivo de colchón calculado para cubrir, con un nivel de confianza configurable (por defecto 95 %), los déficits mensuales simulados a partir de la distribución histórica de tus ingresos y gastos. Se muestra junto a la regla de N meses de FR-20 y el usuario elige cuál usar. | R2 | Must | E1 |
| FR-81 | **Inflación personal:** variación interanual del coste de tu cesta de gasto (ponderada por tus categorías) frente al IPC oficial, mes a mes. | R2 | Should | E2 |
| FR-82 | **Aportación necesaria:** dado un objetivo (X € en N años) y una probabilidad deseada, la app calcula la aportación mensual mínima resolviendo el problema inverso con el simulador (FR-23). Muestra si cabe en tu capacidad de inversión (FR-22). | R2 | Must | E3 |
| FR-83 | **Dónde aparcar el colchón:** comparativa de rentabilidad neta de impuestos y real (descontando tu inflación personal) entre opciones que el usuario registra (cuenta remunerada con su TAE, Letras del Tesoro a 3/6/12 meses con su tipo, cuenta corriente). | R2 | Should | E4 |
| FR-84 | **Intereses y retenciones:** resumen anual de intereses cobrados y retenciones practicadas, por cuenta, listo para revisar la declaración. | R2 | Should | E7 |
| FR-85 | **Coste de comisiones:** comparación del valor final esperado (y su abanico) de una misma estrategia con distintas comisiones anuales (TER, custodia, por operación), mostrando la diferencia acumulada en €. | R4 | Must | E5 |
| FR-86 | **Rebalanceo con aportaciones:** dado el reparto objetivo y la aportación del mes, la app calcula cuánto comprar de cada activo para acercarse al objetivo sin vender. Indica cuándo una desviación supera una banda configurable (por defecto ±5 pp). | R4 | Must | E6 |
| FR-87 | **Plusvalías latentes:** por posición y en total, la ganancia o pérdida no realizada y el impuesto estimado si vendieras hoy, con criterio FIFO. | R4 | Must | E7 |
| FR-88 | **Simular una venta:** antes de vender, la app calcula qué lotes saldrían (FIFO), la ganancia, el impuesto estimado por tramos y el neto. | R4 | Must | E7 |
| FR-89 | **Compensación de pérdidas:** registro de minusvalías y su compensación con ganancias del mismo ejercicio y de los cuatro siguientes, según las reglas configuradas. | R4 | Should | E7 |
| FR-90 | **Fondos frente a ETFs:** simulación a N años del efecto del diferimiento fiscal de los traspasos entre fondos frente a vender y comprar ETFs. | R4 | Should | E7 |
| FR-91 | **Resumen fiscal del ejercicio:** ganancias y pérdidas realizadas, dividendos, intereses y retenciones del año, en un único informe exportable. | R4 | Should | E7 |
| FR-92 | **Estimación de la renta anual:** estimación simplificada de la cuota del IRPF (base general por nómina y base del ahorro) y de si saldrá a pagar o a devolver, con los mínimos y tramos configurados. | R4 | Could | E7 |
| FR-93 | Toda pantalla fiscal muestra el ejercicio y la versión de las tablas usadas, y el aviso «Cálculo orientativo; no sustituye a un asesor fiscal». | R2/R4 | Must | E7 |

## 6. Requisitos no funcionales

| ID | Requisito | Cómo se comprueba |
|---|---|---|
| NFR-01 | **Localidad de datos:** movimientos, saldos, cartera y credenciales se guardan solo en el ordenador del usuario. | Revisión de arquitectura y test de que no hay escrituras fuera del directorio de datos local. |
| NFR-02 | **Comunicaciones externas limitadas:** la app solo contacta con el agregador bancario, las fuentes de datos de mercado, las fuentes de tipos de cambio y las tiendas declaradas en la arquitectura. | Lista blanca de dominios en la configuración y test sobre ella. |
| NFR-03 | **Secretos fuera del código:** claves y credenciales nunca se guardan en el repositorio git. | Test o comprobación automática previa al commit que busca secretos. |
| NFR-04 | **Coste 0 €** al mes en servicios externos. | Revisión de cada dependencia externa en arquitectura. |
| NFR-05 | **Exactitud monetaria:** los importes se representan sin errores de coma flotante (p. ej. céntimos enteros o decimales exactos). | Tests unitarios de sumas y conversiones. |
| NFR-06 | **Corrección de los cálculos financieros:** cada métrica (VaR, drawdown, Sharpe…) tiene tests contra valores calculados a mano o de referencia. | Tests de pytest. |
| NFR-07 | **Rigor de evaluación:** ningún modelo usa información posterior al instante que predice (sin *look-ahead bias*). | Tests del particionado walk-forward. |
| NFR-08 | **Reproducibilidad:** simulaciones y entrenamientos aceptan una semilla y son deterministas con ella. | Test: dos ejecuciones con la misma semilla dan el mismo resultado. |
| NFR-09 | **Rendimiento:** los dashboards cargan en menos de 2 s con 5 años de movimientos. Una simulación Monte Carlo de 10 000 trayectorias a 30 años tarda menos de 5 s. | Tests de rendimiento. |
| NFR-10 | **Resiliencia:** un fallo del agregador o de un banco no rompe la app. Se muestra el último dato disponible y su fecha. | Tests con el agregador simulado devolviendo errores. |
| NFR-11 | **Calidad del código:** cada historia se cierra con sus tests en verde. La cobertura de tests del núcleo de cálculo financiero es ≥ 80 %. | Informe de cobertura en cada PR. |
| NFR-12 | **Idioma y formato:** interfaz en español, importes en formato español (1.234,56 €) y fechas DD/MM/AAAA. | Tests de formateo. |
| NFR-13 | **Copias de seguridad:** el usuario puede exportar y restaurar todos sus datos locales. | Test de ida y vuelta: exportar → restaurar → datos idénticos. |
| NFR-14 | **Obtención de precios prudente y aislada:** máximo una petición diaria por producto y tienda. No se esquivan CAPTCHAs ni medidas anti-bot. Cada tienda está en un módulo independiente, y el fallo de una no afecta al resto de la app. | Tests del limitador de frecuencia y de aislamiento de fallos. |
| NFR-15 | **Tablas fiscales versionadas:** tramos, mínimos y reglas se guardan por ejercicio en un fichero de configuración, nunca en el código. Cada ejercicio tiene tests con ejemplos de la documentación oficial de la AEAT. | Tests de cálculo por ejercicio. |

## 7. Fuera de alcance

Se hereda del brief:

- La app no ejecuta operaciones ni mueve dinero.
- La app no da asesoramiento financiero.
- No hay trading automático.
- No es multiusuario.

Se añade:

- **Won't:** notificaciones push al móvil (los avisos de R1 y R2 se muestran solo
  dentro de la app).
- **Won't:** conexión directa con brokers. La cartera se registra a mano o por
  importación de extractos.
- **Won't:** declaración de impuestos. Los impuestos solo se usan como parámetro
  del backtesting.

## 8. Supuestos

| # | Supuesto |
|---|---|
| S1 | El usuario aceptó todo el planteamiento ("de acuerdo en todo"). Por eso se asume que quiere **presupuestos por categoría con avisos** y **categorías estándar editables**. |
| S2 | El objetivo de fondo de emergencia por defecto es de 6 meses de gasto esencial. Es una convención habitual, no una recomendación personalizada. El usuario puede cambiarlo. |
| S3 | Al no haber objetivos de inversión definidos, el simulador funciona **sin objetivo** por defecto (FR-26 es opcional). |
| S4 | Primero se desarrolla la versión de ordenador y después la de móvil (brief, sección 10). |

## 9. Dependencias y riesgos

Se heredan del brief (riesgos R1–R8). Los requisitos que dependen de ellos son:

| Riesgo del brief | Requisitos afectados |
|---|---|
| R1–R2: agregador y estabilidad de las APIs bancarias | FR-01 a FR-06 (el plan B es FR-04) |
| R3: inversiones de Revolut fuera de PSD2 | FR-40 |
| R4: fuentes gratuitas de datos de mercado | FR-41, FR-23 a FR-25 (datos históricos para el bootstrap) |
| R5: alcance frente a 5 h por semana | Plan de entregas (sección 4) |
| R8: acceso móvil depende del ordenador | FR-30 a FR-32 |
| R9: scraping de tiendas | FR-62 (el plan B es FR-61) |

## 10. Preguntas abiertas

1. ~~Sistema operativo~~ — **Resuelta (2026-12-05): Windows.** La app debe
   instalarse y ejecutarse en Windows.
2. **Plataforma de inversión prevista** — **Sin decidir** (2026-12-05). FR-40 se
   diseñará con entrada manual y un formato CSV propio y genérico. El importador
   específico del broker se añadirá cuando el usuario lo elija. Se revisará al
   empezar R4.

## 11. Glosario (adiciones al brief)

| Término | Definición |
|---|---|
| **Idempotente** | Una operación es idempotente si ejecutarla varias veces produce el mismo resultado que ejecutarla una sola vez. |
| **Responsive** | Diseño de interfaz que reorganiza su contenido según el tamaño de la pantalla. |
| **Movimiento browniano geométrico (GBM)** | Modelo de precios con rentabilidades logarítmicas gaussianas e independientes: dS = μS dt + σS dW. |
| **Bootstrap histórico** | Simulación que remuestrea, con reemplazo, rentabilidades históricas reales en lugar de suponer una distribución. Conserva las colas gruesas observadas. |
| **Look-ahead bias** | Error de evaluación en el que el modelo usa, sin querer, información del futuro respecto al instante que predice. |
| **MASE** | Error absoluto medio escalado por el error de la referencia naive. Un valor menor que 1 indica que el modelo gana a la referencia naive. |
| **CRPS / pinball loss** | Métricas que evalúan predicciones probabilísticas (distribuciones o cuantiles), no solo un valor puntual. |
| **Parada óptima** | Problema de decidir en qué momento actuar (aquí, comprar) para optimizar un resultado esperado, cuando cada día se observa nueva información y hay una fecha límite. |
| **Scraping** | Extraer datos leyendo automáticamente el HTML de una página web pensada para personas, en lugar de usar una API. |
| **HRP** | Hierarchical Risk Parity (López de Prado, 2016). Asigna pesos usando clustering jerárquico de la matriz de correlaciones. Es más estable que Markowitz. |
