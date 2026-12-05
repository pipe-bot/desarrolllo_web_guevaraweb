import csv
import sys
import xml.etree.ElementTree as ET


def estado_de(caso):
    if caso.find("failure") is not None or caso.find("error") is not None:
        return "FALLÓ"
    if caso.find("skipped") is not None:
        return "OMITIDA"
    return "PASÓ"


def main():
    origen = sys.argv[1] if len(sys.argv) > 1 else "resultados.xml"
    destino = sys.argv[2] if len(sys.argv) > 2 else "informe_pruebas.csv"

    filas = []
    for caso in ET.parse(origen).iter("testcase"):
        filas.append([
            caso.get("classname", "").replace(".", "/") + ".py",
            caso.get("name", ""),
            estado_de(caso),
            f'{float(caso.get("time", 0)):.3f}',
        ])


    with open(destino, "w", newline="", encoding="utf-8-sig") as archivo:
        escritor = csv.writer(archivo, delimiter=";")
        escritor.writerow(["Archivo", "Prueba", "Resultado", "Segundos"])
        escritor.writerows(filas)

    pasaron = sum(1 for fila in filas if fila[2] == "PASÓ")
    print(f"{len(filas)} pruebas, {pasaron} pasaron, {len(filas) - pasaron} no. Archivo: {destino}")


if __name__ == "__main__":
    main()
