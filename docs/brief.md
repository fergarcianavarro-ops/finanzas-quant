# Brief — App personal de finanzas cuantitativas

| Campo | Valor |
|---|---|
| Documento | Brief (fase Shaping, rol Analyst) |
| Versión | 1.3 |
| Estado | **Aprobado** por el propietario (1.0–1.3 el 2026-12-05) |

### Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2026-12-05 | Versión inicial aprobada. |
| 1.3 | 2026-12-05 | Línea **E. Herramientas cuantitativas personales y fiscalidad**. |
| 1.2 | 2026-12-05 | Nombre **Kairós** y sección 4 bis, Esencia. |
| 1.1 | 2026-12-05 | Se añade la línea **D. Asistente de compras** (sección 6), el riesgo R9 y el fuera de alcance correspondiente. Lo pide el propietario durante la fase de arquitectura. |
| Fecha | 2026-12-05 |
| Siguiente documento | PRD (`docs/prd.md`), redactado a partir de este brief |

---

## 1. Contexto

El propietario del proyecto es físico, programa en Python y empieza a formarse en
finanzas cuantitativas. Todavía no invierte y quiere empezar a hacerlo. También es
nuevo en desarrollo de software: backend, frontend, APIs, git, etc.

El proyecto tiene un **doble propósito**:

1. **Aprender construyendo**: finanzas cuantitativas, series temporales con deep
   learning e ingeniería de software con una metodología profesional
   (Spec-Driven Development).
2. **Uso real**: controlar sus finanzas personales y apoyar sus primeras
   decisiones de inversión.

## 2. Problema

- Sus finanzas están repartidas en dos entidades, **Banco Sabadell** y **Revolut**.
  No tiene una vista unificada ni análisis automático de gastos, ingresos y
  capacidad de ahorro.
- Quiere empezar a invertir, pero no tiene herramientas para **cuantificar** lo
  que implica: riesgo, probabilidad de alcanzar sus objetivos, efecto de la
  diversificación.
- Las herramientas comerciales de finanzas personales son cajas negras. No le
  permiten experimentar con sus propios modelos ni entender cómo funcionan.

## 3. Usuario

Un único usuario: el propio propietario. No hay otros usuarios, roles ni cuentas
de terceros.

## 4. Visión

> Una app personal que reúne automáticamente todos mis movimientos bancarios, los
> muestra en dashboards ricos y aplica sobre ellos y sobre mis inversiones modelos
> cuantitativos y de deep learning evaluados con rigor. Así entiendo mi dinero,
> tomo mejores decisiones y aprendo finanzas cuantitativas con mis propios datos.

## 4 bis. Esencia: Kairós

Los griegos distinguían *chronos*, el tiempo que pasa, de **kairós**, el momento
oportuno para actuar. Su dios llevaba un mechón en la frente y la nuca calva («la
ocasión la pintan calva») y una balanza sobre el filo de una navaja.

**Kairós convierte tu chronos en kairós.** Toma tus movimientos, saldos y precios
y hace cuatro cosas: te prepara (colchón), te deja ver venir la ocasión
(previsiones y avisos), te ayuda a decidir con precisión (puntuaciones con
desglose) y te dice cuándo esperar. En inversión, el kairós no es adivinar el
mercado, sino empezar a tiempo y no parar.

## 5. Objetivos

| # | Objetivo | Tipo |
|---|---|---|
| O1 | Ver en un solo sitio saldos y movimientos de Sabadell y Revolut, actualizados automáticamente | Uso real |
| O2 | Saber cuánto puede invertir cada mes sin poner en riesgo su colchón de emergencia | Uso real |
| O3 | Cuantificar riesgo y probabilidad de éxito de cualquier plan de inversión antes de ejecutarlo | Uso real |
| O4 | Aprender finanzas cuantitativas y series temporales implementando cada técnica | Aprendizaje |
| O5 | Aprender a construir software como en un equipo profesional: specs, tests, git, PRs y retrospectivas | Aprendizaje |

## 6. Alcance funcional (visión completa)

Todas las líneas siguientes forman parte de la visión. **El orden y qué entra en
cada entrega se decidirán en el PRD.**

### A. Finanzas personales (datos del banco)

- **A1. Agregación automática** de cuentas de Sabadell y Revolut. Importación
  de CSV como plan B.
- **A2. Categorización automática** de movimientos. Empieza con reglas y
  evoluciona a un clasificador que aprende de las correcciones del usuario.
- **A3. Previsión probabilística del saldo y del flujo de caja**, con intervalos
  de confianza, no solo un valor puntual.
- **A4. Detección de anomalías**: cargos inusuales, suscripciones olvidadas,
  gastos fuera de patrón.
- **A5. Capacidad real de inversión mensual**: lo que se puede invertir respetando
  un colchón de emergencia definido por el usuario.

### B. Inversión (finanzas cuantitativas)

