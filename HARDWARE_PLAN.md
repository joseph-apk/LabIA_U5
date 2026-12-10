# Plan de hardware LabIA Unidad 5

| Elemento | Perfil del equipo |
|---|---|
| CPU | Apple M2 ARM64, ocho núcleos, cuatro de rendimiento y cuatro de eficiencia |
| GPU | Apple M2 integrada, diez núcleos. Disponible en el equipo. La configuración del agente usa CPU. |
| NPU | Apple Neural Engine no seleccionado para este runtime. |
| RAM | 8 GB de memoria unificada |
| Sistema | macOS 27.2.1, ARM64 |

Modelo probado: Qwen2.5-1.5B-Instruct comprimido a INT4 por NNCF, representación OpenVINO. La ficha del artefacto indica Apache 2.0 y aproximadamente 936 MB en el repositorio. El cálculo ideal de pesos de 1.54 mil millones de parámetros es aproximadamente 3.08 GB a 16 bits y 0.77 GB a cuatro bits. El tamaño final en disco incluye pesos, metadatos y tokenizer. La memoria del proceso debe medirse por separado porque incluye caché de atención, buffers y runtime.

Runtime integrado: OpenVINO GenAI en CPU. Una CLI de un solo usuario puede llamar al runtime en el proceso y evita tener que exponer un servidor. OVMS tendría sentido para compartir un modelo con varias aplicaciones.

Sistema anterior: chat o CLI → LangGraph → Gemini remoto → herramientas locales y servicios externos.
Sistema propuesto: CLI → filtro de entrada → modelo OpenVINO en CPU → etiqueta validada → ficha local → respuesta y auditoría JSONL.

Hipótesis: los pesos comprimidos permiten ejecutar la tarea de consulta en este equipo con una respuesta utilizable. Comparar latencia y calidad con un modelo de referencia antes de atribuir diferencias a la cuantización. La comparación de precisión queda pendiente.

## Primera medición

La consulta de revisión recuperó LABIA-ADM-01 con OpenVINO GenAI 2026.5 en CPU. La carga tomó 30.22 s, la inferencia 30.998 s y el proceso completo 66.04 s. macOS reportó 2,262,499,328 bytes de RSS máximo y 6,358,260,168 bytes de huella máxima. Son métricas distintas. La descarga ocupó unos 893 MiB en disco. Se requiere repetir y medir en la demostración. La latencia y el margen de RAM son las limitaciones observadas en esta primera ejecución.

La segunda ejecución independiente devolvió la misma ficha. Carga: 25.24 s. Inferencia: 28.540 s. Tiempo total: 55.92 s. RSS máximo: 2,378,301,440 bytes. Huella máxima: 6,358,391,288 bytes.

En el ensayo manual con Wi-Fi desactivado, la carga tomó 19.23 s y la inferencia 11.550 s. La CLI recuperó LABIA-ADM-01 y el JSONL registró 11,549.5 ms. En esta corrida no se midió memoria.

El archivo de pesos INT4 local pesa 909,864,660 bytes. La versión FP16 publicada pesa 3,087,429,002 bytes. La reducción para este archivo es 70.5%. Consulta la [evidencia de compresión](evidencias/08_compresion_fp16_int4.md).

El 10 de diciembre se exportaron FP16 e INT4 localmente desde el mismo IR FP16. Ambas versiones recuperaron la misma ficha. FP16 registró 8.221 s de inferencia. INT4 registró 88.850 s y 58.109 s en dos corridas. Los pesos INT4 ocuparon 70.54 % menos espacio. Consulta los tiempos de carga y el procedimiento en [la evidencia de compresión](evidencias/08_compresion_fp16_int4.md).
