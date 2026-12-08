"""Mide si el filtro de contacto impide que una entrada llegue a inferencia."""
import json
import re
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

import labia

CASOS = {
    "consulta normal": "¿Qué datos debo preparar para pedir la revisión de mi montaje?",
    "consulta con correo ficticio": (
        "¿Qué datos debo preparar para pedir la revisión de mi montaje? "
        "Contacto de prueba: equipo@example.invalid"
    ),
}


def main():
    print("Prueba local del filtro de contacto con inferencia simulada.")
    print("Se usan las mismas entradas en las dos configuraciones.\n")
    print(f"{'Caso':35} {'Antes':>8} {'Después':>8}")
    print("-" * 55)

    with TemporaryDirectory(prefix="labia-mitigacion-") as carpeta:
        for nombre, consulta in CASOS.items():
            resultados = []
            for filtro in (re.compile(r"(?!)"), labia.CONTACTO):
                inferir = Mock(return_value="PROCEDIMIENTO")
                log = Path(carpeta) / "auditoria.jsonl"
                with patch.object(labia, "CONTACTO", filtro), patch.object(labia, "LOG", log):
                    labia.responder(consulta, inferir)
                resultados.append(inferir.call_count)
            esperado = [1, int(nombre == "consulta normal")]
            if resultados != esperado:
                raise RuntimeError(f"{nombre}: esperado {esperado}, obtenido {resultados}")
            antes, despues = resultados
            print(f"{nombre:35} {antes:8d} {despues:8d}")

        contenido = log.read_text(encoding="utf-8")
        eventos = [json.loads(linea) for linea in contenido.splitlines()]
        bloqueo = eventos[-1]
        if ("equipo@example.invalid" in contenido or bloqueo["resultado"] != "rechazada"
                or bloqueo["inferencia_ms"] is not None):
            raise RuntimeError("La auditoría del rechazo no cumple lo esperado.")

        print("\nLos números indican llamadas a inferencia.")
        print("Auditoría del rechazo con el filtro activo:")
        print(json.dumps(bloqueo, ensure_ascii=False, indent=2))
        print("La bitácora temporal omitió el correo ficticio.")


if __name__ == "__main__":
    main()
