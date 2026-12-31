"""Comprueba la copia: cada número lleva siempre la misma letra, y al revés. Uso: python3 -I analisis/comprobar.py ."""
import collections, pathlib, sys

raiz = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
renglones = [[p.split("=") for p in l.split()] for l in (raiz / "transcripcion/copia_imagen7.txt").read_text(encoding="utf8").splitlines() if l and l[0] != "#"]
pares = [p for r in renglones for p in r]
letras, numeros, veces = collections.defaultdict(set), collections.defaultdict(set), collections.Counter()
for n, l in pares:
    letras[n].add(l); numeros[l].add(n); veces[l] += 1
print(f"{len(renglones)} renglones, {len(pares)} números, {len(letras)} distintos")
print("números con más de una letra:", sorted(n for n in letras if len(letras[n]) > 1) or "ninguno")
print("letras con más de un número:", sorted(l for l in numeros if len(numeros[l]) > 1) or "ninguna")
for l in sorted(numeros, key=lambda x: x.replace("ñ", "n~")):
    print(f"  {l} = {', '.join(sorted(numeros[l]))}  ({veces[l]})")
for r in renglones:
    print("".join(l for _, l in r))
