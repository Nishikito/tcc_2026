"""Cria e registra as cópias vazias da praia e do caminho (idempotente).

Rode com o IDE fechado, depois de salvar:

    python tools/registrar_salas_vazias_praia.py

São clones de `rm_praia_oeste` e `rm_conecta_caminho_praia` sem o Alferes /
primeiro colonizador (grafico + speakblock) e sem o warp da roda na praia.
Os warps que sobram apontam diretamente para as copias, e `obj_fade` tambem
redireciona qualquer warp antigo depois da vitoria sobre o Monstro das Moncoes.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
YYP = RAIZ / "printizin2meajuda_corrigido.yyp"

SALAS = ("rm_praia_oeste_vazia", "rm_conecta_caminho_praia_vazia")

# Gráficos de pessoas removidos de cada cópia.
PESSOAS = {
    "rm_praia_oeste_vazia": {"graphic_ALFERES01"},
    "rm_conecta_caminho_praia_vazia": {"graphic_45AE7F57"},
}

# Instâncias que não existem no "depois da batalha".
REMOVER = {
    "rm_praia_oeste_vazia": {"inst_F1A00011"},  # warp da roda do Itagibe
    "rm_conecta_caminho_praia_vazia": set(),
}


def linhas(caminho: Path) -> list[str]:
    return caminho.read_text(encoding="utf-8").splitlines(keepends=True)


def eol_de(amostra: str) -> str:
    return "\r\n" if amostra.endswith("\r\n") else "\n"


def inserir_apos(alvo: list[str], ancora: str, novas: list[str]) -> None:
    for idx, linha in enumerate(alvo):
        if ancora in linha:
            eol = eol_de(linha)
            alvo[idx + 1: idx + 1] = [t.rstrip("\r\n") + eol for t in novas]
            return
    raise RuntimeError(f"âncora não encontrada: {ancora}")


def salvar_linhas(caminho: Path, conteudo: list[str]) -> None:
    caminho.write_text("".join(conteudo), encoding="utf-8", newline="")


def carregar(caminho: Path) -> dict:
    texto = re.sub(r",(\s*[}\]])", r"\1", caminho.read_text(encoding="utf-8"))
    return json.loads(texto)


def salvar(caminho: Path, dados: dict) -> None:
    texto = json.dumps(dados, ensure_ascii=False, indent=2, separators=(",", ":"))
    # O IDE grava cada instância ($GMRInstance) numa linha única.
    padrao = re.compile(r'(?m)^([ \t]*)\{\n[ \t]*"\$GMRInstance":"v4",[\s\S]*?^\1\}')
    texto = padrao.sub(lambda m: re.sub(r"\n[ \t]*", "", m.group(0)), texto)
    caminho.write_text(texto + "\n", encoding="utf-8")


def clonar(nome: str, origem_nome: str, codigos_trocados: dict[str, str]) -> None:
    origem = RAIZ / "rooms" / origem_nome / f"{origem_nome}.yy"
    destino = RAIZ / "rooms" / nome
    dados = carregar(origem)
    dados["%Name"] = nome
    dados["name"] = nome

    mantidos: set[str] = set()
    for camada in dados["layers"]:
        if camada.get("assets"):
            camada["assets"] = [a for a in camada["assets"]
                                if a.get("%Name") not in PESSOAS[nome]]
        if camada.get("instances"):
            camada["instances"] = [
                i for i in camada["instances"]
                if i.get("objectId", {}).get("name") != "obj_speakblock"
                and i.get("%Name") not in REMOVER[nome]
            ]
            mantidos |= {i.get("%Name") for i in camada["instances"]}
    dados["instanceCreationOrder"] = [i for i in dados.get("instanceCreationOrder", [])
                                      if i.get("name") in mantidos]
    for i in dados["instanceCreationOrder"]:
        i["path"] = f"rooms/{nome}/{nome}.yy"

    destino.mkdir(parents=True, exist_ok=True)
    salvar(destino / f"{nome}.yy", dados)
    for inst in dados["instanceCreationOrder"]:
        arquivo = origem.parent / f"InstanceCreationCode_{inst['name']}.gml"
        if not arquivo.is_file():
            continue
        codigo = arquivo.read_text(encoding="utf-8")
        codigo = codigos_trocados.get(inst["name"], codigo)
        (destino / arquivo.name).write_text(codigo.rstrip() + "\n", encoding="utf-8")
    print(f"{nome}: clonada de {origem_nome} sem pessoas")


def registrar() -> None:
    texto = YYP.read_text(encoding="utf-8")
    if all(f'"name":"{nome}"' in texto for nome in SALAS):
        print(".yyp: cópias vazias já registradas")
        return
    alvo = linhas(YYP)
    recursos = [
        f'    {{"id":{{"name":"{nome}","path":"rooms/{nome}/{nome}.yy",}},}},'
        for nome in SALAS
    ]
    ordem = [
        f'    {{"roomId":{{"name":"{nome}","path":"rooms/{nome}/{nome}.yy",}},}},'
        for nome in SALAS
    ]
    inserir_apos(alvo, '"name":"rm_praia_oeste"', recursos)
    inserir_apos(alvo, '"roomId":{"name":"rm_praia_oeste"', ordem)
    salvar_linhas(YYP, alvo)
    print(".yyp: cópias vazias registradas")


def main() -> None:
    clonar(
        "rm_praia_oeste_vazia", "rm_praia_oeste",
        {"inst_F1A00005": (
            "// Volta da praia vazia para o caminho vazio\n"
            "target_x = 22;\ntarget_y = 182;\n"
            "target_room = rm_conecta_caminho_praia_vazia;\nfacing = 0;"
        )},
    )
    clonar(
        "rm_conecta_caminho_praia_vazia", "rm_conecta_caminho_praia",
        {"inst_F1B00001": (
            "// Caminho vazio leva de volta à praia vazia\n"
            "target_x = 773;\ntarget_y = 228;\n"
            "target_room = rm_praia_oeste_vazia;\nfacing = 0;"
        )},
    )
    registrar()


if __name__ == "__main__":
    main()
