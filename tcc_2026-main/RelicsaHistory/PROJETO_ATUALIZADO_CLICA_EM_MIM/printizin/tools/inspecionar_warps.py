"""Mapa de warps por sala (uso interno)."""
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def carregar(caminho: Path) -> dict:
    return json.loads(re.sub(r",\s*([}\]])", r"\1", caminho.read_text(encoding="utf-8")))


for arquivo in sorted((RAIZ / "rooms").glob("*/*.yy")):
    dados = carregar(arquivo)
    insts = [i for camada in dados["layers"] for i in (camada.get("instances") or [])]
    warps = [i for i in insts if "warp" in i["objectId"]["name"].lower()]
    if not warps:
        continue
    print("===", arquivo.parent.name)
    for w in warps:
        código = arquivo.parent / f"InstanceCreationCode_{w['%Name']}.gml"
        texto = " ".join(código.read_text(encoding="utf-8").split()) if código.exists() else "<SEM CC>"
        print(" ", w["%Name"], w["objectId"]["name"], (w.get("x"), w.get("y")), "|", texto)
