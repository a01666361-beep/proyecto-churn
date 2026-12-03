https://a01666361-beep.github.io/proyecto-churn/ · URL prevista. El sitio seguía pendiente de activación el 2 de diciembre de 2026.

Corrida verde más reciente al corte original · https://github.com/a01666361-beep/proyecto-churn/actions/runs/45743595998

# Entregable 4 · Sostenible y medible

Equipo 5 · CartPulse Analytics. El plazo original terminaba el 30 de noviembre de 2026, hora de Ciudad de México. El equipo informó que el profesor concedió una prórroga para completar el trabajo. Al corte original el repositorio correspondía a [`40bf596`](https://github.com/a01666361-beep/proyecto-churn/commit/40bf5961cab51dda42abf72998e66e0319b56b06). Esta ficha registra la integración y las verificaciones realizadas el 2 de diciembre con su fecha efectiva.

## 1. Métricas del producto contra su línea base

El tablero ayuda a priorizar clientes activos y países para una campaña de retención. El indicador aplica la regla de carrito abandonado superior a 71.25% y al menos seis llamadas a servicio a los clientes activos. El recálculo con el CSV del cierre, sin filtros, dio los siguientes valores. El CSV es un corte estático de 50,000 clientes y carece de una segunda observación comparable.

| Indicador | Línea base B1 | Recálculo del corte | Meta e implicación |
|---|---:|---:|---|
| Activos en perfil de riesgo | 2,401 de 35,550 (6.7539%) | 2,401 de 35,550 (6.7539%) | B1 fijó < 5.0% y el 12 de noviembre se ajustó a < 4.5%. La observación queda 2.2539 puntos porcentuales por encima del umbral vigente. |
| Abandono histórico | 14,450 de 50,000 (28.9%) | 14,450 de 50,000 (28.9%) | Referencia del mismo CSV para interpretar segmentos. |

Evidencia del cálculo en [objetivo de negocio](../negocio.md), [indicadores](../src/indicadores.py) y [cambio de meta](https://github.com/a01666361-beep/proyecto-churn/commit/0e05879dfa42). Para medir la evolución del riesgo hace falta un corte posterior comparable, con la misma regla y el mismo denominador. Para atribuir un cambio a la campaña se necesitan fechas, clientes elegibles asignados a campaña y a comparación, y sus resultados observados.

### Prueba de uso de CartPulse

#### Comparación observada de Canadá y Japón

El equipo reportó el 2 de diciembre una prueba cronometrada de **3 min 25 s (205 s)**, correspondiente a un ejercicio (`n = 1`). La consigna fue comparar Canadá y Japón en la vista de Andrea y elegir el país con mayor porcentaje de clientes activos en riesgo. El equipo **eligió Japón** y explicó que el porcentaje era ligeramente mayor. La respuesta cumple el criterio del ejercicio.

| País | Activos en riesgo | Total de activos | Porcentaje en el tablero | Porcentaje recalculado |
|---|---:|---:|---:|---:|
| Canadá (Canada) | 283 | 4,255 | 6.7% | 6.65% |
| Japón (Japan) | 125 | 1,839 | 6.8% | 6.80% |

La diferencia recalculada fue de **0.15 puntos porcentuales a favor de Japón**. Los conteos de ambas capturas coinciden con el CSV. El recorte de Canadá se identificó por sus 6,023 registros y sus conteos de activos.

![Vista de Andrea en la prueba con Canadá, con 283 de 4,255 activos en riesgo](evidencias/05-prueba-canada.png)

![Vista de Andrea en la prueba con Japón, con 125 de 1,839 activos en riesgo](evidencias/06-prueba-japon.png)

#### Primer intento reportado

El equipo reportó **9 minutos en el primer intento** de comparación en CartPulse. Quedaron sin registrar la elección, la justificación y qué pasos incluyó el cronómetro. Ese intento correspondía a la comparación entre Reino Unido y Estados Unidos. La observación de Canadá y Japón documenta otra tarea. La comparación con el método anterior y el impacto de una campaña quedan pendientes de medición.

Para comprobar el ejercicio se recalculó la proporción para Reino Unido y Estados Unidos con la regla predeterminada. Los conteos corresponden a los clientes activos de cada país.

| País | Activos en riesgo | Total de activos | Porcentaje en riesgo |
|---|---:|---:|---:|
| Reino Unido (UK) | 396 | 5,365 | 7.38% |
| Estados Unidos (USA) | 833 | 12,328 | 6.76% |

**Respuesta esperada del ejercicio.** Priorizar Reino Unido, con 0.62 puntos porcentuales más de activos en riesgo que Estados Unidos. El resultado se calculó a partir del CSV. La elección durante la prueba quedó sin registrar.

Para una comparación de tiempos, usar el mismo corte y la misma consigna con el insumo habitual y con CartPulse. Registrar fecha, versión, segundos hasta la decisión, respuesta, errores y cualquier ayuda. Los archivos históricos muestran un cambio de tres a dos KPI principales y de una pantalla a tres vistas por perfil.

## 2. Las cuatro métricas del pipeline

**Ventana** · Del 12 al 30 de noviembre de 2026, ambos inclusive, 19 días en hora de Ciudad de México. Censo de [GitHub Actions](https://github.com/a01666361-beep/proyecto-churn/actions/workflows/validacion-datos.yml). La población principal son los 38 pushes a `main` evaluados por Validación del contrato de datos. La columna de todos los eventos incluye también pull requests y una ejecución manual. Las 50 corridas terminaron en el primer intento, con un job por corrida. [CSV con SHA, timestamps y enlaces a cada corrida](evidencias/censo-actions-2026-11.csv).

| Métrica de la rúbrica | Pushes de `main` | Todos los eventos | Lectura operativa |
|---|---:|---:|---|
| Frecuencia de despliegue, aproximada por verdes de CI | 31 en 19 días (11.42 por semana) | 42 en 19 días (15.47 por semana) | Número de validaciones exitosas de cambios. |
| Tiempo del commit al despliegue, aproximado por fin del job verde | Mediana de 1 min 03 s (31) | Mediana de 1 min 04.5 s (42) | Tiempo hasta la confirmación de CI, medido desde la fecha del commit. |
| Tasa de fallo del cambio, medida en CI | 7 de 38 (18.42%) | 8 de 50 (16.00%) | Proporción de corridas fallidas. El total incluye el [fallo controlado del PR #2](https://github.com/a01666361-beep/proyecto-churn/actions/runs/43277557193). |
| Tiempo de restauración, medido en CI | Mediana de 19 min 25 s (7) | Mediana de 15 min 54.5 s (8) | Se empareja el final de cada corrida roja con el final de la siguiente verde de la población. |

Las siete rojas de `main`, de la [#19](https://github.com/a01666361-beep/proyecto-churn/actions/runs/44193881525) a la [#25](https://github.com/a01666361-beep/proyecto-churn/actions/runs/44197003942), emparejan con la [#26](https://github.com/a01666361-beep/proyecto-churn/actions/runs/44197156741). La primera roja y la recuperación están separadas por **21 min 46 s**. Ese intervalo describe una racha de CI. El último verde del corte fue la [#50](https://github.com/a01666361-beep/proyecto-churn/actions/runs/45743595998), el 25 de noviembre a las 20:37:55 en Ciudad de México (26 de noviembre a las 02:37:55 UTC), con 59 pruebas. El 30 de noviembre carece de corridas.

La consulta de [GitHub Deployments](https://api.github.com/repos/a01666361-beep/proyecto-churn/deployments) devolvió cero registros antes de esta corrección. El workflow de la ventana valida datos, contraste y pruebas. Para medir cuándo llegó cada cambio a la URL de Streamlit hacen falta registros que vinculen el SHA y la hora de despliegue. Para medir impacto y restauración en producción hace falta también el historial de incidentes.

### Registro de Streamlit consultado después del corte original

La descarga de **Manage app → Download log** del 2 de diciembre registró el arranque de `main/app.py` a las 23:12:58 UTC y cuatro actualizaciones completadas. La única fecha del archivo fue el 2 de diciembre de 2026. La correspondencia de la tabla se basa en la proximidad entre los eventos de Streamlit y la creación de las corridas de GitHub Actions. El log de Streamlit no incluyó los SHA.

| Inicio de actualización (UTC) | Streamlit confirmó actualización (UTC) | Corrida cercana de GitHub Actions |
|---|---|---|
| 23:14:23 | 23:14:25 | [`9ad8ea4`](https://github.com/a01666361-beep/proyecto-churn/actions/runs/46992736182), 23:14:24 UTC |
| 23:20:13 | 23:20:15 | [`e2c5c03`](https://github.com/a01666361-beep/proyecto-churn/actions/runs/46993660721), 23:20:15 UTC |
| 23:22:43 | 23:22:45 | [`2aa05b6`](https://github.com/a01666361-beep/proyecto-churn/actions/runs/46994053927), 23:22:45 UTC |
| 23:39:01 | 23:39:03 | [`19f9223`](https://github.com/a01666361-beep/proyecto-churn/actions/runs/46996530172), 23:39:02 UTC |

Fuente de Streamlit · registro del tablero publicado descargado el 2 de diciembre a las 23:54 UTC. Las cuatro actualizaciones quedan fuera de la ventana de medición del 12 al 30 de noviembre. El archivo consultado permite documentar las actualizaciones del 2 de diciembre.

## 3. Design thinking: comparación del mockup con el producto construido

### Evolución documentada

En octubre se construyó un mini prototipo HTML con cinco KPI y una regla provisional de inactividad, soporte y antigüedad. Se usaban 200,000 registros, ciudad, género, tipo de suscripción y edad. El documento original `Contenido_PDF_Visualizaciones_y_Prototipo_KPIs.md` registra esa decisión y sus límites. Después, la nueva base de 50,000 registros obligó a replantear las variables y el denominador. El wireframe corregido del bloque 1 presenta tres KPI principales con país, género, edad y criterio configurable. Este wireframe es la referencia visual comparable, no el primer prototipo HTML.

![Wireframe corregido del bloque 1](evidencias/02-wireframe-b1.png)

*Fuente: Presentacion_Equipo5_Churn_Bloque1_Corregida.pdf, diapositiva 9. Wireframe real de la primera entrega corregida.*

![Dashboard construido](evidencias/03-dashboard-final.png)

*Fuente: Dashboard_Python_Team05.pdf, página 8, figura 7. Captura del producto construido; se recortó la figura, no se generó ni alteró el contenido del dashboard.*

| Antes | Después | Por qué se cambió | Evidencia |
|---|---|---|---|
| Tres tarjetas principales (activos, abandono, riesgo) | Dos tarjetas accionables; conteos en subtítulos y peso del grupo | Retroalimentación posterior: eliminar total como KPI principal, concentrarse en la decisión | [Commit de resumen y recomendaciones](https://github.com/a01666361-beep/proyecto-churn/commit/7f996f6bb530), README, figuras |
| Una pantalla de análisis | Tres vistas por persona y navegación por función | Se identificaron tareas distintas de retención, operación y presupuesto | [Commit tres pantallas](https://github.com/a01666361-beep/proyecto-churn/commit/3caaad3b5904) |
| Gráficas con títulos de variables | Pregunta y ayuda de interpretación, con una decisión por gráfica | Evitar gráficas decorativas o sin propósito | [Entregable 3](https://github.com/a01666361-beep/proyecto-churn/blob/main/docs/entregable-3.md) |
| Tabla de datos accesible en el wireframe | Lista individual oculta por defecto y limitada a roles autorizados | Reducir exposición y ruido; mínimo privilegio | [Acceso por rol](https://github.com/a01666361-beep/proyecto-churn/blob/main/src/acceso.py) |
| Diseño claro, barras azules/naranjas | Tema oscuro CartPulse con contraste comprobado, etiquetas y texto | Identidad visual y legibilidad verificable | [Investigación 3](https://github.com/a01666361-beep/proyecto-churn/blob/main/investigacion/entregable-3.md) |

**Alternativas descartadas con evidencia:** (1) la regla de riesgo propuesta por el asistente de siete llamadas y cinco o menos logins, en favor de carrito >71.25% y seis llamadas a partir del árbol de decisión del equipo; (2) la explicación de KPI mediante hover que tapaba cifras, en favor de un desplegable; (3) la autenticación por un mero selector de rol, por no proteger datos. Fuentes: [registro histórico B1](https://github.com/a01666361-beep/proyecto-churn/blob/40bf5961cab51dda42abf72998e66e0319b56b06/prompts/contrato-prompts.md) e investigación B3. Estos son descartes registrados, no una sesión Crazy 8s inventada.

### Trazabilidad de las etapas (evidencia histórica)

| Fecha | Etapa | Artefacto o decisión rastreable |
|---|---|---|
| 14–21 oct | Plan / Design | Documento de visualizaciones y mini prototipo de octubre; cinco KPI y tres factores de riesgo. |
| 26 oct | Definir / iterar | Retroalimentación registrada en el prompt 1 de B1: separar desempeño predictivo de abandono y perfil de riesgo; nueva base de 50,000. |
| 2 nov | Idear / prototipar | [Rediseño en una sola pantalla](https://github.com/a01666361-beep/proyecto-churn/commit/88a18b79709a): de lo general a lo particular. |
| 4–5 nov | Probar / iterar | El hover tapaba cifras; [desplegable y comparaciones](https://github.com/a01666361-beep/proyecto-churn/commit/f20ec60b49cd). |
| 10 nov | Redefinir | [Tres pantallas por persona](https://github.com/a01666361-beep/proyecto-churn/commit/3caaad3b5904) y [dos KPI con resumen y recomendaciones](https://github.com/a01666361-beep/proyecto-churn/commit/7f996f6bb530). |
| 12 nov | Test | [Contrato de datos y prueba de error](https://github.com/a01666361-beep/proyecto-churn/commit/aa5c2e701a1d). |
| 25 nov | Deploy / iterar | [Entregable 3 integrado](https://github.com/a01666361-beep/proyecto-churn/commit/40bf5961cab51dda42abf72998e66e0319b56b06): preguntas, contraste, estado vacío y roles. |

La tabla reconstruye el proceso a partir de artefactos y fechas reales; no afirma que se haya efectuado una sesión formal de design thinking ni pruebas con usuarios no registradas.

## 4. Análisis del registro de prompts por etapa del SDLC

Se analizaron los registros originales B1, B2 y B3 y la recuperación B4 del 2 de diciembre. La unidad de análisis es la solicitud principal numerada (los seguimientos se agrupan con su solicitud). Una solicitud puede cubrir varias etapas. B1 contiene ocho entradas, B2 una y B3 tres solicitudes principales. Los conteos hasta el 30 de noviembre corresponden al corte original. El registro B4 documenta las intervenciones del 2 de diciembre.

| Etapa | Evidencia en los registros | Qué se delegó | Qué no se delegó / decisión del equipo |
|---|---|---|---|
| Plan | B1 #3 y #8 | Lista de tareas, revisión de perfiles | Reparto de responsabilidades, definición del objetivo y alcance |
| Design | B1 #2, #8; #1 como entrada analítica | Propuestas de layout, perfiles y representación | Elegir los KPI, regla de riesgo, aplicar retroalimentación real |
| Build | B1 #4–6, #8; B2 #1; B3 #2–3 | Código, cambios de UI, validaciones y documentación | Aprobar cambios, conservar denominadores y reglas, no exponer datos |
| Test | B2 #1; B3 #1–2 | Generar pruebas de contrato, contraste, acceso, preguntas y estado vacío | Revisar resultados en GitHub Actions, aceptar o corregir; no afirmar que se corrió algo sin evidencia |
| Deploy | B1 #7–8; B3 #1–3 | Guía de publicación y matriz de permisos | Integración en main, secretos, aprobación de acceso y despliegue real |
| Maintain | B4, 2 dic, después del corte original | Auditoría, métricas, documentación, recuperación de rutas | Verificar cifras, aprobar corrección, medir uso y publicar conservando el historial |

B1 concentra diseño e implementación; B2 traslada controles a Test; B3 incorpora verificación y despliegue. El registro del cierre original no acredita Maintain: B4 se está elaborando posteriormente. La IA propuso una regla de riesgo que el equipo descartó en favor del árbol de decisión; también propuso explicaciones por hover que se sustituyeron. Esto muestra que delegar la implementación no equivale a delegar la decisión de negocio. Los registros contienen vacíos (B1 #4 y #6 reconstruidos, #8 ajuste no documentado), que se conservan.

Fuentes: [B1 histórico](https://github.com/a01666361-beep/proyecto-churn/blob/40bf5961cab51dda42abf72998e66e0319b56b06/prompts/contrato-prompts.md), [B2](https://github.com/a01666361-beep/proyecto-churn/blob/40bf5961cab51dda42abf72998e66e0319b56b06/prompts/B2.md), [B3](https://github.com/a01666361-beep/proyecto-churn/blob/40bf5961cab51dda42abf72998e66e0319b56b06/prompts/B3.md), `prompts/B4.md` (recuperación).

## 5. Guía para calificar los cuatro entregables

La matriz de binarios usa el código del corte original `40bf596` y su corrida verde [#50](https://github.com/a01666361-beep/proyecto-churn/actions/runs/45743595998). Las verificaciones del código y del acceso se realizaron el 2 de diciembre.

| Entregable | Criterio | Resultado y evidencia |
|---|---|---|
| B1 | Objetivo, línea base, meta, contrato y registro | [Negocio](../negocio.md), [contrato del prompt](../contrato-prompt.md), wireframe de la sección 3 y [registro B1](../prompts/B1.md). El [commit original](https://github.com/a01666361-beep/proyecto-churn/commit/b0e6e5946216) acredita la existencia del registro antes del corte. La ruta se corrigió el 2 de diciembre. |
| B1 | **1. La URL muestra el dataset asignado en ventana privada** | **Dataset publicado verificado el 2 de diciembre en una sesión de navegador independiente.** La [URL del tablero](https://proyecto-churn-kble5abrozjksmebbubndb.streamlit.app/) abrió sin sesión previa. Tras ingresar con el rol Equipo, el resumen mostró 50,000 clientes y cifras que coinciden con el corte del repositorio. Véase la captura debajo de la tabla. |
| B2 | **2. Tipos numéricos correctos** | **Verificado en código y CI.** El [contrato de datos](../contrato-datos.md) y la [prueba del CSV oficial](../tests/test_contrato_datos.py) comprueban que las columnas numéricas se procesan con tipo numérico. |
| B2 | **3. Tabla con procedencia, orden y sin índice** | **Verificado en el código de cierre.** La [lista de campaña de Luis](../paginas/luis.py) declara `column_order`, `hide_index=True` y la [procedencia por columna](../src/tablas_datos.py). El desplegable anota el origen y las transformaciones. |
| B2 | Contrato y detección de datos inválidos | [Workflow de validación](../.github/workflows/validacion-datos.yml), [fallo controlado del PR #2](https://github.com/a01666361-beep/proyecto-churn/actions/runs/43277557193) y [registro B2](../prompts/B2.md). |
| B3 | **4. Pregunta escrita en cada gráfica** | **Verificado en código y CI.** La [ficha de gráficas](../graficas.md) lleva al inventario de 25 preguntas y a la [prueba](../tests/test_preguntas_graficas.py) de las preguntas de las vistas. |
| B3 | **5. Contraste WCAG 2.2 AA comprobado por el pipeline** | **Verificado para la paleta revisada.** Los 38 pares evaluados alcanzaron su umbral. Los mínimos observados fueron 4.73:1 en texto normal, 3.12:1 en texto grande y 3.11:1 en elementos no textuales. [Cálculo de contraste](../src/contraste.py), [pruebas](../tests/test_contraste.py) y paso de contraste aprobado en la corrida #50. |
| B3 | **6. Selección vacía declarada y detenida** | **Verificado en código y CI.** [Andrea](../paginas/andrea.py) avisa y llama a `st.stop()`. La [prueba automatizada](../tests/test_estado_vacio.py) cubre siete pantallas. |
| B3 | Roles, filtros y jerarquía | [Entregable 3](entregable-3.md), [matriz de acceso](../acceso.md) y [registro B3](../prompts/B3.md). |
| B4 | Métricas, design thinking y análisis SDLC | Secciones 1 a 4, [investigación](../investigacion/metricas.md) y [registro B4](../prompts/B4.md). Se documentó una decisión acertada en 3 min 25 s con capturas. Quedan pendientes la comparación con el método anterior y la evolución del riesgo. |
| B4 | Seis binarios simultáneos y cuatro entregables al corte original del 30 de noviembre | El código del corte original respalda los binarios 2 a 6. El acceso al dataset publicado y la integración de la ficha se verificaron el 2 de diciembre. El registro de Streamlit disponible cubre esa última fecha. |
| B4 | Documentación viva | Flujo de generación preparado, pendiente de activación y verificación en Pages. |
| B4 | Presentación y defensa | La retroalimentación del profesor acredita 3 de 3 puntos. |

**Comprobación posterior del tablero publicado, 2 de diciembre de 2026.** La sesión de Equipo mostró 50,000 clientes, 14,450 abandonos, 35,550 activos y 2,401 activos en perfil de riesgo. En la vista de Luis, el contrato de datos reportó 28 de 28 columnas correctas. En la vista de Andrea aparecieron las preguntas de las gráficas inspeccionadas. El botón de código fuente abrió [`app.py` en `main`](https://github.com/a01666361-beep/proyecto-churn/blob/main/app.py); para identificar un despliegue concreto hace falta su SHA inmutable.

![Resumen del tablero publicado en una sesión de demostración, con cifras agregadas y contrato de datos](evidencias/04-resumen-publicado-2026-12-02.jpg)

## 6. Sitio de documentación y mantenimiento

La [portada](index.md) reúne la guía técnica, el contrato de datos, los entregables y sus fuentes. GitHub Actions genera el sitio desde Markdown versionado después de una validación exitosa en `main`. Las capturas agregadas y el censo de CI integran la documentación. Los listados de clientes y secretos quedan fuera de los archivos publicados.

El [flujo de documentación](../.github/workflows/documentacion.yml) guarda una vista previa como artefacto de Actions en cada generación. El 2 de diciembre la cuenta disponible podía subir commits y carecía de permisos para habilitar Pages. La activación requiere seleccionar **GitHub Actions** en [Settings → Pages](https://github.com/a01666361-beep/proyecto-churn/settings/pages) con permisos de administrador o mantenimiento. Una vez activado, se puede volver a ejecutar la validación en `main` o relanzar el flujo de documentación para el commit vigente.
