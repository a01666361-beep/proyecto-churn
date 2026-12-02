# Investigación 4 · Métricas del producto y mantenimiento

Equipo 5 · CartPulse Analytics · Elaboración de recuperación: 2 de diciembre de 2026

## 1. Medir si el producto sirve

El éxito del tablero no consiste solamente en mostrar predicciones precisas. El producto debe ayudar al usuario a completar una decisión correcta y mantener el dato confiable. Rodden, Hutchinson y Fu (2010) proponen HEART, cinco dimensiones de experiencia de usuario: Happiness, Engagement, Adoption, Retention y Task Success. La práctica útil es partir de un objetivo, identificar una señal observable y convertirla en una métrica con denominador y periodo. En nuestro contexto, el éxito de tareas y la satisfacción son más relevantes que maximizar el número de visitas: una decisión correcta y rápida puede requerir menos uso del tablero, no más.

Aplicación: Andrea debe elegir un segmento accionable; Luis debe decidir si los datos pueden usarse; Carlos debe priorizar recursos. Las tareas se prueban con criterios fijados antes del ejercicio. Registramos mediana de segundos, tasa de éxito y errores; la satisfacción se recoge al finalizar. La comparación requiere el mismo caso y dataset. Sin observaciones reales no podemos atribuir una mejora a la interfaz. Los KPI de negocio (abandono y perfil de riesgo) se mantienen separados de las métricas de uso y de las métricas predictivas (AUC, recall, etc.).

## 2. DORA y CI: velocidad sin sacrificar estabilidad

Las cuatro métricas clásicas DORA son frecuencia de despliegue, lead time de cambio, tasa de fallos de cambios y tiempo de recuperación. El marco actual distingue tiempo de recuperación de despliegues fallidos e incorpora una quinta métrica de retrabajo. La rúbrica original exige esas cuatro y operacionaliza sus cálculos mediante GitHub Actions: éxitos por ventana, timestamp del commit al despliegue, rojas sobre total, y roja a verde siguiente. Las definiciones de DORA se refieren a producción, no a commits ni a tests.

El pipeline de CartPulse verifica contraste, contrato y comportamiento de la app. Podemos medir frecuencia de ejecuciones, duración, tasa de fallos y recuperación de CI. Un fallo intencional en una rama de demostración es evidencia de detección, no un incidente de producción. Separar fallos deliberados evita interpretar un control que funciona como un problema del producto. Para los números de la rúbrica se necesita el censo de Actions, no una muestra seleccionada. El término despliegue se usa como proxy de corrida verde; la publicación real en Streamlit exige una comprobación independiente. No se inventan cifras ante ausencia de fuentes.

## 3. Design thinking y mantenimiento

El prototipo es una hipótesis visual. El wireframe del bloque 1 concentra tres indicadores principales y una pantalla; el producto final muestra dos KPI, vistas por persona y acceso diferenciado. La diferencia se vincula a retroalimentación registrada y commits. No basta contar componentes: se debe probar si la iteración reduce errores o tiempo de decisión. La documentación de decisiones incluye también alternativas descartadas, razones y fuentes.

## 4. Tres prácticas propuestas

| Qué cambia | Dónde | Por qué |
|---|---|---|
| Ejecutar el contrato y las pruebas de regresión en cada PR y exigir el check antes de integrar | Dentro del pipeline y protección de rama | El control no depende del asistente o de la memoria del equipo. La protección debe configurarla el propietario. |
| Medir tareas de usuario y resultados del negocio con línea base, periodo y regla fija | Fuera del pipeline | Una prueba automatizada no puede demostrar por sí misma la utilidad de una decisión humana ni el efecto de una campaña. |
| Actualizar ficha, métricas y decisiones en el mismo PR y generar el sitio y publicarlo por el workflow de GitHub Actions | Revisión humana del PR y GitHub Pages | Conserva trazabilidad entre código y documentación; requiere verificar el sitio tras publicar. |

## Fuentes

- Rodden, K., Hutchinson, H. y Fu, X. (2010). *Measuring the User Experience on a Large Scale: User-Centered Metrics for Web Applications*. Google Research. https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/
- DORA. *DORA's software delivery performance metrics*. https://dora.dev/guides/dora-metrics/
- DORA. *A history of DORA’s software delivery metrics*. https://dora.dev/insights/dora-metrics-history/
- Google Cloud (2020). *Using the Four Keys to measure your DevOps performance*. https://cloud.google.com/blog/products/DevOps-sre/using-the-four-keys-to-measure-your-devops-performance
- GitHub Docs. *Configuring a publishing source for your GitHub Pages site*. https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- Equipo 5. README y código, SHA 40bf596: https://github.com/a01666361-beep/proyecto-churn/tree/40bf5961cab51dda42abf72998e66e0319b56b06
- Equipo 5. `Presentacion_Equipo5_Churn_Bloque1_Corregida.pdf`, p. 9; `Dashboard_Python_Team05.pdf`, p. 8, figura 7; `Contenido_PDF_Visualizaciones_y_Prototipo_KPIs.md`. Archivos históricos de diseño y documentación del equipo.

Fuentes externas consultadas el 2 de diciembre de 2026.