- **B1. Simulador Monte Carlo de objetivos**: probabilidad de alcanzar X € en
  N años con aportaciones periódicas, con modelos de colas gruesas.
- **B2. Panel de riesgo de cartera**: volatilidad, drawdown máximo, VaR/CVaR y
  correlaciones.
- **B3. Previsión de volatilidad**: modelos clásicos (GARCH) frente a deep
  learning (LSTM, Transformer).
- **B4. Detección de regímenes de mercado** con Hidden Markov Models.
- **B5. Construcción de cartera robusta**: Markowitz, risk parity, HRP.
- **B6. Cartera simulada (paper trading) y backtesting honesto**: validación
  walk-forward, con costes e impuestos incluidos.

### C. Laboratorio de modelos

- **C1. Banco de pruebas de modelos de series temporales**: los mismos datos y
  métricas para todos los modelos, comparados siempre con una referencia ingenua
  (naive). Incluye modelos foundation preentrenados (p. ej. Chronos, TimesFM).

### D. Asistente de compras

El usuario da de alta productos que quiere comprar (p. ej. unos auriculares o un
portátil). Para cada uno, la app le dice **cuándo es buen momento para comprarlo**,
combinando tres componentes visibles:

- **D1. Preparación financiera:** impacto de la compra en el colchón de emergencia,
  en el ahorro mensual libre y en el presupuesto de la categoría, más el **coste
  de oportunidad** (valor de ese dinero si se invirtiera, calculado con B1).
- **D2. Momento del precio:** precio actual frente a su historial, probabilidad de
  bajada antes de la fecha límite y calendario de eventos de descuento.
- **D3. Urgencia:** fecha límite y marca de necesidad indicadas por el usuario.

El resultado es una **puntuación de 0 a 100 con su desglose** y una
**recomendación**: "comprar ya", "esperar hasta una fecha" o "no es buen momento
para tus finanzas". La recomendación se formula como un problema de **parada
óptima** con fecha límite. Los precios se registran a mano y, además, se obtienen
automáticamente de las páginas de las tiendas.

### E. Herramientas cuantitativas personales y fiscalidad

- **E1. Colchón según tu riesgo:** tamaño del colchón calculado a partir de la
  volatilidad real de tus ingresos y gastos, con un nivel de seguridad elegido
  (p. ej. 95 %).
- **E2. Inflación personal:** tu IPC propio, calculado con tu cesta de gasto,
  comparado con el IPC oficial.
- **E3. Aportación necesaria:** cuánto aportar al mes para alcanzar un objetivo
  con una probabilidad dada (el problema inverso del simulador B1).
- **E4. Dónde aparcar el colchón:** rentabilidad real de cuentas remuneradas y
  Letras del Tesoro frente a tu inflación personal.
- **E5. Coste de las comisiones:** impacto acumulado de las comisiones a largo
  plazo.
- **E6. Rebalanceo con aportaciones:** qué comprar este mes para volver al reparto
  objetivo sin vender.
- **E7. Fiscalidad:** cálculos de impuestos españoles sobre ahorro e inversión
  (detalle en el PRD). La app **calcula, no asesora**: las reglas y tramos son
  configurables por ejercicio.

### Transversal

- **T1. Dashboards de visualización** ricos e interactivos para todas las líneas.
- **T2. Acceso desde ordenador y móvil**, en ese orden: primero uno y después
  el otro.

## 7. Fuera de alcance

- **Ejecutar operaciones**: la app no compra, no vende y no mueve dinero. Solo
  lee datos.
- **Asesoramiento financiero**: la app cuantifica y explica. Las decisiones son
  siempre del usuario.
- **Trading automático** o estrategias basadas en predecir el precio a corto plazo.
- **Multiusuario**, registro de terceros o comercialización. La app es de **uso
  estrictamente personal**.
- **Comprar automáticamente:** el asistente de compras recomienda, pero nunca compra.
- **Esquivar medidas anti-bot** de las tiendas (CAPTCHAs, bloqueos). Si una tienda
  bloquea la obtención automática, ese producto pasa a registro manual.

## 8. Restricciones

| Restricción | Detalle |
|---|---|
| Coste | **0 € al mes.** Solo servicios gratuitos o planes gratuitos. |
| Tiempo | **~5 h por semana.** |
| Lenguaje | Python como lenguaje principal (es el que domina el usuario). |
| Entidades | Banco Sabadell y Revolut. |
| Datos sensibles | Los datos bancarios son personales y sensibles. Su almacenamiento y protección son requisitos de primer nivel. |
| **Localidad de los datos** | **Los datos (movimientos, saldos, cartera, credenciales del agregador) se guardan solo en el ordenador del usuario.** No se almacenan en servidores en la nube. Las únicas comunicaciones externas permitidas son las peticiones al agregador bancario y a las fuentes de datos de mercado. |
| Metodología | Spec-Driven Development: brief → PRD → arquitectura → épicas e historias → implementación. TDD con pytest, git con flujo de equipo y retrospectiva por épica. |

