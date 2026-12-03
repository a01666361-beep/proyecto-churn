https://a01666361-beep.github.io/proyecto-churn/

https://github.com/a01666361-beep/proyecto-churn/actions/runs/45743595998

# Entregable 4 · Sostenible y medible

Equipo 5 · CartPulse Analytics. Corte original: 30 de noviembre de 2026, commit [`40bf596`](https://github.com/a01666361-beep/proyecto-churn/commit/40bf5961cab51dda42abf72998e66e0319b56b06), con su corrida verde [#50](https://github.com/a01666361-beep/proyecto-churn/actions/runs/45743595998). Con la prórroga que nos concedió el profesor, completamos la integración y las verificaciones el 2 de diciembre; cada una lleva su fecha.

## 1. Métricas del producto contra su línea base

Nuestro tablero ayuda a priorizar clientes activos y países para una campaña de retención. El indicador aplica la regla de carrito abandonado superior a 71.25% y al menos seis llamadas a servicio a los clientes activos. Recalculamos con el CSV del cierre, sin filtros. El CSV es un corte estático de 50,000 clientes, sin una segunda observación comparable.

| Indicador | Línea base B1 | Recálculo del corte | Meta e implicación |
|---|---:|---:|---|
| Activos en perfil de riesgo | 2,401 de 35,550 (6.7539%) | 2,401 de 35,550 (6.7539%) | B1 fijó < 5.0% y el 12 de noviembre se ajustó a < 4.5%. La observación queda 2.2539 puntos porcentuales por encima del umbral vigente. |
| Abandono histórico | 14,450 de 50,000 (28.9%) | 14,450 de 50,000 (28.9%) | Referencia del mismo CSV para interpretar segmentos. |

Evidencia del cálculo en [objetivo de negocio](../negocio.md), [indicadores](../src/indicadores.py) y [cambio de meta](https://github.com/a01666361-beep/proyecto-churn/commit/0e05879dfa42). **Implicación:** el tablero ya identifica a los 2,401 clientes a contactar. Para saber si la campaña baja el indicador a menos de 4.5% necesitamos un segundo corte con la misma regla y el mismo denominador.

### Prueba de uso de CartPulse

#### Comparación observada de Canadá y Japón

Hicimos una prueba cronometrada el 2 de diciembre con una persona (`n = 1`): **3 min 25 s (205 s)**. Consigna: comparar Canadá y Japón en la vista de Andrea y elegir el país con mayor porcentaje de activos en riesgo. Eligió **Japón** porque su porcentaje era ligeramente mayor, que es la respuesta correcta.

| País | Activos en riesgo | Total de activos | Porcentaje en el tablero | Porcentaje recalculado |
|---|---:|---:|---:|---:|
| Canadá (Canada) | 283 | 4,255 | 6.7% | 6.65% |
| Japón (Japan) | 125 | 1,839 | 6.8% | 6.80% |

Diferencia recalculada: **0.15 puntos porcentuales a favor de Japón**. Los conteos de ambas capturas coinciden con el CSV.

![Vista de Andrea en la prueba con Canadá, con 283 de 4,255 activos en riesgo](evidencias/05-prueba-canada.png)

![Vista de Andrea en la prueba con Japón, con 125 de 1,839 activos en riesgo](evidencias/06-prueba-japon.png)

#### Primer intento reportado

El primer intento, con la comparación entre Reino Unido y Estados Unidos, tomó **9 minutos**. De ese intento solo registramos el tiempo. Recalculamos las proporciones con la regla predeterminada sobre los activos de cada país:

| País | Activos en riesgo | Total de activos | Porcentaje en riesgo |
|---|---:|---:|---:|
| Reino Unido (UK) | 396 | 5,365 | 7.38% |
| Estados Unidos (USA) | 833 | 12,328 | 6.76% |

Respuesta correcta: priorizar Reino Unido, con 0.62 puntos porcentuales más de activos en riesgo que Estados Unidos.

**Implicación:** de 9 minutos en el primer intento a 3 min 25 s en el segundo, una comparación entre dos países cabe dentro de una junta. Es una sola persona y dos tareas distintas, así que el número indica una tendencia y no un promedio.

## 2. Las cuatro métricas del pipeline

**Ventana** · Del 12 al 30 de noviembre de 2026, ambos inclusive, 19 días en hora de Ciudad de México. Censo de [GitHub Actions](https://github.com/a01666361-beep/proyecto-churn/actions/workflows/validacion-datos.yml). Tomamos como población principal los 38 pushes a `main` evaluados por Validación del contrato de datos. La columna de todos los eventos incluye también pull requests y una ejecución manual. Las 50 corridas terminaron en el primer intento, con un job por corrida. [CSV con SHA, timestamps y enlaces a cada corrida](evidencias/censo-actions-2026-11.csv).

| Métrica de la rúbrica | Pushes de `main` | Todos los eventos | Lectura operativa |
|---|---:|---:|---|
| Frecuencia de despliegue, aproximada por verdes de CI | 31 en 19 días (11.42 por semana) | 42 en 19 días (15.47 por semana) | Número de validaciones exitosas de cambios. |
| Tiempo del commit al despliegue, aproximado por fin del job verde | Mediana de 1 min 03 s (31) | Mediana de 1 min 04.5 s (42) | Tiempo hasta la confirmación de CI, medido desde la fecha del commit. |
| Tasa de fallo del cambio, medida en CI | 7 de 38 (18.42%) | 8 de 50 (16.00%) | Proporción de corridas fallidas. El total incluye el [fallo controlado del PR #2](https://github.com/a01666361-beep/proyecto-churn/actions/runs/43277557193). |
| Tiempo de restauración, medido en CI | Mediana de 19 min 25 s (7) | Mediana de 15 min 54.5 s (8) | Se empareja el final de cada corrida roja con el final de la siguiente verde de la población. |

Las siete rojas de `main`, de la [#19](https://github.com/a01666361-beep/proyecto-churn/actions/runs/44193881525) a la [#25](https://github.com/a01666361-beep/proyecto-churn/actions/runs/44197003942), emparejan con la [#26](https://github.com/a01666361-beep/proyecto-churn/actions/runs/44197156741). La primera roja y la recuperación están separadas por **21 min 46 s**. Ese intervalo describe una racha de CI. El último verde del corte fue la [#50](https://github.com/a01666361-beep/proyecto-churn/actions/runs/45743595998), el 25 de noviembre a las 20:37:55 en Ciudad de México (26 de noviembre a las 02:37:55 UTC), con 59 pruebas. El 30 de noviembre carece de corridas.

Streamlit Cloud despliega desde `main` sin registrar el SHA en GitHub Deployments, así que medimos las cuatro métricas sobre las corridas de CI, que es lo que pide la rúbrica.

**Implicación:** con unos 11 cambios validados por semana y alrededor de un minuto del commit a la confirmación, un ajuste al tablero llega a la URL el mismo día. La única racha roja se resolvió en menos de 22 minutos.

### Registro de Streamlit del 2 de diciembre

El log de **Manage app → Download log** registró el arranque de `main/app.py` a las 23:12:58 UTC y cuatro actualizaciones. Emparejamos cada actualización con la corrida de Actions más cercana, porque el log no incluye el SHA.

| Inicio de actualización (UTC) | Streamlit confirmó actualización (UTC) | Corrida cercana de GitHub Actions |
|---|---|---|
| 23:14:23 | 23:14:25 | [`9ad8ea4`](https://github.com/a01666361-beep/proyecto-churn/actions/runs/46992736182), 23:14:24 UTC |
| 23:20:13 | 23:20:15 | [`e2c5c03`](https://github.com/a01666361-beep/proyecto-churn/actions/runs/46993660721), 23:20:15 UTC |
| 23:22:43 | 23:22:45 | [`2aa05b6`](https://github.com/a01666361-beep/proyecto-churn/actions/runs/46994053927), 23:22:45 UTC |
| 23:39:01 | 23:39:03 | [`19f9223`](https://github.com/a01666361-beep/proyecto-churn/actions/runs/46996530172), 23:39:02 UTC |

Log descargado el 2 de diciembre a las 23:54 UTC. Queda fuera de la ventana de medición y muestra que cada push a `main` llegó a la URL en segundos.

## 3. Design thinking: comparación del mockup con el producto construido

### Evolución documentada

En octubre construimos un mini prototipo HTML con cinco KPI y una regla provisional de inactividad, soporte y antigüedad. Usábamos 200,000 registros, ciudad, género, tipo de suscripción y edad. Nuestro documento original `Contenido_PDF_Visualizaciones_y_Prototipo_KPIs.md` registra esa decisión y sus límites. Después, la nueva base de 50,000 registros nos obligó a replantear las variables y el denominador. El wireframe corregido del bloque 1 presenta tres KPI principales con país, género, edad y criterio configurable. Este wireframe es la referencia visual comparable, no el primer prototipo HTML.

![Wireframe corregido del bloque 1](evidencias/02-wireframe-b1.png)

*Fuente: Presentacion_Equipo5_Churn_Bloque1_Corregida.pdf, diapositiva 9. Wireframe real de la primera entrega corregida.*

![Dashboard construido](evidencias/03-dashboard-final.png)

*Fuente: Dashboard_Python_Team05.pdf, página 8, figura 7. Captura del producto construido.*

| Antes | Después | Por qué se cambió | Evidencia |
|---|---|---|---|
| Tres tarjetas principales (activos, abandono, riesgo) | Dos tarjetas accionables; conteos en subtítulos y peso del grupo | Retroalimentación posterior: eliminar total como KPI principal, concentrarse en la decisión | [Commit de resumen y recomendaciones](https://github.com/a01666361-beep/proyecto-churn/commit/7f996f6bb530), README, figuras |
| Una pantalla de análisis | Tres vistas por persona y navegación por función | Identificamos tareas distintas de retención, operación y presupuesto | [Commit tres pantallas](https://github.com/a01666361-beep/proyecto-churn/commit/3caaad3b5904) |
| Gráficas con títulos de variables | Pregunta y ayuda de interpretación, con una decisión por gráfica | Evitar gráficas decorativas o sin propósito | [Entregable 3](https://github.com/a01666361-beep/proyecto-churn/blob/main/docs/entregable-3.md) |
| Tabla de datos accesible en el wireframe | Lista individual oculta por defecto y limitada a roles autorizados | Reducir exposición y ruido; mínimo privilegio | [Acceso por rol](https://github.com/a01666361-beep/proyecto-churn/blob/main/src/acceso.py) |
| Diseño claro, barras azules/naranjas | Tema oscuro CartPulse con contraste comprobado, etiquetas y texto | Identidad visual y legibilidad verificable | [Investigación 3](https://github.com/a01666361-beep/proyecto-churn/blob/main/investigacion/entregable-3.md) |

**Alternativas descartadas:** (1) la regla de riesgo de siete llamadas y cinco o menos logins, propuesta por la IA, en favor de carrito >71.25% y seis llamadas a partir de nuestro árbol de decisión; (2) la explicación de KPI mediante hover que tapaba cifras, en favor de un desplegable; (3) la autenticación por un mero selector de rol, por no proteger datos. Fuentes: [registro histórico B1](https://github.com/a01666361-beep/proyecto-churn/blob/40bf5961cab51dda42abf72998e66e0319b56b06/prompts/contrato-prompts.md) e investigación B3.

### Trazabilidad de las etapas

| Fecha | Etapa | Artefacto o decisión rastreable |
|---|---|---|
| 14–21 oct | Plan / Design | Documento de visualizaciones y mini prototipo de octubre; cinco KPI y tres factores de riesgo. |
| 26 oct | Definir / iterar | Retroalimentación registrada en el prompt 1 de B1: separar desempeño predictivo de abandono y perfil de riesgo; nueva base de 50,000. |
| 2 nov | Idear / prototipar | [Rediseño en una sola pantalla](https://github.com/a01666361-beep/proyecto-churn/commit/88a18b79709a): de lo general a lo particular. |
| 4–5 nov | Probar / iterar | El hover tapaba cifras; [desplegable y comparaciones](https://github.com/a01666361-beep/proyecto-churn/commit/f20ec60b49cd). |
| 10 nov | Redefinir | [Tres pantallas por persona](https://github.com/a01666361-beep/proyecto-churn/commit/3caaad3b5904) y [dos KPI con resumen y recomendaciones](https://github.com/a01666361-beep/proyecto-churn/commit/7f996f6bb530). |
| 12 nov | Test | [Contrato de datos y prueba de error](https://github.com/a01666361-beep/proyecto-churn/commit/aa5c2e701a1d). |
| 25 nov | Deploy / iterar | [Entregable 3 integrado](https://github.com/a01666361-beep/proyecto-churn/commit/40bf5961cab51dda42abf72998e66e0319b56b06): preguntas, contraste, estado vacío y roles. |

Cada etapa tiene fecha y un artefacto en el repositorio. Nuestra prueba con usuarios es la prueba de uso de la sección 1.

## 4. Análisis del registro de prompts por etapa del SDLC

Analizamos los registros B1, B2, B3 y B4. La unidad de análisis es la solicitud principal numerada; los seguimientos cuentan con su solicitud y una solicitud puede cubrir varias etapas. B1 tiene ocho entradas, B2 una y B3 tres.

| Etapa | Evidencia en los registros | Qué se delegó | Qué no se delegó / decisión del equipo |
|---|---|---|---|
| Plan | B1 #3 y #8 | Lista de tareas, revisión de perfiles | Reparto de responsabilidades, definición del objetivo y alcance |
| Design | B1 #2, #8; #1 como entrada analítica | Propuestas de layout, perfiles y representación | Elegir los KPI, regla de riesgo, aplicar retroalimentación real |
| Build | B1 #4–6, #8; B2 #1; B3 #2–3 | Código, cambios de UI, validaciones y documentación | Aprobar cambios, conservar denominadores y reglas, no exponer datos |
| Test | B2 #1; B3 #1–2 | Generar pruebas de contrato, contraste, acceso, preguntas y estado vacío | Revisar resultados en GitHub Actions, aceptar o corregir; no afirmar que se corrió algo sin evidencia |
| Deploy | B1 #7–8; B3 #1–3 | Guía de publicación y matriz de permisos | Integración en main, secretos, aprobación de acceso y despliegue real |
| Maintain | B4 (2 dic) | Auditoría contra la rúbrica, censo de CI, documentación y publicación del sitio | Verificar cifras, aprobar corrección, medir uso y publicar conservando el historial |

B1 concentra diseño e implementación; B2 traslada controles a Test; B3 incorpora verificación y despliegue; B4 es Maintain. La IA propuso una regla de riesgo que descartamos en favor de nuestro árbol de decisión; también propuso explicaciones por hover que sustituimos. Delegamos la implementación, no la decisión de negocio. B1 #4 y #6 son reconstrucciones y así están marcadas.

Fuentes: [B1 histórico](https://github.com/a01666361-beep/proyecto-churn/blob/40bf5961cab51dda42abf72998e66e0319b56b06/prompts/contrato-prompts.md), [B2](https://github.com/a01666361-beep/proyecto-churn/blob/40bf5961cab51dda42abf72998e66e0319b56b06/prompts/B2.md), [B3](https://github.com/a01666361-beep/proyecto-churn/blob/40bf5961cab51dda42abf72998e66e0319b56b06/prompts/B3.md), [B4](https://github.com/a01666361-beep/proyecto-churn/blob/main/prompts/B4.md).

## 5. Guía para calificar los cuatro entregables

Corrida verde del cierre: [#50](https://github.com/a01666361-beep/proyecto-churn/actions/runs/45743595998) sobre `40bf596`. Corrida verde de la versión publicada: [#59](https://github.com/a01666361-beep/proyecto-churn/actions/runs/47007701218) sobre `main` (2 de diciembre).

| Entregable | Criterio | Resultado y evidencia |
|---|---|---|
| B1 | Objetivo, línea base, meta, contrato y registro | [Negocio](../negocio.md), [contrato del prompt](../contrato-prompt.md), wireframe de la sección 3 y [registro B1](../prompts/B1.md). El [commit original](https://github.com/a01666361-beep/proyecto-churn/commit/b0e6e5946216) acredita la existencia del registro antes del corte. |
| B1 | **1. La URL muestra el dataset asignado en ventana privada** | **Cumple.** La [URL del tablero](https://proyecto-churn-kble5abrozjksmebbubndb.streamlit.app/) abrió el 2 de diciembre en un navegador sin sesión previa y, con el rol Equipo, muestra los 50,000 clientes del dataset asignado (captura debajo de la tabla). |
| B2 | **2. Tipos numéricos correctos** | **Cumple.** El [contrato de datos](../contrato-datos.md) y la [prueba del CSV oficial](../tests/test_contrato_datos.py) comprueban que las columnas numéricas se procesan con tipo numérico. |
| B2 | **3. Tabla con procedencia, orden y sin índice** | **Cumple.** La [lista de campaña de Luis](../paginas/luis.py) declara `column_order`, `hide_index=True` y la [procedencia por columna](../src/tablas_datos.py). El desplegable anota el origen y las transformaciones. |
| B2 | Contrato y detección de datos inválidos | [Workflow de validación](../.github/workflows/validacion-datos.yml), [fallo controlado del PR #2](https://github.com/a01666361-beep/proyecto-churn/actions/runs/43277557193) y [registro B2](../prompts/B2.md). |
| B3 | **4. Pregunta escrita en cada gráfica** | **Cumple.** La [ficha de gráficas](../graficas.md) lleva al inventario de 25 preguntas y a la [prueba](../tests/test_preguntas_graficas.py) de las preguntas de las vistas. |
| B3 | **5. Contraste WCAG 2.2 AA comprobado por el pipeline** | **Cumple.** Los 38 pares evaluados alcanzaron su umbral. Los mínimos observados fueron 4.73:1 en texto normal, 3.12:1 en texto grande y 3.11:1 en elementos no textuales. [Cálculo de contraste](../src/contraste.py), [pruebas](../tests/test_contraste.py) y paso de contraste aprobado en la corrida #50. |
| B3 | **6. Selección vacía declarada y detenida** | **Cumple.** [Andrea](../paginas/andrea.py) avisa y llama a `st.stop()`. La [prueba automatizada](../tests/test_estado_vacio.py) cubre siete pantallas. |
| B3 | Roles, filtros y jerarquía | [Entregable 3](entregable-3.md), [matriz de acceso](../acceso.md) y [registro B3](../prompts/B3.md). |
| B4 | Métricas, design thinking y análisis SDLC | Secciones 1 a 4, [investigación](../investigacion/metricas.md) y [registro B4](../prompts/B4.md). Prueba de uso con decisión correcta en 3 min 25 s, con capturas. |
| B4 | Seis binarios simultáneos y cuatro entregables al corte original del 30 de noviembre | **Cumple.** Los binarios 2 a 6 pasan en la corrida #50 del cierre y en la #59 sobre `main`, que es el código que corre la URL. El binario 1 se verificó el 2 de diciembre sobre la URL publicada. |
| B4 | Documentación viva | **Publicada.** [Sitio](https://a01666361-beep.github.io/proyecto-churn/) generado por el [workflow de documentación](../.github/workflows/documentacion.yml) tras la validación de `main` ([corrida #8](https://github.com/a01666361-beep/proyecto-churn/actions/runs/47007836659), build y deploy en verde). |
| B4 | Presentación y defensa | La retroalimentación del profesor acredita 3 de 3 puntos. |

**Tablero publicado, 2 de diciembre de 2026.** La sesión de Equipo mostró 50,000 clientes, 14,450 abandonos, 35,550 activos y 2,401 activos en perfil de riesgo. En la vista de Luis, el contrato de datos reportó 28 de 28 columnas correctas. En la vista de Andrea aparecieron las preguntas de las gráficas que revisamos. La app publicada corre [`app.py` en `main`](https://github.com/a01666361-beep/proyecto-churn/blob/main/app.py).

![Resumen del tablero publicado en una sesión de demostración, con cifras agregadas y contrato de datos](evidencias/04-resumen-publicado-2026-12-02.jpg)

## 6. Sitio de documentación

https://a01666361-beep.github.io/proyecto-churn/

La [portada](index.md) reúne la guía técnica, el contrato de datos, los entregables y sus fuentes. El sitio se genera desde el Markdown del repositorio con el [flujo de documentación](../.github/workflows/documentacion.yml), que corre después de cada validación exitosa en `main` y publica en GitHub Pages. Cada cambio a la documentación en `main` actualiza el sitio sin pasos manuales. Los listados de clientes y los secretos no se publican.
