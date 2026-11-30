"""Inspeção rápida de instâncias/criation code das rooms (uso interno)."""
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def carregar(caminho):
    txt = caminho.read_text(encoding="utf-8")
    txt = re.sub(r",\s*([}\]])", r"\1", txt)
    return json.loads(txt)


def resumo(nome):
    caminho = RAIZ / "rooms" / nome / f"{nome}.yy"
    dados = carregar(caminho)
    print(f"=== {nome} {dados.get('width')}x{dados.get('height')} ===")
    for layer in dados["layers"]:
        insts = layer.get("instances") or []
        if not insts:
            continue
        print(f"-- layer {layer['%Name']} depth {layer.get('depth')}")
        for inst in insts:
            codigo = RAIZ / "rooms" / nome / f"InstanceCreationCode_{inst['%Name']}.gml"
            extra = ""
            if codigo.exists():
                extra = " | " + " ".join(codigo.read_text(encoding="utf-8").split())
            print(f"  {inst['%Name']:14} {inst['objectId']['name']:28} "
                  f"({inst.get('x')},{inst.get('y')}) cc={inst.get('hasCreationCode')}{extra}")
        assets = layer.get("assets") or []
        sprites = [a.get("spriteId", {}).get("name") for a in assets if a.get("spriteId")]
        if sprites:
            from collections import Counter
            print(f"   assets: {dict(Counter(sprites))}")


if __name__ == "__main__":
    import sys
    for n in sys.argv[1:] or ["rm_aldeia_indigena", "rm_conecta_caminho_praia",
                              "rm_praia_oeste", "rm_conecta_caminho_pra_praia"]:
        resumo(n)
