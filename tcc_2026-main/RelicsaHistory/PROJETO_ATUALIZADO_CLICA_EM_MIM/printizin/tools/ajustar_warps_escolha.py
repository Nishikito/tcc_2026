"""Ajusta os warps ligados à escolha do jogador (idempotente).

Rode depois de salvar/fechar o IDE, porque ele reescreve os .yy e pode
descartar instâncias e arquivos de Creation Code que só existem em disco:

    python tools/ajustar_warps_escolha.py

Não apaga nada que já esteja nas salas: só garante os warps abaixo,
marca hasCreationCode e (re)escreve o código de cada um.
"""
from __future__ import annotations

import copy
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def carregar(caminho: Path) -> dict:
    texto = re.sub(r",(\s*[}\]])", r"\1", caminho.read_text(encoding="utf-8"))
    return json.loads(texto)


def salvar(caminho: Path, dados: dict) -> None:
    # O IDE escreve o .yy com quebras entre os itens, mas cada instância
    # ($GMRInstance) numa linha única, sem espaço depois de ':'. json.dumps
    # com indent quebra a instância em várias linhas; sem indent joga o
    # arquivo inteiro numa linha. Reproduzimos o formato do IDE: indentado,
    # com cada bloco de instância colapsado de volta para uma linha.
    texto = json.dumps(dados, ensure_ascii=False, indent=2, separators=(",", ":"))
    padrao = re.compile(
        r'(?m)^([ \t]*)\{\n[ \t]*"\$GMRInstance":"v4",[\s\S]*?^\1\}'
    )
    texto = padrao.sub(lambda m: re.sub(r"\n[ \t]*", "", m.group(0)), texto)
    caminho.write_text(texto + "\n", encoding="utf-8")


def garantir_warp(
    nome_sala: str, iid: str, objeto: str, x: float, y: float, codigo: str,
    *, scale_x: float = 1.0, scale_y: float = 1.0,
) -> None:
    caminho = RAIZ / "rooms" / nome_sala / f"{nome_sala}.yy"
    dados = carregar(caminho)
    camada = next(l for l in dados["layers"] if "$GMRInstanceLayer" in l)
    instancias = camada.setdefault("instances", [])
    alterou = False

    instancia = next((i for i in instancias if i.get("%Name") == iid), None)
    if instancia is None:
        modelo = next((i for i in instancias
                       if i.get("objectId", {}).get("name") in ("obj_warp", "obj_warp1", "obj_warpClick")), None)
        if modelo is None:
            raise RuntimeError(f"sem modelo de warp em {nome_sala}")
        instancia = copy.deepcopy(modelo)
        instancia["%Name"] = iid
        instancia["name"] = iid
        instancias.append(instancia)

    # Qualquer campo pode ter sido revertido pelo IDE (objectId, posição,
    # escala), então sempre gravamos o .yy quando garantimos um warp.
    alterou = True
    instancia["objectId"] = {"name": objeto, "path": f"objects/{objeto}/{objeto}.yy"}
    instancia["x"] = x
    instancia["y"] = y
    instancia["scaleX"] = scale_x
    instancia["scaleY"] = scale_y
    instancia["isDnd"] = False
    instancia.pop("isDnD", None)
    if not instancia.get("hasCreationCode"):
        instancia["hasCreationCode"] = True
        alterou = True

    ordem = dados.setdefault("instanceCreationOrder", [])
    if not any(o.get("name") == iid for o in ordem):
        ordem.append({"name": iid, "path": f"rooms/{nome_sala}/{nome_sala}.yy"})
        alterou = True

    if alterou:
        salvar(caminho, dados)

    destino = caminho.parent / f"InstanceCreationCode_{iid}.gml"
    destino.write_text(codigo.rstrip() + "\n", encoding="utf-8")
    print(f"{nome_sala}: warp {iid} -> {objeto} em ({x}, {y})")