## 9. Supuestos y riesgos

| # | Supuesto o riesgo | Impacto | Mitigación prevista |
|---|---|---|---|
| R1 | La conexión automática depende de un **agregador PSD2** gratuito. Enable Banking ofrece un modo gratuito para cuentas propias. GoCardless (Nordigen) ya no admite registros nuevos. | Alto | Validar el agregador en arquitectura. Tener importación CSV como plan B desde el principio. |
| R2 | Las APIs de los bancos españoles **varían en estabilidad**. Además, el permiso de acceso caduca y hay que renovarlo periódicamente (unos 90 días). | Medio | Avisos de renovación y tolerancia a fallos de sincronización. |
| R3 | PSD2 cubre **cuentas de pago**. Las inversiones que se hagan dentro de Revolut (acciones, ETF, cripto) probablemente **no** llegan por esta vía. | Medio | Entrada manual o importación de extractos para la cartera de inversión. Confirmar en arquitectura. |
| R4 | Los datos de mercado (precios de ETFs, índices) deben salir de **fuentes gratuitas**, que pueden ser no oficiales o inestables. | Medio | Decidir la fuente en arquitectura y aislarla para poder sustituirla. |
| R5 | **Alcance grande frente a 5 h por semana.** La visión completa son muchos meses de trabajo. | Alto | Entregas incrementales priorizadas en el PRD. Cada épica deja algo usable. |
| R6 | **Sobreajuste** de los modelos de deep learning sobre series financieras con poca señal. | Medio | Evaluación walk-forward y comparación obligatoria con referencias naive (C1). |
| R7 | Si se usa la app para decidir inversiones reales, un error de cálculo puede costar dinero. | Medio | Tests en cada cálculo financiero y cartera simulada antes de invertir dinero real. |
| R8 | Como los datos solo están en el ordenador, **el acceso desde el móvil depende de que el ordenador esté encendido y accesible**. | Medio | Decidir en arquitectura cómo conecta el móvil con el ordenador de forma privada y gratuita. Aceptar que, con el ordenador apagado, el móvil no tiene datos. |
| R9 | La obtención automática de precios lee las páginas de las tiendas (*scraping*). Esto suele ir **contra sus condiciones de uso**, puede provocar bloqueos y se rompe cuando la tienda cambia su web. No existe una API gratuita de historial de precios: Keepa cuesta desde 49 € al mes. **El propietario acepta este riesgo para un uso estrictamente personal.** | Medio | Frecuencia baja (máximo una consulta diaria por producto). Cada tienda va en un módulo aislado. Si falla, se pasa a registro manual. |
| R10 | **Cálculos fiscales erróneos o desactualizados** (cambios de tramos o normas). | Medio | Tablas fiscales versionadas por ejercicio y configurables, tests con ejemplos oficiales de la AEAT, aviso permanente de que no sustituye a un asesor. |

## 10. Preguntas abiertas

1. ~~**Privacidad y alojamiento**~~ — **Resuelta (2026-12-05):** los datos se
   guardan solo en el ordenador del usuario. Ver sección 8 y el riesgo R8.
2. **Orden de plataformas:** se asume que primero va el ordenador y después el
   móvil. El usuario no lo ha corregido.

## 11. Criterios de éxito

- El usuario consulta la app de forma habitual en lugar de las apps de sus bancos
  para ver su situación global.
- Antes de su primera inversión real, ha usado el simulador (B1) y el panel de
  riesgo (B2) para decidir.
- Cada modelo del laboratorio tiene una evaluación documentada frente a su
  referencia naive.
- Cada épica cerrada tiene tests en verde, PRs revisados y una retrospectiva
  escrita.

## 12. Glosario

| Término | Definición |
|---|---|
| **API** | Conjunto de operaciones que un programa expone para que otro lo use, con entradas y salidas definidas. Una API remota se llama por HTTP, p. ej. `requests.get(url).json()`. |
| **PSD2** | Directiva europea que obliga a los bancos a dar acceso a los datos de las cuentas de pago, mediante API, a terceros autorizados por el titular. |
| **Agregador** | Empresa autorizada que unifica las APIs PSD2 de muchos bancos en una sola API (p. ej. Enable Banking). |
| **Drawdown máximo** | Mayor caída porcentual del valor de una cartera desde un máximo previo hasta un mínimo posterior. |
| **VaR / CVaR** | Pérdida que solo se supera con una probabilidad α (VaR) y pérdida media en esos casos extremos (CVaR). |
| **Walk-forward** | Evaluación en la que el modelo se entrena solo con datos anteriores al periodo que predice, avanzando en el tiempo. Evita usar información del futuro. |
| **Naive** | Modelo de referencia trivial, p. ej. "el valor de mañana será el de hoy". Un modelo útil debe superarlo. |
