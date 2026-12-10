# Política de configuración de LabIA U5

**Alcance.** La política se aplica al arranque normal con `python labia.py`. Un control bloqueado queda fijado por el código durante esa ejecución. Quien mantiene el proyecto puede modificar el código y debe volver a verificar el comportamiento. El agente recibe como argumento únicamente el texto de la consulta.

| Estado | Control o parámetro | Valor y efecto |
|---|---|---|
| Bloqueado durante la ejecución | Red y telemetría | Antes de importar OpenVINO GenAI, la CLI fija `HF_HUB_OFFLINE=1` y `OPENVINO_TELEMETRY_OPTOUT=1`. Carga el modelo desde disco. La descarga ocurre en el script de preparación. |
| Bloqueado durante la ejecución | Filtro de entrada | Rechaza entradas vacías, entradas de más de 600 caracteres y patrones comunes de correo o teléfono antes de llamar al modelo. |
| Bloqueado durante la ejecución | Rutas y acceso a datos | Solo `PROCEDIMIENTO` o `PROCEDIMIENTO.` activan la lectura de la ficha local `LABIA-ADM-01`. Las demás salidas se derivan a la orientación general. La CLI solo ofrece consulta. |
| Bloqueado durante la ejecución | Auditoría | El código fija el archivo local `logs/auditoria.jsonl`. Registra fecha, ruta, resultado, dispositivo, runtime y latencia. El texto de la consulta queda excluido. |
| Ajustable por quien mantiene el proyecto | Modelo y dispositivo | `MODEL` y `DEVICE` en `labia.py`. Valores de la demo: `models/qwen-int4` y `CPU`. Validar compatibilidad, respuesta y latencia antes de cambiar la configuración de la demo. |
| Ajustable por quien mantiene el proyecto | Generación | La llamada a `generate` en `labia.py` usa `max_new_tokens=18` y `do_sample=False`. Si se ajusta, repetir la prueba de rutas y verificar el formato de la etiqueta. |
| Ajustable durante el ensayo | Entrada y diagnóstico | Se puede cambiar el texto de prueba. El script `evidencia_localidad.py` admite `--solo-red` para mostrar el estado de las interfaces sin iniciar el modelo. |

La configuración offline corresponde al cliente de modelos y la telemetría de OpenVINO. La evidencia de red procede de las inspecciones de sockets y del ensayo con Wi-Fi apagado. El filtro cubre formatos comunes de contacto.

## Evidencia para el video

Muestra esta tabla y luego el resultado de `.venv/bin/python verificar_mitigacion.py`. La consulta válida mantiene una llamada a inferencia. La consulta con correo ficticio pasa de una llamada a cero con el filtro activo. En la auditoría del rechazo, `inferencia_ms` es `null`. El ensayo usa inferencia simulada para contar las llamadas.

- [Salida antes y después del filtro](evidencias/05_mitigacion_filtro_contacto.txt)
- [Enrutamiento corregido](evidencias/10_ajuste_ruta_despues.txt)
- [Código de los controles](labia.py)
