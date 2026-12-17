# LabIA Unidad 5

Un agente local orienta a equipos sobre qué preparar para pedir una revisión de montaje. El modelo clasifica la consulta y el programa recupera la ficha local LABIA-ADM-01. El agente realiza una consulta de lectura y el docente conserva la revisión técnica.

## Preparación con internet

Desde esta carpeta, con Python 3.13 nativo de macOS ARM64:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python descargar_modelo.py
```

La descarga usa el artefacto OpenVINO/Qwen2.5-1.5B-Instruct-int4-ov de Hugging Face. Se almacena en `models/qwen-int4`. El modelo y los logs se excluyen del repositorio.

## Demostración

```bash
source .venv/bin/activate
python labia.py "¿Qué datos debo preparar para pedir la revisión de mi montaje?"
```

La inferencia se ejecuta en el proceso de la CLI con OpenVINO GenAI y CPU. La aplicación desactiva la telemetría de OpenVINO y activa el modo offline del cliente de modelos. La preparación es una fase distinta y usa PyPI y Hugging Face. El objetivo es demostrar una ejecución offline después de preparar el equipo.

La CLI muestra el dispositivo, la latencia de carga y la de inferencia. El log de auditoría queda en `logs/auditoria.jsonl`. Registra eventos estructurados y excluye el texto original de la consulta.

## Evidencia para grabar

En la misma toma continua, mostrar el arranque, la consulta correcta y su repetición con Wi-Fi apagado y otras conexiones desconectadas. Mostrar el monitor de recursos y los puertos con `lsof -nP -iTCP -sTCP:LISTEN`. La CLI usa el runtime integrado y no inicia un servidor HTTP. Las evidencias de recursos y exposición de red se incorporarán después de medirlas.

## Ensayo con la red desconectada en macOS

En la app Terminal, abre esta carpeta y ejecuta la consulta de demostración. Mantén abiertos Terminal y Monitor de Actividad. Después, apaga el Wi-Fi desde el Centro de control y desconecta otras conexiones activas, como Ethernet o el punto de acceso del teléfono. Repite el mismo comando sin volver a instalar paquetes ni descargar pesos.

En la grabación conserva visible el estado de Wi-Fi y la respuesta con el identificador LABIA-ADM-01. El siguiente comando muestra el último evento de auditoría local:

```bash
tail -n 1 logs/auditoria.jsonl
```

Para reunir la evidencia de red, puertos y auditoría con la misma consulta de demostración, ejecuta:

```bash
.venv/bin/python -u evidencia_localidad.py
```

La salida muestra el estado de Wi-Fi, el conteo de rutas por defecto y los puertos TCP visibles del equipo. En la lista de puertos, `p` indica PID, `c` indica el comando y `n` indica la dirección de escucha. Las inspecciones de sockets de LabIA se hacen por separado, usando solo el PID de la CLI. El último bloque muestra el evento JSON leído de la bitácora para esa corrida. Para la evidencia de red restringida, ejecuta el comando después de desconectar las interfaces.

## Verificación del paquete

La [transcripción de la instalación limpia](evidencias/06_instalacion_limpia.txt) documenta la instalación y el arranque en macOS ARM64. El ZIP excluye los pesos, el entorno virtual, las claves y las bitácoras. Para verificar la integridad, coloca el ZIP y su archivo de checksum en la misma carpeta y ejecuta:

```bash
shasum -a 256 -c LabIA_U5_Entrega.zip.sha256
```


## Video de demostración

[Ver el video de demostración de LabIA U5 en Google Drive](https://drive.google.com/file/d/1I-bQ0DYoE6anLkNOJjaXCAp3yfa5QJeC/view?usp=sharing)

### Capturas de la demostración

**Instalación limpia y primera consulta.** La verificación de dependencias terminó correctamente. OpenVINO GenAI cargó el modelo en CPU en 21.24 s y completó la inferencia en 24.160 s.

![Instalación limpia y consulta en CPU](evidencias/video-instalacion.png)

**Red restringida.** El Wi-Fi estaba apagado y el equipo seguía mostrando rutas por defecto asociadas a interfaces `utun`.

![Estado de la red con Wi-Fi apagado](evidencias/video-wifi.png)

**Auditoría de la segunda consulta.** El registro muestra la ruta `PROCEDIMIENTO`, el resultado `ficha_consultada` y 25 181.1 ms de inferencia en CPU.

![Registro JSON de la segunda consulta](evidencias/video-auditoria.png)

**Verificación del ZIP.** La comprobación SHA-256 devolvió `LabIA_U5_Entrega.zip: OK`.

![Verificación SHA-256 del ZIP de entrega](evidencias/video-checksum.png)
