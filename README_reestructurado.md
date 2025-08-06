# SSO Consultant Enhanced – MVP con RAG integrado
El SSO Consultant Enhanced es un sistema de consultoría en Seguridad y Salud Ocupacional (SSO) que combina el cumplimiento normativo peruano con análisis predictivo de riesgos, aprendizaje automático y visualización de indicadores claves. La versión Mínimo Producto Viable (MVP) incluye capacidades de Retrieval‑Augmented Generation (RAG) para extraer información de tres documentos normativos (Ley N° 29783, Reglamento DS 005‑2012‑TR y RM 050‑2013) y de un registro de accidentes laborales en formato Excel, proporcionando respuestas fundamentadas en evidencias y datos reales.

## ✨ Características clave
### RAG sobre normativa y datos
Recuperación de contenido normativo: se indexan los documentos legales para que el asistente pueda extraer artículos y principios relevantes. Por ejemplo, el artículo 33 del Reglamento DS 005‑2012‑TR define los registros obligatorios del Sistema de Gestión de Seguridad y Salud en el Trabajo, incluyendo los registros de accidentes, exámenes médicos, monitoreo de agentes físicos y químicos, inspecciones internas, estadísticas, equipos de emergencia, capacitación y auditorías. Estas fuentes son utilizadas como referencia para las respuestas.

Recuperación de datos del registro de accidentes: el sistema carga el archivo Excel con 754 registros de accidentes laborales y permite realizar consultas contextuales. Las preguntas predefinidas se basan en un análisis exhaustivo del dataset (p. ej. procesos con más accidentes, partes del cuerpo más afectadas o evolución anual de accidentes) y alimentan modelos de lenguaje para producir respuestas con tablas y visualizaciones.

### Modelo de lenguaje y RAG
Modelo GPT‑OSS: se utiliza el modelo de código abierto de OpenAI (gpt‑oss) para responder preguntas en español. La capa de RAG alimenta al modelo con fragmentos de documentos normativos y resúmenes estadísticos, mejorando la precisión y trazabilidad de las respuestas.

Justificación con citas: las respuestas incluyen citas de las leyes y reglamentos pertinentes, como los principios de cooperación, información y capacitación o gestión integral establecidos en la Ley N° 29783. Las citas permiten verificar el fundamento legal de cada recomendación.

### Interfaz minimalista
Diseño limpio: la interfaz se inspira en soluciones como CalGPT, pero elimina distracciones. Prioriza la visualización de indicadores y gráficos sencillos que permitan a usuarios de cualquier rol (gerencia, supervisores, trabajadores) entender los riesgos sin conocimientos técnicos.

Preguntas predefinidas: se presentan chips o botones con preguntas frecuentes que guían al usuario hacia insights de alto valor. Ejemplos de preguntas sugeridas para el MVP:

¿Cuál es la forma de accidente más común y en qué sector ocurre?

¿Qué parte del cuerpo es más afectada en los incidentes?

¿Cómo ha evolucionado el número de accidentes por año y cuánto han costado en promedio?

¿Qué agentes causan la mayoría de los accidentes?

¿Existen diferencias significativas entre turnos o tipos de trabajador?

¿Qué artículos de la normativa exigen mantener determinados registros?

Cada pregunta activa el motor de RAG, que recupera los datos pertinentes del Excel y los artículos normativos relacionados, y luego genera una respuesta estructurada con tablas, gráficos y explicaciones.

### Motor analítico
Procesamiento automático del Excel: el sistema importa el registro de accidentes y calcula estadísticas como frecuencias, tendencias temporales, costes totales y promedios. Por ejemplo, en el dataset de ejemplo, las caídas al mismo nivel y los esfuerzos físicos representan las formas de accidente más comunes, mientras que los dedos de la mano y los tobillos son las partes del cuerpo más afectadas; las actividades agrícolas como cosecha de vid o espárrago concentran gran parte de los incidentes. Estos análisis alimentan las respuestas a las preguntas predefinidas.

Modelos de aprendizaje automático: se planea integrar modelos predictivos básicos para estimar el riesgo de futuros accidentes en función de variables como área, tipo de tarea o agente causante. Los modelos se entrenan con el historial del Excel y se actualizan de forma periódica.

### Cumplimiento normativo y consultoría
Normativa peruana: el sistema cubre la Ley N° 29783 y su Reglamento DS 005‑2012‑TR, integrando los principios de seguridad y salud en el trabajo. Entre ellos destacan el principio de cooperación, que exige coordinación entre Estado, empleadores y trabajadores, y el principio de información y capacitación, que obliga a proporcionar formación preventiva adecuada.

Registros obligatorios: el asistente explica qué registros debe llevar la empresa según el artículo 33 del reglamento, así como los plazos de conservación y la obligación de ofrecer consultas a los trabajadores.

Fines y sanciones: se calcularán sanciones de acuerdo con la UIT vigente y el tamaño de la empresa; se proporcionan guías paso a paso para implementar el SGSST (Sistema de Gestión de Seguridad y Salud en el Trabajo) y cumplir con la normativa.

### Contenido del repositorio
El MVP está estructurado en varios componentes:

Carpeta/ArchivoDescripción breve
src/Código fuente del motor de RAG, procesamiento de Excel y backend del chatbot.
public/Recursos estáticos y hojas de estilos de la interfaz minimalista.
data/Carpeta donde se alojan los documentos normativos y el registro de accidentes para su indexación.
docs/Documentación generada automáticamente y manual sobre el uso del sistema y APIs internas.
README_reestructurado.mdEste README. Resume el alcance del MVP, sus componentes y cómo se integran la normativa y el análisis de datos.

### Próximos pasos
Integrar la indexación RAG de los PDFs y el Excel: preprocesar los documentos en fragmentos, extraer metadatos y cargar los embeddings para acelerar la recuperación.

Conectar el modelo GPT‑OSS al backend y diseñar prompts que combinen información recuperada con la consulta del usuario.

Desarrollar la interfaz web con los chips de preguntas predefinidas y las visualizaciones básicas (gráficos de barras, líneas y tablas resumidas).

Implementar los modelos predictivos de riesgos y evaluar su precisión con datos históricos.

Probar el sistema con usuarios reales para ajustar las preguntas predeterminadas, mejorar la experiencia y garantizar la pertinencia de las recomendaciones.

Con esta reestructuración, el proyecto se centra en un MVP funcional que combina cumplimiento normativo y análisis de datos mediante un motor RAG y un modelo GPT‑OSS. La interfaz minimalista y las preguntas predefinidas están diseñadas para extraer el máximo valor del registro de accidentes laborales y de las leyes peruanas, apoyando a las empresas en la implementación efectiva de sus sistemas de seguridad y salud en el trabajo.
