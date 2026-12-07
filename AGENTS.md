# AGENTS.md — Reglas del proyecto Kairós

Este fichero contiene las reglas de trabajo del proyecto, válidas para personas y
para agentes de IA. Si algo de este fichero contradice una petición puntual, gana
este fichero salvo que el propietario cambie la regla de forma explícita.

## Metodología

El proyecto sigue **Spec-Driven Development**: la calidad de lo que se define
determina la calidad de lo que se construye.

1. **Orden de los documentos.** Cada uno es la entrada del siguiente y vive en
   `docs/`:
   1. `brief.md`
   2. `prd.md`
   3. `architecture.md`
   4. Diseño: `ux-spec.md`, el sistema de diseño Kairós y los mockups
   5. `epicas.md` y `historias/`
   6. Implementación
2. **Dos fases.**
   - **Shaping:** se definen el problema, los requisitos, la arquitectura, el
     diseño y las historias.
   - **Building:** se implementa historia a historia.
3. **Nada de código sin historia aprobada.** Una historia está lista para empezar
   cuando tiene sus criterios de aceptación (CA) aprobados y sus requisitos, ADR y
   mockups enlazados.
4. **Aprobación explícita.** No se avanza de fase ni se cierra un documento sin un
   «aprobado» del propietario. Cada cambio en un documento aprobado sube su
   versión y queda en su historial de cambios.
5. **Roles.** Se simulan los de BMAD, y cada mensaje indica en qué rol se está:

   | Rol | Responsable de |
   |---|---|
   | Analyst | brief |
   | PM | PRD y épicas |
   | Architect | arquitectura |
   | UX Designer | diseño |
   | Scrum Master | historias |
   | Developer | implementación |
   | QA | verificación |

6. **Retrospectiva.** Al cerrar cada épica se escribe una retrospectiva corta en
   `docs/retros/E<n>.md`: qué fue bien, qué cambiar y qué lecciones pasan al
   siguiente ciclo.
7. **Explicaciones.** El propietario está aprendiendo desarrollo de software. Cada
   concepto nuevo se explica la primera vez que aparece, con un ejemplo en Python
   y sin analogías.

## Reglas de arquitectura

- **Los ADR de `docs/architecture.md` y los diseños aprobados son vinculantes.**
  Si algo no encaja al implementar, se para y se propone una revisión del ADR o
  del diseño. Nunca se desvía uno en silencio.
- **Hexagonal (ADR-003).** `dominio` no importa ninguna otra capa del proyecto.
  `ui` no importa `dominio`, `aplicacion` ni `adaptadores`. Lo comprueba
  import-linter.
- **Sin lógica en el frontend (ADR-001).** Dash solo llama a la API y pinta lo
  que recibe. Todo cálculo vive en el backend y tiene tests.
- **Dinero exacto (ADR-005).** Los importes contables usan `Dinero` (con
  `Decimal`) y nunca `float`. Los cálculos cuantitativos usan `float64`, y la
  frontera entre ambos es explícita.
- **Red controlada (ADR-010).** Toda petición HTTP sale de
  `crear_cliente_http()`, que aplica una lista blanca de dominios.
- **Diseño.** Los colores, tipos y espacios salen de los tokens del sistema de
  diseño Kairós (`docs/diseno/tokens.json`). No se escriben valores a mano.

## Git y PR

- `main` está protegida: no admite push directo ni force push, y solo se cambia
  mediante PR con squash merge.
- **Una rama por historia:** `historia/<épica>.<historia>-<descripcion>`, por
  ejemplo `historia/1.3-importacion-csv`.
- **Commits pequeños** con prefijo: `feat:`, `fix:`, `test:`, `docs:`,
  `refactor:` o `chore:`. Primero el test en rojo y después el código que lo
  pone en verde.
- **Un PR por historia**, con la plantilla de `.github/pull_request_template.md`:
  historia, criterios cubiertos, evidencia (tests en verde y, si aplica, capturas
  o enlaces) y notas para la revisión.
- **Revisión antes del merge.** El propietario revisa el PR y comenta
  «Aprobado». Solo entonces se hace el merge.

## Tests

- **Cada criterio de aceptación es al menos un test de pytest**, marcado con
  `@pytest.mark.criterio("Hx.y-CAz")`.
- **Excepciones aprobadas.** Se marcan `[evidencia]` en la historia y se
  verifican con capturas o enlaces adjuntos al PR. Son solo dos:
  - la configuración de GitHub y de servicios externos;
  - la fidelidad visual frente a un mockup.
- **Una historia está hecha cuando** cumple todo esto:
  - todos sus CA tienen tests en verde en CI sobre Windows;
  - ruff, mypy e import-linter terminan sin errores;
  - la cobertura del dominio es ≥ 80 %;
  - el PR tiene su evidencia;
  - el propietario la ha aprobado.
- Los tests **no usan la red** (pytest-socket) **ni datos reales**: usan datos
  sintéticos, ficheros de ejemplo y respuestas grabadas.

## Privacidad de datos

- Los datos bancarios, la cartera y las credenciales **solo viven en el ordenador
  del propietario**, en `%LOCALAPPDATA%\FinanzasQuant\`, nunca en el
  repositorio.
- **Nunca se sube a git:** claves `.pem`, bases de datos `.db`, ficheros `.env`
  ni `config.toml`. gitleaks lo comprueba antes de cada commit y en CI.
- El desarrollo se hace solo con **datos sintéticos** (ADR-018). Las pruebas con
  bancos reales las ejecuta el propietario en su PC y anota el resultado en el PR.
- La app no ejecuta operaciones ni compras y no da asesoramiento financiero ni
  fiscal: calcula y explica.
