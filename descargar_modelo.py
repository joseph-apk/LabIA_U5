"""Descarga explícita para la preparación. La aplicación no importa este módulo."""
from pathlib import Path

from huggingface_hub import snapshot_download

repo = "OpenVINO/Qwen2.5-1.5B-Instruct-int4-ov"
revision = "4d14c29"
destino = Path(__file__).resolve().parent / "models" / "qwen-int4"

snapshot_download(
    repo_id=repo,
    revision=revision,
    local_dir=destino,
    allow_patterns=["*.json", "*.xml", "openvino_*.bin", "*.txt", "README.md"],
)
print(f"Modelo local: {destino}")
