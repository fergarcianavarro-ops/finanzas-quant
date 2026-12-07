# Especificación de UX e interfaz

| Campo | Valor |
|---|---|
| Documento | UX brief + especificación de interfaz (fase Diseño, rol UX Designer) |
| Versión | 1.1 |
| Estado | **Aprobado** por el propietario (1.0 y 1.1 el 2026-12-05) |

### Historial de cambios

| Versión | Cambio |
|---|---|
| 1.0 | Versión inicial: solo modo oscuro, color 2728 C, nombre Kairós. |
| 1.1 | Dos temas: **Egeo** (oscuro, predeterminado) y **Santorini** (claro, alternativa en Ajustes). Blanco secundario **PANTONE 11-4201 Cloud Dancer**. Lo decide el propietario. |
| Fecha | 2026-12-05 |
| Entrada | `docs/prd.md` v1.1, `docs/architecture.md` v1.0 |
| Siguientes entregables | Sistema de diseño (artefacto + `docs/design-tokens.md`) → mockups → ajuste de historias |

---

## 1. Fase de diseño dentro del proceso

El proceso de construcción pasa a ser:

```
brief → PRD → arquitectura → DISEÑO (UX spec → sistema de diseño → mockups) → épicas e historias → implementación
```

Cada entregable de esta fase necesita la aprobación del propietario. Una vez
aprobados, los diseños son **vinculantes**, igual que los ADR. Si una historia no
puede reproducir un diseño, el desarrollo se detiene y se propone un cambio al
diseño. Nunca se diseña en silencio durante la implementación.

**Restricción técnica (ADR-001):** todo diseño tiene que poder construirse con
Dash, dash-bootstrap-components, CSS propio y Plotly. Lo que no sea viable se
marca antes de aprobarlo.

## 2. UX brief

| Decisión | Valor | Origen |
|---|---|---|
| Estética | **Fintech moderna y vanguardista** | Propietario |
| Temas | **Egeo** (oscuro, predeterminado) + **Santorini** (claro, alternativa en Ajustes) | Propietario (v1.1) |
| Color secundario | **PANTONE 11-4201 Cloud Dancer · `#F0EEE9`**: blanco de cal, Color del Año 2026 | Propietario (v1.1) |
| Densidad | **Alta**: muchas cifras y gráficos por pantalla, ordenados por jerarquía | Propietario |
| Color principal | **PANTONE 2728 C · `#0047BB`** (candidato B, §8) | Propietario |
| Nombre | **Kairós** (gr. καιρός, "el momento oportuno") | Propietario, tras brainstorming |
| Pantalla de inicio | Decidida por el diseñador (§5.1) | Delegada |
| Usuario | Una persona, físico, cómoda con números y gráficos técnicos | Brief |
| Dispositivos | Ordenador primero (R1–R2), móvil en R3 | PRD |

## 3. Principios de diseño

1. **La cifra primero, después el gráfico y el detalle al pulsar.** Cada sección
   abre con el número que responde a su pregunta principal.
2. **Todo dato dice de dónde viene y de cuándo es.** Fuente y antigüedad visibles,
   p. ej. "Sabadell · hace 2 h". Si un dato está desactualizado, se marca.
3. **La incertidumbre se ve.** Las previsiones y simulaciones se muestran como
   abanicos o intervalos, nunca como una única línea. Cada puntuación indica su
   nivel de confianza.
4. **Sin cajas negras.** Toda puntuación (compras, capacidad de inversión) se puede
   desplegar en sus componentes y su fórmula.
5. **El color tiene significado.** El azul de marca indica identidad e
   interacción. Verde y rojo indican signo (+/−) y siempre van acompañados de un
   signo o un icono, nunca solos. El ámbar indica aviso. Ningún color es decorativo.
6. **Densidad con jerarquía.** Mucha información, pero con tres niveles de lectura
   claros: cifra principal, apoyo y detalle.
7. **Cifras tabulares.** Todos los números usan dígitos de ancho fijo, para que las
   columnas se alineen y los valores no "bailen" al actualizarse.

## 4. Arquitectura de información

Las secciones que aún no existen **no se muestran**. Aparecen cuando se publica su
entrega.

| # | Sección | Contenido | Entrega |
|---|---|---|---|
| 1 | **Panorama** | Inicio: situación global | R1 |
| 2 | **Movimientos** | Explorador, importación, categorías y reglas | R1 |
| 3 | **Presupuestos** | Presupuesto por categoría y avisos | R1 |
| 4 | **Planificar** | Colchón, capacidad de inversión y simulador Monte Carlo | R2 |
| 5 | **Compras** | Asistente de compras | R2 |
| 6 | **Cartera** | Posiciones, riesgo, cartera simulada, backtesting, construcción | R4 |
| 7 | **Laboratorio** | Experimentos y modelos | R5 |
| — | **Ajustes** | Conexiones bancarias, sincronización, datos y copias, preferencias | R1 |

