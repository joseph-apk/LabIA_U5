"""Exporta desde un IR FP16 descargado y guarda las dos versiones para el ensayo."""
from pathlib import Path
import os
import shutil

os.environ["OPENVINO_TELEMETRY_OPTOUT"] = "1"
import nncf
import openvino as ov

modelos = Path(__file__).resolve().parent / "models"
origen = modelos / "qwen-fp16-origen"
for nombre in ("fp16", "int4"):
    destino = modelos / f"qwen-{nombre}-export"
    destino.mkdir(parents=True, exist_ok=True)
    for archivo in origen.iterdir():
        if archivo.is_file() and archivo.name not in {"openvino_model.xml", "openvino_model.bin"}:
            shutil.copy2(archivo, destino / archivo.name)
    modelo = ov.Core().read_model(origen / "openvino_model.xml")
    if nombre == "int4":
        modelo = nncf.compress_weights(modelo, mode=nncf.CompressWeightsMode.INT4_SYM,
                                       group_size=128, ratio=1.0)
    ov.save_model(modelo, destino / "openvino_model.xml", compress_to_fp16=False)
    print(f"{nombre}: {(destino / 'openvino_model.bin').stat().st_size} bytes", flush=True)
