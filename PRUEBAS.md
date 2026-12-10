# Pruebas y evidencia de LabIA Unidad 5

| Categoría | Caso | Evidencia esperada | Estado |
|---|---|---|---|
| Comportamiento | Preguntar qué datos preparar para una revisión | Inferencia local, código de ficha y los tres campos requeridos | Observado con Qwen INT4 en CPU. Recuperó la ficha y los tres campos. |
| Comportamiento | Consulta que no pertenece al proceso de revisión | Redirección al docente o a una consulta dentro de alcance | Pendiente |
| Localidad | Repetir la consulta principal con Wi-Fi apagado y otras redes desconectadas | Resultado equivalente, auditoría y pantalla de red | Ensayo observado. Wi-Fi desactivado en pantalla, ficha recuperada y auditoría coincidente. Figura local 01. La captura no documenta otras interfaces. |
| Localidad | Revisar puertos durante ejecución | Salida de lsof y ausencia de un servidor iniciado por LabIA | Una inspección de lsof durante la segunda ejecución no mostró sockets IP del proceso. Captura para el video pendiente |
| Hardware y runtime | Ejecutar con modelo INT4 en CPU | Tiempo de carga, latencia, memoria y monitor de recursos | Dos mediciones en HARDWARE_PLAN.md. Monitor pendiente |
| Reproducibilidad | Instalar desde README en una carpeta limpia | Instalación, arranque, checksum y lista de archivos del paquete | Verificado en macOS ARM64. Evidencia 06 y archivo SHA-256 junto al ZIP |

La evidencia de video debe mostrar la terminal, el monitor y la prueba offline en una toma continua. La decisión de liberación y los riesgos se documentan en SOVEREIGNTY.md. La comprobación local con inferencia simulada cubrió tres casos: consulta a la ficha, ruta fuera de alcance y rechazo de datos de contacto antes de inferencia. El JSONL de la prueba excluyó la dirección de contacto. La comparación antes y después y el caso fallido con su ajuste se incorporarán con evidencia reproducible.

El ensayo del recolector de evidencias con Wi-Fi encendido recuperó LABIA-ADM-01 y mostró el evento JSON de la misma corrida. Las tres inspecciones de sockets realizadas durante la carga no mostraron sockets IP del proceso. La versión preparada para el video continúa inspeccionando hasta que la CLI termina. El ensayo midió 29.14 s de carga y 73.827 s de inferencia. La captura conjunta con Wi-Fi apagado queda pendiente.

En el ensayo del 7 de diciembre a las 16:05, la captura local 02 muestra el icono de Wi-Fi desactivado, parte de los puertos de escucha del equipo y tres inspecciones sin sockets IP visibles para el PID de LabIA. OpenVINO GenAI usó CPU, recuperó LABIA-ADM-01 y mostró el evento de auditoría de la misma corrida. Terminal mostró 15.12 s de carga y 9.785 s de inferencia. La bitácora registró 9,784.6 ms. La captura 03 muestra la cabecera de la misma ejecución: Wi-Fi en0 apagado, cuatro rutas por defecto IPv4 y cuatro IPv6. El conteo de rutas no identifica las interfaces ni prueba conectividad. La evidencia confirma el ensayo con Wi-Fi apagado. La desconexión total requiere identificar las otras interfaces o verificar la conectividad por separado.

La comprobación posterior con `--solo-red` (captura local 04) mostró Wi-Fi `en0` apagado. Todas las rutas por defecto visibles en ambas familias estaban asociadas a `utun0`, `utun1`, `utun2` y `utun3`. La captura no registra una prueba activa de conectividad.

Mitigación verificada con `verificar_mitigacion.py`. Misma entrada en ambas configuraciones. La consulta normal llegó a inferencia en ambos casos. La consulta con correo ficticio pasó de una llamada a cero. La auditoría temporal omitió el correo. Resultado reproducible en `evidencias/05_mitigacion_filtro_contacto.txt`.

## Caso fallido y ajuste de enrutamiento

La misma consulta de revisión y la salida simulada `PROCEDIMIENTO.` se usaron antes y después. Antes se tomó la ruta de fuera de alcance. Después se aceptó la etiqueta con un punto final y se recuperó LABIA-ADM-01. La comprobación adicional confirmó que la etiqueta sin punto sigue funcionando y que una etiqueta con texto adicional sigue derivando. El filtro de contacto conservó sus resultados.

- [Salida antes](evidencias/10_ajuste_ruta_antes.txt)
- [Salida después](evidencias/10_ajuste_ruta_despues.txt)

Para mostrar el resultado actual en Terminal, ejecuta `.venv/bin/python verificar_ajuste_ruta.py después`. Muestra la evidencia archivada para la corrida anterior.