**Navegación:**

- **Ordenador:** barra lateral izquierda, plegable, con iconos y nombres. Una
  cabecera superior con el estado de sincronización, los avisos y la búsqueda
  global de movimientos.
- **Móvil (R3):** barra inferior con 4 accesos (Panorama, Movimientos, Planificar
  y Compras) y un menú "Más" para el resto.

## 5. Inventario de pantallas

Los identificadores P-xx se usarán en las historias y en los mockups.

### 5.1 R1

**P-01 Panorama (inicio).** Responde a la pregunta "¿cómo estoy hoy?". De arriba
abajo:

1. **Franja principal:** patrimonio total (cifra grande), variación en el mes
   (en € y %), minigráfico de 12 meses y antigüedad de los datos.
2. **Cuatro KPIs:** ingresos del mes, gastos del mes, tasa de ahorro del mes y
   progreso del colchón (este último aparece en R2; en R1 se ve el saldo por cuenta).
3. **Gráfico principal:** evolución del patrimonio con selector de rango (3M, 6M,
   1A, Todo) y una línea por cuenta.
4. **Columna derecha:** avisos activos (presupuestos, consentimientos, errores de
   sincronización) y los 5 últimos movimientos.
5. **Fila inferior:**
   - gasto del mes por categoría, en barras horizontales con la marca del
     presupuesto;
   - ingresos frente a gastos de los últimos 12 meses.

**P-02 Movimientos.**

- Tabla densa y virtualizada, con estas columnas: fecha, concepto, categoría
  (editable en la misma fila), cuenta e importe con signo.
- Filtros: rango de fechas, cuentas, categorías, importe y texto.
- Totales del filtro: ingresos, gastos y neto.

**P-03 Detalle de movimiento.** Panel lateral sobre P-02 con:

- los datos originales del banco;
- la categoría y la regla que la asignó;
- el botón "crear regla a partir de este movimiento";
- la transferencia enlazada, si existe.

**P-04 Importar.** Zona para arrastrar el fichero, detección automática del banco,
vista previa de las filas y resumen del resultado: nuevos, duplicados ignorados y
errores.

**P-05 Categorías y reglas.** Lista de categorías, con su color e icono, y lista de
reglas ordenadas por prioridad con su vista previa ("afectaría a 37 movimientos").

**P-06 Presupuestos.**

- Una tarjeta por categoría con barra de consumo, importe gastado y presupuestado,
  y una proyección a fin de mes.
- Estados visuales: < 80 % normal, 80–100 % aviso, > 100 % excedido.
- Histórico de los últimos 6 meses.

**P-07 Conexiones bancarias.** Una tarjeta por banco con el estado del
consentimiento, los días que faltan para que caduque, la última sincronización y
los botones "sincronizar" y "renovar".

**P-08 Ajustes y datos.** Carpeta de datos, exportar y restaurar, tareas
programadas y preferencias de formato.

### 5.2 R2

**P-09 Planificar · resumen.** Tres bloques:

- colchón: objetivo, progreso y fecha estimada;
- capacidad de inversión mensual, con su método desplegable;
- acceso al simulador.

**P-10 Colchón.** Detalle del objetivo (N meses de gasto esencial, configurable),
categorías esenciales, evolución del colchón y ritmo de llenado.

**P-11 Simulador Monte Carlo.**

- Panel de parámetros: capital, aportación, horizonte, cartera de ejemplo, modelo,
  inflación y semilla.
- Gráfico de **abanico** con percentiles 5–95.
- Distribución del valor final (histograma).
- Probabilidad de pérdida y distribución del drawdown máximo.
- Comparación entre los tres horizontes.
- Comparación entre los modelos GBM y bootstrap.

**P-12 Compras · lista.** Una tarjeta por producto con:

- la puntuación global (indicador circular 0–100);
- la recomendación ("comprar ya", "esperar hasta…" o "no es buen momento");
- el precio actual frente al mínimo;
- un minigráfico del precio;
- la fecha límite.

**P-13 Compras · detalle.**

- La puntuación global, desglosada en preparación financiera, momento del precio
  y urgencia, con la fórmula visible.
- El historial de precios por tienda, con el percentil actual marcado.
- El coste de oportunidad, en un abanico a 1, 5 y 10 años.
- El impacto en el colchón y en el presupuesto.
- La confianza de la estimación.

### 5.3 R3 a R5 (solo inventario; se diseñarán justo antes de cada entrega)

- **R3:** P-01, P-02, P-06, P-09 y P-13 adaptadas al móvil.
- **R4:** P-14 Cartera, P-15 Riesgo, P-16 Cartera simulada, P-17 Backtesting,
  P-18 Construcción de cartera.
- **R5:** P-19 Laboratorio (lista de experimentos), P-20 Detalle de experimento.

