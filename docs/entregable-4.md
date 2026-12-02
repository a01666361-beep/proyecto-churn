# Entregable 4 · Sostenible y medible — integración parcial

Equipo 5 · CartPulse Analytics. Recuperación documental del 2 de diciembre de 2026 a partir del SHA de cierre `40bf596`. Esta integración incluye únicamente las secciones documentales respaldadas; no es una entrega completa ni se realizó antes del plazo.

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

Se analizaron los registros originales B1, B2 y B3, y se documenta la recuperación B4 posterior al cierre. La unidad de análisis es la solicitud principal numerada (los seguimientos se agrupan con su solicitud); una solicitud puede cubrir varias etapas. B1 contiene ocho entradas, B2 una y B3 tres solicitudes principales. No se cuentan reconstrucciones como transcripciones literales. B4 no se suma a los prompts del periodo evaluado porque fue elaborado el 2 de diciembre.

| Etapa | Evidencia en los registros | Qué se delegó | Qué no se delegó / decisión del equipo |
|---|---|---|---|
| Plan | B1 #3 y #8 | Lista de tareas, revisión de perfiles | Reparto de responsabilidades, definición del objetivo y alcance |
| Design | B1 #2, #8; #1 como entrada analítica | Propuestas de layout, perfiles y representación | Elegir los KPI, regla de riesgo, aplicar retroalimentación real |
| Build | B1 #4–6, #8; B2 #1; B3 #2–3 | Código, cambios de UI, validaciones y documentación | Aprobar cambios, conservar denominadores y reglas, no exponer datos |
| Test | B2 #1; B3 #1–2 | Generar pruebas de contrato, contraste, acceso, preguntas y estado vacío | Revisar resultados en GitHub Actions, aceptar o corregir; no afirmar que se corrió algo sin evidencia |
| Deploy | B1 #7–8; B3 #1–3 | Guía de publicación y matriz de permisos | Integración en main, secretos, aprobación de acceso y despliegue real |
| Maintain | B4, 2 dic (fuera de plazo) | Auditoría, métricas, documentación, recuperación de rutas | Verificar cifras, aprobar corrección, medir uso y publicar; no modificar el historial |

B1 concentra diseño e implementación; B2 traslada controles a Test; B3 incorpora verificación y despliegue. El registro del cierre original no acredita Maintain: B4 se está elaborando posteriormente. La IA propuso una regla de riesgo que el equipo descartó en favor del árbol de decisión; también propuso explicaciones por hover que se sustituyeron. Esto muestra que delegar la implementación no equivale a delegar la decisión de negocio. Los registros contienen vacíos (B1 #4 y #6 reconstruidos, #8 ajuste no documentado), que se conservan.

Fuentes: [B1 histórico](https://github.com/a01666361-beep/proyecto-churn/blob/40bf5961cab51dda42abf72998e66e0319b56b06/prompts/contrato-prompts.md), [B2](https://github.com/a01666361-beep/proyecto-churn/blob/40bf5961cab51dda42abf72998e66e0319b56b06/prompts/B2.md), [B3](https://github.com/a01666361-beep/proyecto-churn/blob/40bf5961cab51dda42abf72998e66e0319b56b06/prompts/B3.md), `prompts/B4.md` (recuperación).
