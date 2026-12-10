# Compresión de pesos de Qwen2.5 1.5B Instruct

| Versión OpenVINO | Archivo | Tamaño en bytes | Tamaño decimal |
|---|---|---:|---:|
| FP16 | openvino_model.bin | 3,087,429,002 | 3.087 GB |
| INT4 | openvino_model.bin | 909,864,660 | 0.910 GB |

Reducción del archivo de pesos de **70.5%**. El tamaño FP16 procede del inventario público de Hugging Face. El tamaño INT4 se midió sobre el archivo local de la demo. La comparación cubre el archivo de pesos. La memoria del proceso se mide por separado.

## Comandos de exportación para mostrar en el video

```bash
optimum-cli export openvino --model Qwen/Qwen2.5-1.5B-Instruct \
  --task text-generation-with-past --weight-format fp16 models/qwen-fp16-export

optimum-cli export openvino --model Qwen/Qwen2.5-1.5B-Instruct \
  --task text-generation-with-past --weight-format int4 \
  --sym --group-size 128 --ratio 1.0 models/qwen-int4-export
```

Son comandos de referencia. La demo ejecutó el INT4 publicado por OpenVINO. La exportación local y la inferencia FP16 se completaron en el ensayo descrito abajo. La ejecución INT4 con Wi-Fi apagado recuperó LABIA-ADM-01 y registró 9.785 s de inferencia. La diferencia de calidad y latencia entre precisiones requiere ejecutar ambas con las mismas entradas.

- [Modelo FP16](https://huggingface.co/OpenVINO/Qwen2.5-1.5B-Instruct-fp16-ov)
- [Modelo INT4 y parámetros NNCF](https://huggingface.co/OpenVINO/Qwen2.5-1.5B-Instruct-int4-ov)
- [Guía de exportación de OpenVINO](https://openvinotoolkit.github.io/openvino.genai/docs/guides/model-preparation/convert-to-openvino/)

## Ensayo local del 10 de diciembre de 2026

Se partió del IR FP16 de OpenVINO. El script `exportar_comparacion.py` guardó una copia local en FP16 y aplicó NNCF para generar la versión INT4. NNCF comprimió el 85 % de los parámetros en INT4 simétrico con grupos de 128 y el 15 % en INT8. El comando ejecutado fue `PYTHONPATH=/tmp/labia-nncf .venv/bin/python -u exportar_comparacion.py`.

Consulta: ¿Qué datos debo preparar para pedir la revisión de mi montaje?

| Exportación local | Pesos (bytes) | Carga | Inferencia |
|---|---:|---:|---:|
| FP16 | 3,087,429,034 | 14.96 s | 8.221 s |
| INT4 | 909,689,456 | 19.39 s | 88.850 s |

Ambas corridas usaron OpenVINO GenAI en CPU, con un máximo de 18 tokens y generación sin muestreo. La respuesta coincidió línea por línea y mostró LABIA-ADM-01. El texto procede de la misma ficha local después de que el modelo clasifica la consulta. La reducción de los pesos exportados fue del 70.54 %. La medición corresponde a una consulta por configuración.

La repetición INT4 mantuvo la misma respuesta. La carga fue de 34.07 s y la inferencia de 58.109 s. Estos tiempos muestran variación entre corridas y se conservan junto a la primera medición.