def main() -> None:
    # Entrada da roda pela praia: o Itagibe precisa ser vencido ANTES da
    # escolha, então a roda tem de ser alcançável desde o início.
    garantir_warp(
        "rm_praia_oeste", "inst_F1A00011", "obj_warpClick", 700, 150,
        "// Entrada da roda do Itagibe (antes da escolha)\n"
        "target_x = 388;\ntarget_y = 161;\ntarget_room = rm_roda_itagibe;\nfacing = 0;",
    )

    # Saída da roda: de volta ao Alferes, na Praia Oeste, para o reencontro.
    # O IDE apagou este Creation Code; garantir_warp recria o arquivo.
    garantir_warp(
        "rm_roda_itagibe", "inst_R1000005", "obj_warpClick", 394, -15,
        "// Saída da roda: de volta ao Alferes, na Praia Oeste\n"
        "target_x = 400;\ntarget_y = 200;\ntarget_room = rm_praia_oeste;\nfacing = 0;",
        scale_y=16.95,
    )

    # Segundo warp da roda: depois do Itagibe o jogador precisa falar com o
    # paje de novo. obj_warpClick é visível no IDE e mostra o ENTER no jogo.
    garantir_warp(
        "rm_roda_itagibe", "inst_R1000006", "obj_warpClick", 200, 285,
        "// Depois da roda: ouvir o paje na aldeia antes do reencontro\n"
        "target_x = 22;\ntarget_y = 159;\ntarget_room = rm_aldeia_indigena;\nfacing = 0;",
    )

    # Aldeia principal: os dois warps viram obj_warpClick. obj_warp/obj_warp1
    # têm visible=false, por isso o IDE escondia as instâncias e o jogador não
    # via o aviso de ENTER. A entrada da esquerda mantém a máscara esticada.
    garantir_warp(
        "rm_aldeia_indigena", "inst_44975551", "obj_warpClick", -7, 96,
        "// Entrada da aldeia (vinda de rm_caminho_para_oca)\n"
        "target_x = 883;\ntarget_y = 281;\ntarget_room = rm_caminho_para_oca;\nfacing = 0;",
        scale_y=6.1,
    )
    garantir_warp(
        "rm_aldeia_indigena", "inst_43626FAE", "obj_warpClick", 310, 1141,
        "// Caminho depois dos índios, a partir da aldeia\n"
        "target_x = 40;\ntarget_y = 250;\ntarget_room = rm_caminho_dps_dus_indiu;\nfacing = 0;",
    )

    # A vila esvaziada usa os mesmos tipos de warp e o mesmo caminho.
    garantir_warp(
        "rm_aldeia_indigena_vazia", "inst_44975551", "obj_warpClick", -7, 96,
        "// Entrada da vila vazia (vinda de rm_caminho_para_oca)\n"
        "target_x = 883;\ntarget_y = 281;\ntarget_room = rm_caminho_para_oca;\nfacing = 0;",
        scale_y=6.1,
    )
    # O IDE reescreveu a vila vazia e trocou o ID deste warp (antigo
    # inst_74E7AD7B) por inst_793EB18F. Usamos o ID atual para não criar um
    # warp duplicado; a máscara esticada (scaleX) também é preservada.
    garantir_warp(
        "rm_aldeia_indigena_vazia", "inst_793EB18F", "obj_warpClick", 226, 1145,
        "// Depois da entrega, a aldeia vazia abre o caminho da caravela\n"
        "target_x = 40;\ntarget_y = 250;\ntarget_room = rm_caminho_dps_dus_indiu;\nfacing = 0;",
        scale_x=13.8,
    )

    # Fecha o ciclo do caminho: a extremidade direita também estava sem código.
    garantir_warp(
        "rm_caminho_dps_dus_indiu", "inst_2AD805E1", "obj_warp", 1493, 218,
        "// Fim do caminho: volta à Praia Oeste\n"
        "target_x = 773;\ntarget_y = 228;\ntarget_room = rm_praia_oeste;\nfacing = 0;",
    )


if __name__ == "__main__":
    main()