## 6. Mockups de esta fase

Se diseñan en alta fidelidad y en modo oscuro:

| Mockup | Ordenador (1440 px) | Móvil (390 px) |
|---|---|---|
| P-01 Panorama | ✔ | ✔ (avance de R3, para validar que el diseño se adapta) |
| P-02 + P-03 Movimientos con detalle | ✔ | — |
| P-06 Presupuestos | ✔ | — |
| P-11 Simulador | ✔ | — |
| P-13 Compras · detalle | ✔ | ✔ |

Las pantallas restantes de R1 y R2 (P-04, 05, 07, 08, 09, 10 y 12) reutilizan
los mismos componentes. Se diseñarán cuando se detalle su épica.

## 7. Reglas transversales

### 7.1 Adaptación a la pantalla (puntos de corte de Bootstrap)

| Ancho | Diseño |
|---|---|
| ≥ 1200 px | Barra lateral expandida y rejilla de 12 columnas |
| 768–1199 px | Barra lateral solo con iconos; los KPIs pasan a 2×2 |
| < 768 px | Barra inferior; todo en una columna; los gráficos se simplifican (menos marcas y leyendas debajo) |

### 7.2 Estados de cada pantalla

- **Cargando:** esqueletos con la forma del contenido, no indicadores giratorios.
- **Vacío:** invitación a actuar, p. ej. "Importa tu primer extracto", con el
  botón correspondiente.
- **Error:** se muestra qué ha fallado y se conserva el último dato disponible
  con su fecha (NFR-10).
- **Datos antiguos:** si el último dato tiene más de 48 h, se marca en ámbar.

### 7.3 Gráficos (plantilla Plotly única)

- Fondo transparente, rejilla mínima y sin bordes.
- Ejes en formato español: miles con punto, decimales con coma, fechas DD/MM.
- Tooltip unificado con todas las series del punto.
- **Incertidumbre:** bandas del color de la serie con opacidad decreciente
  (p. ej. 50 %, 80 % y 90 %).
- Paleta de categorías de 8 colores, distinguibles entre sí y comprobada para
  daltonismo.
- No se usan gráficos 3D. Los gráficos de tarta solo se usan con 5 porciones o
  menos; en los demás casos se usan barras.
- Las series positivas y negativas se distinguen por color **y** por signo o
  posición respecto al cero.

### 7.4 Accesibilidad

- Contraste WCAG AA: 4,5:1 para el texto y 3:1 para los elementos gráficos y
  los bordes de los controles.
- Foco visible al navegar con teclado.
- Zonas táctiles de al menos 44 px en el móvil.
- La información nunca depende solo del color.

### 7.5 Textos de la interfaz

- Español, tuteo y mayúscula solo al inicio de la frase.
- Los botones empiezan por verbo: "Importar extracto", "Crear regla".
- Los mensajes de error explican qué ha pasado y qué hacer.

## 8. Color principal: candidatos Pantone

Los tres son azules oscuros medios de Pantone. Los equivalentes hex son las
aproximaciones sRGB de pantalla publicadas.

| Candidato | Referencia | Hex | Carácter |
|---|---|---|---|
| A | **PANTONE 19-4052 TCX Classic Blue** (Color del Año 2020) | `#0F4C81` | Índigo marino profundo y sereno. Elegante y con mucha autoridad. |
| B | **PANTONE 2728 C** | `#0047BB` | Azul real intenso y eléctrico, el más vivo de los tres. Muy "fintech". |
| C | **PANTONE 293 C** | `#003DA5` | Azul saturado e institucional. Punto medio entre A y B. |

**Nota técnica:** en modo oscuro, un azul oscuro tiene poco contraste sobre un
fondo casi negro. Por eso el sistema de diseño derivará del color elegido:

- una **escala tonal** de 10 pasos;
- un **tono claro** para texto y líneas sobre el fondo oscuro;
- el **color puro** para superficies, botones y elementos de identidad.

## 9. Decisiones cerradas

1. **Color principal:** B, PANTONE 2728 C (`#0047BB`).
2. **Nombre de la app:** **Kairós**. Encaja con el asistente de compras ("el
   momento perfecto") y con la filosofía de invertir a tiempo.

## 10. Sistema de diseño

Publicado como artefacto **Kairós** (Design System), que es la referencia
navegable. La fuente de verdad de los tokens se versiona en
`docs/diseno/tokens.json` y, durante la implementación, en
`src/finanzas/ui/tema/tokens.json`. Un test comprueba que ambas copias son
idénticas.

## 11. Mockups

Aprobados por el propietario el 2026-12-05 en el lienzo **Kairós · Mockups**
(P-01 escritorio y móvil, P-02 + P-03, P-06, P-11, P-13 escritorio y móvil).
Son vinculantes para las historias de E4, E5, E6 y E7.
