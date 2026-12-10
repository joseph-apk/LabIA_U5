"""Reproduce el caso límite de una etiqueta válida con puntuación."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import labia


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("etapa", choices=("antes", "después"))
    args = parser.parse_args()
    consulta = "¿Qué datos debo preparar para pedir la revisión de mi montaje?"
    etiqueta_simulada = "PROCEDIMIENTO."

    with TemporaryDirectory(prefix="labia-ruta-") as carpeta:
        labia.LOG = Path(carpeta) / "auditoria.jsonl"
        respuesta, _ = labia.responder(consulta, lambda _: etiqueta_simulada)

    recuperada = respuesta.startswith("LABIA-ADM-01")
    print(f"Etapa: {args.etapa}")
    print(f"Consulta: {consulta}")
    print(f"Salida simulada del modelo: {etiqueta_simulada}")
    print(f"Respuesta: {respuesta}")
    print(f"¿Recuperó LABIA-ADM-01?: {'sí' if recuperada else 'no'}")
    if recuperada != (args.etapa == "después"):
        raise SystemExit("El resultado difiere del esperado para esta etapa.")


if __name__ == "__main__":
    main()
