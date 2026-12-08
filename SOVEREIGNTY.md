# Revisión de soberanía de LabIA

## Flujo de datos

Durante la preparación, pip descarga paquetes de PyPI y el descargador obtiene pesos y tokenizer de Hugging Face. Estas solicitudes de preparación pueden comunicar la IP y metadatos de descarga. La inferencia usa la CPU del equipo, un directorio local de modelo y una ficha administrativa local. La aplicación no incluye clientes de Gemini, LangSmith, Crossref ni MCP. El JSONL guarda fecha, ruta, decisión, dispositivo y latencia localmente. Excluye el texto de la consulta.

Un modelo local reduce la dependencia de servicios de inferencia. La soberanía también depende de la procedencia del modelo y sus dependencias, la exposición de red y quién tiene acceso al equipo y al JSONL.

## Riesgos previstos

| Riesgo | Prevención | Evidencia por obtener |
|---|---|---|
| Exposición de datos | Datos sintéticos, rechazo de patrones comunes de contacto y bitácora sin la consulta | Comparación con las mismas dos entradas. Llamadas a inferencia antes y después: consulta normal 1 a 1, consulta con correo ficticio 1 a 0 |
| Exposición de servicio | Runtime integrado y uso por CLI | Inspección de puertos y ejecución con Wi-Fi apagado |
| Modelo o dependencia de procedencia incierta | Revisión fijada del modelo, versiones fijadas, inventario de componentes | Instalación limpia y checksum del paquete de entrega |

## Decisión de liberación

Prototipo de demostración para datos sintéticos. Se aprueba el paquete para el ensayo académico con datos sintéticos. Se verificaron la instalación limpia, la consulta con inferencia en CPU y la exclusión de modelos, secretos y bitácoras del ZIP. La prueba con Wi-Fi apagado documenta la red restringida observada. La desconexión total y las pruebas con datos reales quedan fuera de esta decisión. El SBOM inventaría el entorno Python instalado. El modelo se obtiene por separado y se registra mediante su repositorio y revisión.

El ensayo aisló la detección de datos de contacto con inferencia simulada. El rechazo se registró con `inferencia_ms: null` y la bitácora omitió el correo ficticio. La prueba cubre las dos entradas elegidas y no mide la detección de otros identificadores.
