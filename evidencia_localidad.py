"""Muestra la red, los sockets y el evento de auditoría de una consulta."""
import argparse
import json
import subprocess
import sys

from labia import LOG, ROOT

CONSULTA = "¿Qué datos debo preparar para pedir la revisión de mi montaje?"


def consultar(comando):
    return subprocess.run(comando, capture_output=True, text=True, check=False)


def mostrar_red():
    interfaces = consultar(["/usr/sbin/networksetup", "-listallhardwareports"])
    wifi = None
    for bloque in interfaces.stdout.split("\n\n"):
        lineas = bloque.splitlines()
        if any(linea.strip().endswith(("Wi-Fi", "AirPort")) for linea in lineas):
            wifi = next((linea.split(":", 1)[1].strip() for linea in lineas
                         if linea.startswith("Device:")), None)
            break

    if wifi:
        estado = consultar(["/usr/sbin/networksetup", "-getairportpower", wifi])
        print(f"Wi-Fi: {estado.stdout.strip() or 'estado no disponible'}", flush=True)
    else:
        print("Wi-Fi: interfaz no identificada. Muestra el Centro de control.", flush=True)

    for familia, opcion in (("IPv4", "-inet"), ("IPv6", "-inet6")):
        tabla = consultar(["/usr/sbin/netstat", "-rn", "-f", opcion])
        rutas = [linea for linea in tabla.stdout.splitlines()
                 if linea.split()[:1] == ["default"]]
        detalle = f"{len(rutas)} ruta(s) por defecto" if tabla.returncode == 0 else "consulta fallida"
        encabezado = next((linea.split() for linea in tabla.stdout.splitlines()
                           if linea.split()[:1] == ["Destination"]), [])
        if rutas and "Netif" in encabezado:
            indice = encabezado.index("Netif")
            por_interfaz = sorted({ruta.split()[indice] for ruta in rutas
                                   if len(ruta.split()) > indice})
            detalle += f" | Interfaces: {', '.join(por_interfaz)}"
        print(f"{familia}: {detalle}", flush=True)


def mostrar_sockets(pid):
    consulta = consultar(["/usr/sbin/lsof", "-nP", "-a", "-p", str(pid), "-i"])
    if consulta.stdout.strip():
        print(consulta.stdout.rstrip(), flush=True)
    elif consulta.stderr.strip() or consulta.returncode not in (0, 1):
        print("lsof no pudo comprobar los sockets:", consulta.stderr.strip(), flush=True)
    else:
        print(f"PID {pid}: lsof sin sockets IP visibles en esta inspección.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solo-red", action="store_true",
                        help="Consulta el estado de red sin iniciar el modelo.")
    args = parser.parse_args()
    print("=== Estado de la red ===", flush=True)
    mostrar_red()
    if args.solo_red:
        return 0

    print("\n=== Puertos TCP del equipo en escucha ===", flush=True)
    escucha = consultar(["/usr/sbin/lsof", "-nP", "-iTCP", "-sTCP:LISTEN", "-Fpcn"])
    print(escucha.stdout.rstrip() or escucha.stderr.strip() or
          "Sin puertos TCP visibles en escucha.", flush=True)

    previo = LOG.stat().st_size if LOG.is_file() else 0
    print("\n=== Consulta y sockets de LabIA ===", flush=True)
    with subprocess.Popen(
        [sys.executable, "-u", str(ROOT / "labia.py"), CONSULTA], cwd=ROOT,
    ) as agente:
        intervalo = 2
        while True:
            try:
                codigo = agente.wait(timeout=intervalo)
                break
            except subprocess.TimeoutExpired:
                mostrar_sockets(agente.pid)
                intervalo = 10

    if codigo == 0 and LOG.is_file():
        with LOG.open("rb") as archivo:
            archivo.seek(previo)
            eventos = archivo.read().decode("utf-8").splitlines()
        if eventos:
            print("\n=== Auditoría de esta ejecución (JSON) ===")
            for evento in eventos:
                print(json.dumps(json.loads(evento), ensure_ascii=False, indent=2))
            return 0
    print("La consulta no generó un evento nuevo de auditoría.")
    return codigo or 1


if __name__ == "__main__":
    sys.exit(main())
