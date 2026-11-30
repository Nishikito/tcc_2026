"""Registra a fase da aldeia/roda e constrói as rooms novas (idempotente).

Rode por ÚLTIMO, depois de salvar/fechar o IDE (que pode descartar recursos
novos ao reescrever o .yyp):

    python tools/registrar_nova_fase.py

Nada é duplicado se o script rodar mais de uma vez.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
YYP = RAIZ / "printizin2meajuda_corrigido.yyp"
ORDER = RAIZ / "printizin2meajuda_corrigido.resource_order"


def linhas(caminho: Path) -> list[str]:
    return caminho.read_text(encoding="utf-8").splitlines(keepends=True)


def eol_de(amostra: str) -> str:
    return "\r\n" if amostra.endswith("\r\n") else "\n"


def inserir_apos(alvo: list[str], ancora: str, novas: list[str], todas: bool = False) -> int:
    """Insere depois da linha que contém `ancora`. Retorna quantas inserções fez."""
    feitos = 0
    idx = 0
    while idx < len(alvo):
        if ancora in alvo[idx]:
            eol = eol_de(alvo[idx])
            bloco = [t.rstrip("\r\n") + eol for t in novas]
            alvo[idx + 1: idx + 1] = bloco
            idx += 1 + len(bloco)
            feitos += 1
            if not todas:
                break
        else:
            idx += 1
    if feitos == 0:
        raise RuntimeError(f"âncora não encontrada: {ancora}")
    return feitos


def salvar_linhas(caminho: Path, conteudo: list[str]) -> None:
    caminho.write_text("".join(conteudo), encoding="utf-8", newline="")


# ── REGISTRO NO PROJETO ──────────────────────────────────────────────

SCRIPTS = [
    "effect_fruta_maracuja", "effect_fruta_caju", "effect_fruta_cacau",
    "effect_fruta_cupuacu", "effect_fruta_abacaxi",
    "scr_dialogo_indigena_paje", "scr_dialogo_indigena_cacadora",
    "scr_dialogo_indigena_crianca", "scr_dialogo_indigena_guardi",
    "scr_dialogo_alferes", "scr_dialogo_roda",
]
OBJECTS = ["ObjMonsterMoncoes", "obj_roda_visual"]
ROOMS = ["rm_aldeia_indigena_vazia", "rm_roda_itagibe"]


def caminho_recurso(tipo: str, nome: str) -> str:
    return f"{tipo}/{nome}/{nome}.yy"


def registrar_yyp() -> None:
    texto = YYP.read_text(encoding="utf-8")
    faltando = [n for n in SCRIPTS + OBJECTS + ROOMS if f'"name":"{n}"' not in texto]
    if not faltando:
        print(".yyp: recursos da fase já registrados")
        return
    alvo = linhas(YYP)
    recursos: list[str] = []
    for nome in SCRIPTS:
        recursos.append(f'    {{"id":{{"name":"{nome}","path":"{caminho_recurso("scripts", nome)}",}},}},')
    for nome in OBJECTS:
        recursos.append(f'    {{"id":{{"name":"{nome}","path":"{caminho_recurso("objects", nome)}",}},}},')
    for nome in ROOMS:
        recursos.append(f'    {{"id":{{"name":"{nome}","path":"{caminho_recurso("rooms", nome)}",}},}},')
    inserir_apos(alvo, '"name":"scr_dialogo_item"', recursos)
    ordem = [
        f'    {{"roomId":{{"name":"{nome}","path":"{caminho_recurso("rooms", nome)}",}},}},'
        for nome in ROOMS
    ]
    inserir_apos(alvo, '"roomId":{"name":"rm_praia_oeste"', ordem)
    salvar_linhas(YYP, alvo)
    print(f".yyp: {len(recursos)} recursos + {len(ordem)} rooms inseridos")


def registrar_resource_order() -> None:
    texto = ORDER.read_text(encoding="utf-8")
    nomes = SCRIPTS + OBJECTS
    if not any(f'"name":"{n}"' in texto for n in nomes) and all(f'"name":"{n}"' in texto for n in nomes):
        return
    faltando = [n for n in nomes if f'"name":"{n}"' not in texto]
    if not faltando:
        print(".resource_order: entradas da fase já presentes")
        return
    alvo = linhas(ORDER)
    entradas: list[str] = []
    for nome in SCRIPTS:
        entradas.append(f'    {{"name":"{nome}","order":1,"path":"{caminho_recurso("scripts", nome)}",}},')
    for nome in OBJECTS:
        entradas.append(f'    {{"name":"{nome}","order":1,"path":"{caminho_recurso("objects", nome)}",}},')
    inserir_apos(alvo, '"name":"scr_dialogo_paje"', entradas)
    salvar_linhas(ORDER, alvo)
    print(f".resource_order: {len(entradas)} entradas inseridas")


# ── HELPER DE INSTÂNCIAS EM ROOMS EXISTENTES ─────────────────────────

def instancia_linha(iid: str, objeto: str, x: float, y: float,
                    creation: bool = False, scale_x: float = 1.0,
                    scale_y: float = 1.0) -> str:
    return (
        f'        {{"$GMRInstance":"v4","%Name":"{iid}","colour":4294967295,'
        f'"frozen":false,"hasCreationCode":{str(creation).lower()},"ignore":false,'
        f'"imageIndex":0,"imageSpeed":1.0,"inheritCode":false,'
        f'"inheritedItemId":null,"inheritItemSettings":false,"isDnd":false,'
        f'"name":"{iid}","objectId":{{"name":"{objeto}",'
        f'"path":"objects/{objeto}/{objeto}.yy",}},"properties":[],'
        f'"resourceType":"GMRInstance","resourceVersion":"2.0","rotation":0.0,'
        f'"scaleX":{scale_x},"scaleY":{scale_y},"x":{x},"y":{y},}},'
    )


def adicionar_instancias(nome: str, novo: list[tuple[str, str, float, float, str, bool]]) -> None:
    """`novo`: (id, object, x, y, código de criação, tem código)."""
    caminho = RAIZ / "rooms" / nome / f"{nome}.yy"
    alvo = linhas(caminho)
    texto = "".join(alvo)
    faltando = [item for item in novo if f'"%Name":"{item[0]}"' not in texto]

    if faltando:
        # A linha do room-level "isDnd" vem logo depois do instanceCreationOrder.
        # Só a linha do room-level é exatamente esta; instâncias trazem
        # "isDnd":false no meio da própria linha e não podem servir de âncora.
        idx_ordem = next(i for i, l in enumerate(alvo) if l.strip() == '"isDnd":false,')
        eol = eol_de(alvo[idx_ordem])
        ordem = [f'    {{"name":"{iid}","path":"rooms/{nome}/{nome}.yy",}},'
                 for iid, *_ in faltando]
        alvo[idx_ordem:idx_ordem] = [o.rstrip("\r\n") + eol for o in ordem]

        indices = [i for i, l in enumerate(alvo) if '"$GMRInstance":"v4"' in l]
        if not indices:
            raise RuntimeError(f"sem layer de instâncias em {nome}")
        ultima = indices[-1]
        eol = eol_de(alvo[ultima])
        insts = [instancia_linha(iid, obj, x, y, creation)
                 for iid, obj, x, y, _, creation in faltando]
        alvo[ultima + 1: ultima + 1] = [l.rstrip("\r\n") + eol for l in insts]
        salvar_linhas(caminho, alvo)

    for iid, _, _, _, codigo, creation in novo:
        if not creation:
            continue
        destino = RAIZ / "rooms" / nome / f"InstanceCreationCode_{iid}.gml"
        if not destino.exists():
            destino.write_text(codigo.rstrip() + "\n", encoding="utf-8")


# ── CLONAGEM DAS ROOMS ───────────────────────────────────────────────

def carregar_json(caminho: Path) -> dict:
    texto = re.sub(r",(\s*[}\]])", r"\1", caminho.read_text(encoding="utf-8"))
    return json.loads(texto)


def salvar_json(caminho: Path, dados: dict) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


PESSOAS = {
    "graphic_68AB8C1A", "graphic_613606A5", "graphic_310BDE26", "graphic_688AE759",
    "graphic_2CECBBA2", "graphic_6B4852FA", "graphic_54C50421", "graphic_E8BC8ED",
    "graphic_3921FF44", "graphic_37CF282F", "graphic_46CAE348", "graphic_5D383F68",
}


def criar_vila_vazia() -> None:
    origem = RAIZ / "rooms" / "rm_aldeia_indigena" / "rm_aldeia_indigena.yy"
    dados = carregar_json(origem)
    dados["%Name"] = "rm_aldeia_indigena_vazia"
    dados["name"] = "rm_aldeia_indigena_vazia"
    mantidos: set[str] = set()
    for layer in dados["layers"]:
        if layer.get("assets"):
            layer["assets"] = [a for a in layer["assets"] if a.get("%Name") not in PESSOAS]
        if layer.get("instances"):
            layer["instances"] = [i for i in layer["instances"]
                                  if i.get("objectId", {}).get("name") != "obj_speakblock"]
            mantidos |= {i.get("%Name") for i in layer["instances"]}
    dados["instanceCreationOrder"] = [i for i in dados["instanceCreationOrder"]
                                      if i.get("name") in mantidos]
    destino = RAIZ / "rooms" / "rm_aldeia_indigena_vazia"
    salvar_json(destino / "rm_aldeia_indigena_vazia.yy", dados)
    # As instâncias mantidas (warp + frutas) precisam dos seus Creation Code.
    for inst in dados["instanceCreationOrder"]:
        codigo = origem.parent / f"InstanceCreationCode_{inst['name']}.gml"
        if codigo.is_file():
            (destino / codigo.name).write_text(codigo.read_text(encoding="utf-8"), encoding="utf-8")
    print("rm_aldeia_indigena_vazia: criada sem as 12 pessoas")


def criar_roda() -> None:
    origem = RAIZ / "rooms" / "rm_praia_oeste" / "rm_praia_oeste.yy"
    dados = carregar_json(origem)
    dados["%Name"] = "rm_roda_itagibe"
    dados["name"] = "rm_roda_itagibe"

    # Sem o mosaico de praia: o círculo desenhado por código fica legível.
    for layer in dados["layers"]:
        # O valor da chave é "" (falso): teste a PRESENÇA da chave, não o valor.
        if "$GMRTileLayer" in layer or "$GMRTileMapLayer" in layer:
            layer["visible"] = False
        if layer.get("assets"):
            layer["assets"] = [a for a in layer["assets"]
                               if a.get("%Name") != "graphic_ALFERES01"]

    camada = next(l for l in dados["layers"] if "$GMRInstanceLayer" in l)

    def inst(iid: str, objeto: str, x: float, y: float, cc: bool = False) -> dict:
        return {
            "$GMRInstance": "v4", "%Name": iid, "colour": 4294967295, "frozen": False,
            "hasCreationCode": cc, "ignore": False, "imageIndex": 0, "imageSpeed": 1.0,
            "inheritCode": False, "inheritedItemId": None, "inheritItemSettings": False,
            "isDnd": False, "name": iid,
            "objectId": {"name": objeto, "path": f"objects/{objeto}/{objeto}.yy"},
            "properties": [], "resourceType": "GMRInstance", "resourceVersion": "2.0",
            "rotation": 0.0, "scaleX": 1.0, "scaleY": 1.0, "x": x, "y": y,
        }

    novos = [
        inst("inst_R1000001", "obj_roda_visual", 400.0, 300.0),
        inst("inst_R1000002", "ObjMonsterItagibe", 300.0, 300.0),
        inst("inst_R1000003", "ObjMonsterMoncoes", 500.0, 300.0),
        inst("inst_R1000004", "obj_speakblock", 400.0, 420.0, True),
        inst("inst_R1000005", "obj_warpClick", 400.0, 70.0, True),
        inst("inst_R1000006", "obj_warp", 200.0, 285.0, True),
    ]
    camada["instances"] = novos
    dados["instanceCreationOrder"] = [{"name": n["%Name"], "path": "rooms/rm_roda_itagibe/rm_roda_itagibe.yy"}
                                      for n in novos]
    salvar_json(RAIZ / "rooms" / "rm_roda_itagibe" / "rm_roda_itagibe.yy", dados)

    base = RAIZ / "rooms" / "rm_roda_itagibe"
    (base / "InstanceCreationCode_inst_R1000004.gml").write_text(
        'text_id = "roda_aviso";\n', encoding="utf-8")
    (base / "InstanceCreationCode_inst_R1000005.gml").write_text(
        "// Saída da roda: de volta ao Alferes, na Praia Oeste\n"
        "target_x = 400;\ntarget_y = 200;\ntarget_room = rm_praia_oeste;\nfacing = 0;\n",
        encoding="utf-8")
    (base / "InstanceCreationCode_inst_R1000006.gml").write_text(
        "// Depois da roda: ouvir o paje na aldeia antes do reencontro\n"
        "target_x = 22;\ntarget_y = 159;\ntarget_room = rm_aldeia_indigena;\nfacing = 0;\n",
        encoding="utf-8")
    print("rm_roda_itagibe: criada com Itagibe + Monstro das Monções")


# ── INSTÂNCIAS NAS ROOMS EXISTENTES ──────────────────────────────────

def popular_aldeia() -> None:
    novo = [
        ("inst_A1000001", "obj_speakblock", 628, 235, 'text_id = "ind_paje_frutas";', True),
        ("inst_A1000002", "obj_speakblock", 716, 229, 'text_id = "ind_cacadora_frutas";', True),
        ("inst_A1000003", "obj_speakblock", 926, 323, 'text_id = "ind_crianca_frutas";', True),
        ("inst_A1000004", "obj_speakblock", 765, 402, 'text_id = "ind_guardi_dilema";', True),
        ("inst_A1000011", "obj_item_coletavel", 500, 400,
         'text_id = "item_fruta_maracuja";\nitem_uid = "fruta_aldeia_maracuja_1";\nsprite_index = spr_maracuja;', True),
        ("inst_A1000012", "obj_item_coletavel", 560, 560,
         'text_id = "item_fruta_caju";\nitem_uid = "fruta_aldeia_caju_1";\nsprite_index = spr_caju;', True),
        ("inst_A1000013", "obj_item_coletavel", 680, 700,
         'text_id = "item_fruta_cacau";\nitem_uid = "fruta_aldeia_cacau_1";\nsprite_index = spr_cacau;', True),
        ("inst_A1000014", "obj_item_coletavel", 900, 800,
         'text_id = "item_fruta_cupuacu";\nitem_uid = "fruta_aldeia_cupuacu_1";\nsprite_index = spr_cupuacu_eu_acho;', True),
        ("inst_A1000015", "obj_item_coletavel", 1050, 500,
         'text_id = "item_fruta_abacaxi";\nitem_uid = "fruta_aldeia_abacaxi_1";\nsprite_index = spr_abacaxi;', True),
    ]
    adicionar_instancias("rm_aldeia_indigena", novo)
    print("rm_aldeia_indigena: 4 indígenas + 5 frutas inseridos")


def popular_praia() -> None:
    alvo = linhas(RAIZ / "rooms" / "rm_praia_oeste" / "rm_praia_oeste.yy")
    texto = "".join(alvo)
    if '"name":"graphic_ALFERES01"' not in texto:
        linha = (
            '        {"$GMRSpriteGraphic":"v1","%Name":"graphic_ALFERES01",'
            '"animationSpeed":1.0,"colour":4294967295,"frozen":false,'
            '"headPosition":0.0,"ignore":false,"inheritedItemId":null,'
            '"inheritItemSettings":false,"name":"graphic_ALFERES01",'
            '"resourceType":"GMRSpriteGraphic","resourceVersion":"2.0",'
            '"rotation":0.0,"scaleX":1.0,"scaleY":1.0,'
            '"spriteId":{"name":"spr_colonizador1",'
            '"path":"sprites/spr_colonizador1/spr_colonizador1.yy",},'
            '"x":400.0,"y":180.0,},'
        )
        inserir_apos(alvo, '"name":"graphic_PALM04"', [linha])
        salvar_linhas(RAIZ / "rooms" / "rm_praia_oeste" / "rm_praia_oeste.yy", alvo)

    novo = [
        ("inst_F1A00010", "obj_speakblock", 400, 200, 'text_id = "alferes_missao";', True),
        ("inst_F1A00011", "obj_warpClick", 700, 150,
         "// Entrada da roda do Itagibe\n"
         "target_x = 400;\ntarget_y = 210;\ntarget_room = rm_roda_itagibe;\nfacing = 0;", True),
    ]
    adicionar_instancias("rm_praia_oeste", novo)
    print("rm_praia_oeste: Alferes + entrada da roda inseridos")


def main() -> None:
    registrar_yyp()
    registrar_resource_order()
    criar_vila_vazia()
    criar_roda()
    popular_aldeia()
    popular_praia()


if __name__ == "__main__":
    main()
