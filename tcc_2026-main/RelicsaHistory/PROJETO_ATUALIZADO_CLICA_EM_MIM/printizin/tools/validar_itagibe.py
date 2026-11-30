"""Validações estáticas do rework do Itagibe (rode: python tools/validar_itagibe.py).

Checa:
- todo .yy/.yyp continua sendo JSON válido (aceitando vírgula final);
- todo obj_/spr_/rh_ citado nos .gml tocados existe;
- parênteses e chaves balanceados nos .gml tocados;
- linha do tempo aproximada dos 3 rounds (rastreio manual, sem rodar o jogo).
"""

from __future__ import annotations

import json
import math
import random
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TOCADOS = [
    "objects/obj_rh_battle_player/Create_0.gml",
    "objects/obj_rh_battle_player/Step_0.gml",
    "objects/obj_rh_battle_player/Draw_0.gml",
    "objects/obj_rh_battle_enemy/Create_0.gml",
    "objects/obj_rh_battle_enemy/Draw_0.gml",
    "objects/obj_battle_transition/Create_0.gml",
    "objects/obj_battle_transition/Draw_73.gml",
    "scripts/scr_damage_calculator/scr_damage_calculator.gml",
    "objects/obj_rh_en_itagibe/Create_0.gml",
    "objects/obj_rh_en_guarana/Create_0.gml",
    "objects/obj_rh_en_monstro_das_mocoes/Create_0.gml",
    "objects/obj_rh_atk_lanca_h/Create_0.gml",
    "objects/obj_rh_atk_lanca_h/Step_0.gml",
    "objects/obj_rh_atk_lanca_h/Draw_0.gml",
    "objects/obj_rh_atk_lanca_v/Create_0.gml",
    "objects/obj_rh_atk_lanca_v/Step_0.gml",
    "objects/obj_rh_atk_lanca_v/Draw_0.gml",
    "objects/obj_rh_atk_vaso_itagibe/Create_0.gml",
    "objects/obj_rh_atk_vaso_itagibe/Step_0.gml",
    "objects/obj_rh_atk_vaso_itagibe/Draw_0.gml",
    "objects/obj_rh_atk_bone_arco/Create_0.gml",
    "objects/obj_rh_atk_bone_arco/Step_0.gml",
    "objects/obj_rh_atk_bone_arco/Draw_0.gml",
    "scripts/scr_rh_attacks/scr_rh_attacks.gml",
    "objects/obj_fade_intro/Step_0.gml",
    "scripts/scr_game_text/scr_game_text.gml",
    "scripts/scr_text/scr_text.gml",
    "scripts/scr_visual_novel/scr_visual_novel.gml",
    "scripts/scr_cena_teachers/scr_cena_teachers.gml",
    "objects/obj_save_slots/Create_0.gml",
    "objects/obj_textbox/Draw_0.gml",
    "objects/ObjPlayer/Step_0.gml",
    "objects/ObjPlayer/Other_4.gml",
    "rooms/RoomRefeitorio/InstanceCreationCode_inst_9AA662.gml",
    "scripts/scr_cutscene_actions/scr_cutscene_actions.gml",
    "scripts/scr_cena_mundo/scr_cena_mundo.gml",
    "rooms/rm_corredor_pra_praia/InstanceCreationCode_inst_39ECD459.gml",
    "rooms/rm_corredor_pra_praia/InstanceCreationCode_inst_1B9162E2.gml",
    "objects/obj_settings/Create_0.gml",
    "objects/obj_settings/Step_0.gml",
    "objects/obj_battle_transition/Step_0.gml",
    "objects/obj_rh_battle_controller/Step_0.gml",
    "scripts/scr_save_system/scr_save_system.gml",
    "objects/obj_save_point/Step_0.gml",
    "scripts/scr_party/scr_party.gml",
    "objects/obj_warp/Step_0.gml",
    "objects/obj_warp1/Step_0.gml",
    "objects/obj_warpClick/Step_0.gml",
    "objects/obj_cutscene_trigger/Step_0.gml",
    # Fase da aldeia / escolha do Alferes / roda do Itagibe.
    "scripts/effect_fruta_maracuja/effect_fruta_maracuja.gml",
    "scripts/effect_fruta_caju/effect_fruta_caju.gml",
    "scripts/effect_fruta_cacau/effect_fruta_cacau.gml",
    "scripts/effect_fruta_cupuacu/effect_fruta_cupuacu.gml",
    "scripts/effect_fruta_abacaxi/effect_fruta_abacaxi.gml",
    "scripts/scr_dialogo_item/scr_dialogo_item.gml",
    "scripts/scr_inventory_use/scr_inventory_use.gml",
    "scripts/scr_dialogo_indigena_paje/scr_dialogo_indigena_paje.gml",
    "scripts/scr_dialogo_indigena_cacadora/scr_dialogo_indigena_cacadora.gml",
    "scripts/scr_dialogo_indigena_crianca/scr_dialogo_indigena_crianca.gml",
    "scripts/scr_dialogo_indigena_guardi/scr_dialogo_indigena_guardi.gml",
    "scripts/scr_dialogo_alferes/scr_dialogo_alferes.gml",
    "scripts/scr_dialogo_roda/scr_dialogo_roda.gml",
    "scripts/scr_dialogo_colonizador_primeiro_encontro/scr_dialogo_colonizador_primeiro_encontro.gml",
    "scripts/scr_dialogo_paje/scr_dialogo_paje.gml",
    "objects/obj_fade/Other_7.gml",
    "objects/ObjMonsterMoncoes/Create_0.gml",
    "objects/obj_roda_visual/Create_0.gml",
    "objects/obj_roda_visual/Draw_0.gml",
    "rooms/rm_aldeia_indigena/InstanceCreationCode_inst_A1000001.gml",
    "rooms/rm_aldeia_indigena/InstanceCreationCode_inst_A1000002.gml",
    "rooms/rm_aldeia_indigena/InstanceCreationCode_inst_A1000003.gml",
    "rooms/rm_aldeia_indigena/InstanceCreationCode_inst_A1000004.gml",
    "rooms/rm_aldeia_indigena/InstanceCreationCode_inst_A1000011.gml",
    "rooms/rm_praia_oeste/InstanceCreationCode_inst_F1A00010.gml",
    "rooms/rm_praia_oeste/InstanceCreationCode_inst_F1A00011.gml",
    "rooms/rm_roda_itagibe/InstanceCreationCode_inst_R1000005.gml",
    "rooms/rm_caminho_dps_dus_indiu/InstanceCreationCode_inst_B4FB262.gml",
    "rooms/rm_aldeia_indigena_vazia/InstanceCreationCode_inst_793EB18F.gml",
]


def carregar_json(caminho: Path) -> object:
    texto = caminho.read_text(encoding="utf-8")
    texto = re.sub(r",(\s*[}\]])", r"\1", texto)  # GameMaker aceita vírgula final
    return json.loads(texto)


def validar_json() -> set[str]:
    arquivos = list(RAIZ.glob("**/*.yy")) + list(RAIZ.glob("**/*.yyp"))
    nomes: set[str] = set()
    for arquivo in arquivos:
        dados = carregar_json(arquivo)
        if not isinstance(dados, dict):
            raise RuntimeError(f"JSON inesperado em {arquivo}")
        for chave in ("%Name", "name"):
            valor = dados.get(chave)
            if isinstance(valor, str) and valor:
                nomes.add(valor)
    print(f"[ok] {len(arquivos)} arquivos .yy/.yyp são JSON válidos")

    # JSON válido não basta: o leitor do IDE exige nomes de campo exatos.
    instancias = 0
    for arquivo in RAIZ.glob("rooms/*/*.yy"):
        for linha in arquivo.read_text(encoding="utf-8").splitlines():
            if '"$GMRInstance":"v4"' not in linha:
                continue
            instancias += 1
            if '"isDnD"' in linha or '"isDnd":false' not in linha:
                raise RuntimeError(f"instância com campo isDnd inválido em {arquivo}: {linha[:120]}")
    print(f"[ok] {instancias} instâncias de room usam o campo isDnd do GameMaker")
    return nomes


def validar_camadas_sprites() -> None:
    """O GameMaker 2.3+ exige layers/<frame>/<layer>.png além do PNG na raiz."""
    faltando: list[str] = []
    for yy in RAIZ.glob("sprites/*/*.yy"):
        dados = carregar_json(yy)
        if not isinstance(dados, dict):
            continue
        layers = [camada.get("%Name") for camada in dados.get("layers", [])]
        for frame in dados.get("frames", []):
            nome_frame = frame.get("%Name")
            for nome_layer in layers:
                if not nome_frame or not nome_layer:
                    continue
                alvo = yy.parent / "layers" / nome_frame / f"{nome_layer}.png"
                if not alvo.is_file():
                    faltando.append(str(alvo.relative_to(RAIZ)))
    if faltando:
        raise RuntimeError("PNG de camada faltando: " + ", ".join(faltando))
    print("[ok] todos os sprites têm o PNG em layers/<frame>/<layer>.png")


def codigo_sem_comentarios(texto: str) -> str:
    # Remove comentários e strings para contar colchetes sem falsos positivos.
    texto = re.sub(r"/\*.*?\*/", "", texto, flags=re.S)
    texto = re.sub(r"//[^\r\n]*", "", texto)
    texto = re.sub(r'"(?:\\.|[^"\\])*"', '""', texto)
    texto = re.sub(r"'(?:\\.|[^'\\])*'", "''", texto)
    return texto


def validar_balanceamento() -> None:
    for rel in TOCADOS:
        codigo = codigo_sem_comentarios((RAIZ / rel).read_text(encoding="utf-8"))
        pares = {")": "(", "]": "[", "}": "{"}
        pilha: list[str] = []
        for pos, ch in enumerate(codigo):
            if ch in "([{":
                pilha.append(ch)
            elif ch in ")]}":
                if not pilha or pilha.pop() != pares[ch]:
                    raise RuntimeError(f"Desbalanceado em {rel} perto do caractere {pos}")
        if pilha:
            raise RuntimeError(f"Colchetes abertos em {rel}: {pilha}")
    print(f"[ok] {len(TOCADOS)} arquivos .gml com parênteses/chaves balanceados")


def validar_nomes(nomes_recursos: set[str]) -> None:
    funcoes: set[str] = set()
    for arquivo in RAIZ.glob("**/*.gml"):
        funcoes.update(re.findall(r"\bfunction\s+(\w+)", arquivo.read_text(encoding="utf-8")))

    usados: set[str] = set()
    for rel in TOCADOS:
        codigo = codigo_sem_comentarios((RAIZ / rel).read_text(encoding="utf-8"))
        usados.update(re.findall(r"\b(?:obj|spr|scr)_[A-Za-z0-9_]+\b", codigo))
        usados.update(re.findall(r"\brh_[a-z][A-Za-z0-9_]*\b", codigo))

    # spr_hit/spr_defeated são variáveis de instância que guardam sprites, não nomes de asset;
    # rh_clip_surf* são globais da surface de recorte, também não são assets.
    variaveis_ok = {"spr_hit", "spr_defeated",
                    "rh_clip_surf", "rh_clip_surf_w", "rh_clip_surf_h"}
    faltando = sorted(u for u in usados
                      if u not in nomes_recursos and u not in funcoes and u not in variaveis_ok)
    if faltando:
        raise RuntimeError("Nomes usados que não existem: " + ", ".join(faltando))
    print(f"[ok] {len(usados)} nomes obj_/spr_/rh_ citados existem (funções: {len(funcoes)})")


def validar_fundo_batalha() -> None:
    """Confere se o fundo da rm_rh_battle é o sprite em mosaico, atrás de tudo."""
    sala = RAIZ / "rooms/rm_rh_battle/rm_rh_battle.yy"
    dados = carregar_json(sala)
    if not isinstance(dados, dict):
        raise RuntimeError(f"JSON inesperado em {sala}")

    fundos = [camada for camada in dados.get("layers", [])
              if camada.get("resourceType") == "GMRBackgroundLayer"]
    if len(fundos) != 1:
        raise RuntimeError(f"rm_rh_battle deve ter 1 Background layer, achei {len(fundos)}")
    fundo = fundos[0]

    sprite = fundo.get("spriteId") or {}
    if sprite.get("name") != "spr_fundo_batalha":
        raise RuntimeError("o Background da rm_rh_battle não usa spr_fundo_batalha")

    # Background do GameMaker não desenha sprite com nine-slice ligado.
    arquivo_sprite = RAIZ / "sprites/spr_fundo_batalha/spr_fundo_batalha.yy"
    dados_sprite = carregar_json(arquivo_sprite)
    nove_fatias = (dados_sprite.get("nineSlice") or {}) if isinstance(dados_sprite, dict) else {}
    if nove_fatias.get("enabled"):
        raise RuntimeError("spr_fundo_batalha não pode ter nine-slice habilitado")

    if not fundo.get("htiled") or not fundo.get("vtiled"):
        raise RuntimeError("o fundo precisa repetir nos dois eixos (htiled/vtiled)")
    if fundo.get("stretch"):
        raise RuntimeError("stretch deve ficar false para o sprite repetir em 16x16")
    if fundo.get("colour") != 4294967295:
        raise RuntimeError("a cor do fundo precisa ser branca para não tingir o sprite")

    # Nenhum graphic antigo escalado pode sobrar na frente do Background.
    escalados = []
    for camada in dados.get("layers", []):
        for graphic in camada.get("assets", []):
            ref = graphic.get("spriteId") or {}
            if ref.get("name") == "spr_fundo_batalha":
                escalados.append(graphic)
    if escalados:
        raise RuntimeError("ainda existe sprite graphic de spr_fundo_batalha na room")

    profundidade_fundo = fundo["depth"]
    outros = [camada["depth"] for camada in dados.get("layers", [])
              if camada is not fundo and "depth" in camada]
    if outros and profundidade_fundo <= max(outros):
        raise RuntimeError("o Background precisa ter o maior depth (desenhar atrás)")

    print("[ok] rm_rh_battle: spr_fundo_batalha repetido nos dois eixos, sem graphic escalado")


def validar_projeteis() -> None:
    """Os tiros precisam ficar na frente do fundo preto da Battle Box."""
    ataques = (RAIZ / "scripts/scr_rh_attacks/scr_rh_attacks.gml").read_text(encoding="utf-8")
    macro = re.search(r"#macro\s+RH_BULLET_DEPTH\s+(-?\d+)", ataques)
    if not macro:
        raise RuntimeError("falta o macro RH_BULLET_DEPTH")
    profundidade = int(macro.group(1))
    if "_inst.depth = RH_BULLET_DEPTH" not in ataques:
        raise RuntimeError("rh_spawn_attack não sobe os tiros quando a layer Bullets falta")

    # Não exigir depth da layer no .yy: o IDE pode reescrever o arquivo e voltar
    # para 200. O que garante o desenho é o ajuste por instância em rh_spawn_attack().
    alarme = (RAIZ / "objects/obj_rh_battle_enemy/Alarm_0.gml").read_text(encoding="utf-8")
    if 'instance_create_layer(x, y, "Bullets", obj_rh_battle_bullet)' in alarme:
        raise RuntimeError("a bala antiga ainda é criada direto na layer Bullets (depth 200)")

    print(f"[ok] projéteis em RH_BULLET_DEPTH ({profundidade}): na frente da caixa, atrás do coração")


def validar_battle_box() -> None:
    """O interior da Battle Box precisa ser preto opaco, não transparente."""
    try:
        from PIL import Image
    except ImportError:
        print("[aviso] Pillow ausente; checagem visual da Battle Box ignorada")
        return

    base = RAIZ / "sprites/spr_rh_battle_box"
    arquivos = [
        base / "1e940437-57b5-40d7-94b6-a982a4f37de1.png",
        base / "layers/1e940437-57b5-40d7-94b6-a982a4f37de1"
               "/60bbe9af-4de3-42fe-841d-a3ca2e2a3f61.png",
    ]
    for arquivo in arquivos:
        imagem = Image.open(arquivo).convert("RGBA")
        centro = imagem.getpixel((imagem.width // 2, imagem.height // 2))
        if centro != (0, 0, 0, 255):
            raise RuntimeError(
                f"interior da Battle Box não é preto opaco em {arquivo.name}: {centro}")
    print("[ok] Battle Box: interior preto opaco nos 2 PNGs do sprite")


def validar_dialogos() -> None:
    """Diálogos de visual novel: fades, coordenadas, falas e retratos.

    Tudo vive em recursos JÁ registrados no .yyp: o IDE reescreve o projeto ao
    salvar e descarta scripts/instâncias novos criados fora dele (foi exatamente
    o que causou a caixa preta na primeira tentativa).
    """
    yyp = (RAIZ / "printizin2meajuda_corrigido.yyp").read_text(encoding="utf-8")
    for nome in ("scr_game_text", "scr_text", "ObjPlayer", "obj_speakblock",
                 "obj_fade_intro"):
        if f'"name":"{nome}"' not in yyp:
            raise RuntimeError(f"{nome} não está registrado no .yyp")

    dialogo = (RAIZ / "scripts/scr_game_text/scr_game_text.gml").read_text(encoding="utf-8")

    # Cada fala esperada: (texto, retrato). None = sem retrato (Bobalhao).
    falas = [
        ("historia_acordar",
         "Nossa... Eu dormi pra caramba... Já até deu o horário do almoço...",
         "talai-preocupado"),
        ("historia_corredor",
         "Onde será que o René deve estar? Vou ver com alguém da nossa sala.",
         "talai-pensando"),
        ("historia_bobalhao", "E aí mano, tudo bem?", "talai-falando"),
        ("historia_bobalhao", "Opa, tô bem.", None),
        ("historia_bobalhao", "Cê viu pra onde o René foi por acaso?", "talai-falando"),
        ("historia_bobalhao", "Acho que ele foi pra sala do professor de matemática.", None),
        ("historia_bobalhao", "Ah, valeu", "talai-sorrindo"),
    ]
    for caso, texto, retrato in falas:
        chamada = f'scr_text("{texto}"' + (f', "{retrato}");' if retrato else ");")
        if chamada not in dialogo:
            raise RuntimeError(f"falta a fala {caso}: {chamada}")
    for caso in ("historia_acordar", "historia_corredor", "historia_bobalhao"):
        if f'case "{caso}":' not in dialogo:
            raise RuntimeError(f"scr_game_text não trata {caso}")

    # RoomClass1_1: o diálogo dispara no Step do fade, não num trigger de posição.
    fade = (RAIZ / "objects/obj_fade_intro/Step_0.gml").read_text(encoding="utf-8")
    if 'create_textbox("historia_acordar")' not in fade or "room == RoomClass1_1" not in fade:
        raise RuntimeError("o fade de abertura não dispara a fala do historia_acordar")

    # Corredor: checagem no Step do player, que é persistente e já existe no .yyp.
    jogador = (RAIZ / "objects/ObjPlayer/Step_0.gml").read_text(encoding="utf-8")
    for trecho in ("room == RoomSalasCorredor",
                   "point_in_rectangle(x, y, 390, 95, 470, 365)",
                   'create_textbox("historia_corredor")',
                   "global.historia_corredor_done"):
        if trecho not in jogador:
            raise RuntimeError(f"o Step do player perdeu o gatilho do corredor: {trecho}")

    # Refeitorio: o obj_speakblock existente é reposicionado pelo creation code.
    refeitorio = carregar_json(RAIZ / "rooms/RoomRefeitorio/RoomRefeitorio.yy")
    blocos = [i for camada in refeitorio.get("layers", [])
              for i in camada.get("instances", [])
              if i.get("objectId", {}).get("name") == "obj_speakblock"]
    alvo = [i for i in blocos if i.get("%Name") == "inst_9AA662"]
    if len(alvo) != 1 or not alvo[0].get("hasCreationCode"):
        raise RuntimeError("o speakblock do refeitório não está disponível para falar")
    codigo = (RAIZ / "rooms/RoomRefeitorio/InstanceCreationCode_inst_9AA662.gml").read_text(encoding="utf-8")
    for trecho in ("x = 357;", "y = 120;", 'text_id = "historia_bobalhao";',
                   "image_xscale = 1;"):
        if trecho not in codigo:
            raise RuntimeError(f"o speakblock do Bobalhao perdeu: {trecho}")
    # O visual do NPC já existe na room; o speakblock é invisível e só interage.
    graphics = [g for camada in refeitorio.get("layers", [])
                for g in camada.get("assets", [])
                if g.get("spriteId", {}).get("name") == "SprBobalhao"]
    if not graphics:
        raise RuntimeError("a RoomRefeitorio não tem o graphic de SprBobalhao")
    falar = (RAIZ / "objects/obj_speakblock/Step_0.gml").read_text(encoding="utf-8")
    if "keyboard_check_pressed(vk_enter)" not in falar:
        raise RuntimeError("o speakblock não abre a fala com ENTER")

    # RoomTeachers já usava exatamente os dois retratos pedidos na queda.
    teachers = (RAIZ / "scripts/scr_dialogo_teachers/scr_dialogo_teachers.gml").read_text(encoding="utf-8")
    for retrato in ("talai-pensando", "talai-surpreso"):
        if f'"{retrato}"' not in teachers:
            raise RuntimeError(f"a cutscene da RoomTeachers perdeu o retrato {retrato}")

    print("[ok] diálogos: fade em RoomClass1_1, (424,195) corredor, "
          "(357,120) Bobalhao e retratos da RoomTeachers")


def validar_companion() -> None:
    """Rasiel: usa obj_speakblock (já registrado), rastro do scr_party e ENTER."""
    yyp = (RAIZ / "printizin2meajuda_corrigido.yyp").read_text(encoding="utf-8")
    for nome in ("obj_speakblock", "spr_companionB", "spr_companionC",
                 "spr_companionD", "spr_companionE"):
        if f'"name":"{nome}"' not in yyp:
            raise RuntimeError(f"{nome} não está registrado no .yyp")
    # Não pode haver dependência de objeto novo: o IDE removeu o registro anterior.
    if '"name":"obj_companion_rasiel"' in yyp or (RAIZ / "objects/obj_companion_rasiel").exists():
        raise RuntimeError("o companion ainda depende de um objeto novo; use obj_speakblock")

    party = (RAIZ / "scripts/scr_party/scr_party.gml").read_text(encoding="utf-8")
    for trecho in ("PARTY_FOLLOW_DELAY", "follow_trail", "global.cutscene_active"):
        if trecho not in party:
            raise RuntimeError("o scr_party perdeu a lógica de seguir/pausar")

    # O spawn foi centralizado no scr_party: o Room Start E o retorno de batalha chamam
    # a mesma função (o player recriado no meio da sala não dispara Room Start).
    if "function companion_ensure_spawn()" not in party:
        raise RuntimeError("scr_party não tem companion_ensure_spawn()")
    for trecho in ("room == rm_inicio", "room_is_story_world(room)",
                   "instance_create_depth(_px - 24, _py, -ObjPlayer.bbox_bottom, obj_speakblock)",
                   "instance_destroy(global.companion_inst)",
                   "text_id = \"rasiel_conversa\";",
                   "sprite_index = spr_companionB", "sprite[UP]      = spr_companionC",
                   "sprite[RIGHT]   = spr_companionD", "sprite[LEFT]    = spr_companionE",
                   "follow_trail    = []", "is_following    = false"):
        if trecho not in party:
            raise RuntimeError(f"spawn do companion perdeu: {trecho}")

    inicio = (RAIZ / "objects/ObjPlayer/Other_4.gml").read_text(encoding="utf-8")
    if "companion_ensure_spawn();" not in inicio or "talai_apply_form();" not in inicio:
        raise RuntimeError("o Room Start do player não chama o spawn do companion")
    step = (RAIZ / "objects/obj_settings/Step_0.gml").read_text(encoding="utf-8")
    if "companion_ensure_spawn();" not in step:
        raise RuntimeError("o retorno de batalha não recria o companion")

    passo = (RAIZ / "objects/ObjPlayer/Step_0.gml").read_text(encoding="utf-8")
    for trecho in ("variable_global_exists(\"companion_inst\")",
                   "instance_exists(global.companion_inst)",
                   "with (global.companion_inst)", "party_follower_step();",
                   "depth = -bbox_bottom;",
                   "if (!instance_exists(obj_battle_transition)) depth = -bbox_bottom;"):
        if trecho not in passo:
            raise RuntimeError(f"o Step do player não move o companion: {trecho}")
    # Player e companion precisam usar a MESMA regra de profundidade, senão o
    # companion desenha sempre por cima (player estava na depth fixa 0).
    if passo.count("depth = -bbox_bottom;") < 2:
        raise RuntimeError("a depth dinâmica do player/companion está incompleta")

    falar = (RAIZ / "objects/obj_speakblock/Step_0.gml").read_text(encoding="utf-8")
    for trecho in ("place_meeting(x,y,ObjPlayer)", "keyboard_check_pressed(vk_enter)",
                   "create_textbox(_alvo)"):
        if trecho not in falar:
            raise RuntimeError(f"o speakblock não dá o ENTER ao companion: {trecho}")
    dialogo = (RAIZ / "scripts/scr_game_text/scr_game_text.gml").read_text(encoding="utf-8")
    if 'case "rasiel_conversa":' not in dialogo or '"rasiel-falando"' not in dialogo:
        raise RuntimeError("a fala do companion não usa o retrato do Rasiel")

    print("[ok] companion Rasiel: obj_speakblock, scr_party, depth por pés, rm_inicio e ENTER")


def validar_cena1() -> None:
    """Cena 1: só as falas ativas; blocos deletados fora do texto e da cutscene."""
    dialogo = (RAIZ / "scripts/scr_game_text/scr_game_text.gml").read_text(encoding="utf-8")
    cena = (RAIZ / "scripts/scr_cena_mundo/scr_cena_mundo.gml").read_text(encoding="utf-8")

    ativos = ("cena1_acordar", "cena1_apresentacao", "cena1_tutorial", "cena1_pedra")
    for caso in ativos:
        if f'case "{caso}":' not in dialogo:
            raise RuntimeError(f"a Cena 1 perdeu a fala {caso}")
    # A pedra é a exceção: não é chamada pela cutscene, é interação com ENTER.
    for caso in ("cena1_acordar", "cena1_apresentacao", "cena1_tutorial"):
        if f'[cutscene_dialogue, "{caso}"]' not in cena:
            raise RuntimeError(f"a cutscene não chama {caso}")

    # O usuário marcou estes blocos como deletados: não podem voltar como fala
    # nem como chamada (senão abriam caixa vazia).
    deletados = ("cena1_arbustos", "cena1_surpresa", "cena1_escolha1",
                 "cena1_mundo", "cena1_escolha2", "rodape_intro")
    for caso in deletados:
        if f'case "{caso}":' in dialogo or f'"{caso}"' in cena:
            raise RuntimeError(f"o texto deletado {caso} ainda está sendo usado")
    for trecho in ("/*deletar", "/*deletado", "/* 1.2 — primeira escolha"):
        if trecho in dialogo:
            raise RuntimeError(f"comentário de bloco deletado sobrou: {trecho}")
    if 'scr_text("Que legal!", "ralaiB-sorrindo")' in dialogo:
        raise RuntimeError("o retrato do Talai continua com o typo ralaiB")
    if 'case "rodape_join_party":' in (RAIZ / "objects/obj_textbox/Draw_0.gml").read_text(encoding="utf-8"):
        raise RuntimeError("o desfecho legado rodape_join_party não foi removido")

    # A fala da pedra saiu do tutorial e virou interação com ENTER.
    tutorial = dialogo[dialogo.index('case "cena1_tutorial":'):]
    tutorial = tutorial[:tutorial.index("return;")]
    if "Tenta aquela pedra." not in tutorial or "Uma pedra. Só uma pedra." in tutorial:
        raise RuntimeError("a fala da pedra não foi separada do tutorial")

    # Retratos do TalaiB/Rodapé continuam funcionando.
    texto = (RAIZ / "scripts/scr_text/scr_text.gml").read_text(encoding="utf-8")
    for trecho in ('string_pos("talaib-", _who) == 1', "talaiB_vn_sprite(",
                   "string_delete(_who, 1, 7)"):
        if trecho not in texto:
            raise RuntimeError("scr_text não entende as chaves talaiB-*")

    vn = (RAIZ / "scripts/scr_visual_novel/scr_visual_novel.gml").read_text(encoding="utf-8")
    for trecho in ("function talaiB_vn_sprite", 'case "explicando":',
                   'asset_get_index("spr_rasiel_explicando_visual_novel")',
                   "spr_rasiel_falando_visual_novel"):
        if trecho not in vn:
            raise RuntimeError(f"scr_visual_novel perdeu o retrato: {trecho}")

    spawn = (RAIZ / "scripts/scr_party/scr_party.gml").read_text(encoding="utf-8")
    for trecho in ("global.rodape_intro_done",
                   "if (!global.rodape_intro_done && room == rm_inicio) {",
                   'cutscene_play("mundo_floresta_abertura")'):
        if trecho not in spawn:
            raise RuntimeError(f"o spawn não dispara a Cena 1: {trecho}")
    if "if (!global.rodape_intro_done) {" in spawn:
        raise RuntimeError("a Cena 1 ainda pode disparar fora de rm_inicio")
    if "is_following   = true;" not in spawn:
        raise RuntimeError("party_begin_follow não liga o seguimento")

    caixa = (RAIZ / "objects/obj_textbox/Draw_0.gml").read_text(encoding="utf-8")
    # Retrato grande do Rasiel (speaker_side = -1) espelhado, olhando para o Talai.
    for trecho in ("var _esc  = speaker_side[page];", "if (_esc == -1) _lx += _lw;",
                   "draw_sprite_ext(_lspr, 0, _lx,", "_esc, 1, 0, c_white, 1)"):
        if trecho not in caixa:
            raise RuntimeError("o retrato do Rasiel não foi virado para a esquerda")

    print("[ok] Cena 1: falas ativas preservadas, blocos deletados removidos")



def validar_forma_talai() -> None:
    """TalaiB no mapa e nos retratos a partir de rm_inicio (mundo da história)."""
    vn = (RAIZ / "scripts/scr_visual_novel/scr_visual_novel.gml").read_text(encoding="utf-8")
    if "function room_is_story_world" not in vn:
        raise RuntimeError("room_is_story_world desapareceu")
    inicio = vn.index("function room_is_story_world")
    lista = vn[inicio:vn.index("}", inicio)]
    salas = ("rm_inicio", "rm_aldeia_indigena", "rm_aldeia_indigena_vazia",
             "rm_praia_oeste_vazia", "rm_conecta_caminho_praia_vazia",
             "rm_caminho_dps_dus_indiu", "rm_roda_itagibe", "rm_caminho_para_oca",
             "rm_conecta_caminho_praia", "rm_corredor_pra_praia")
    for sala in salas:
        if f"case {sala}:" not in lista:
            raise RuntimeError(f"{sala} não conta como mundo da história")
        if not (RAIZ / "rooms" / sala / f"{sala}.yy").exists():
            raise RuntimeError(f"a sala {sala} não existe no projeto")
    # Nenhum case pode citar sala que saiu do projeto (era o caso da antiga Room23).
    for sala in re.findall(r"case\s+(\w+)\s*:", lista):
        if not (RAIZ / "rooms" / sala / f"{sala}.yy").exists():
            raise RuntimeError(f"case {sala} aponta para uma sala inexistente")
    for arquivo in RAIZ.rglob("*.gml"):
        if "Room23" in arquivo.read_text(encoding="utf-8"):
            raise RuntimeError(f"{arquivo.relative_to(RAIZ)} ainda cita a sala removida Room23")
    # Salas da escola não podem trocar o Talai para talaiB — o corredor era o bug.
    for sala in ("RoomPatio", "RoomSalasCorredor", "RoomRefeitorio", "RoomLivro",
                 "RoomBathroom1_1", "RoomBathroom_1", "RoomClass1_1", "RoomTeachers_1"):
        if f"case {sala}:" in lista:
            raise RuntimeError(f"{sala} não deveria estar no mundo da história")

    yyp = (RAIZ / "printizin2meajuda_corrigido.yyp").read_text(encoding="utf-8")
    for sprite, direcao in (("spr_talaiB_B", "DOWN"), ("spr_talaiB_C", "UP"),
                            ("spr_talaiB_D", "RIGHT"), ("spr_talaiB_E", "LEFT")):
        if f'"name":"{sprite}"' not in yyp:
            raise RuntimeError(f"{sprite} não está registrado no .yyp")
        dados = carregar_json(RAIZ / "sprites" / sprite / f"{sprite}.yy")
        if len(dados.get("frames", [])) < 4:
            raise RuntimeError(f"{sprite} deveria ter as 4 frames da animação")
        if dados.get("parent", {}).get("path") != "folders/Sprites/player/talaiB.yy":
            raise RuntimeError(f"{sprite} saiu da pasta player/talaiB")

    aplicar = vn[vn.index("function talai_apply_form"):]
    for trecho in ("room_is_story_world()",
                   "sprite[DOWN]  = spr_talaiB_B", "sprite[UP]    = spr_talaiB_C",
                   "sprite[RIGHT] = spr_talaiB_D", "sprite[LEFT]  = spr_talaiB_E",
                   "SprPlayer", "mask_index   = sprite[DOWN]",
                   "sprite_index = sprite[face]"):
        if trecho not in aplicar:
            raise RuntimeError(f"talai_apply_form perdeu: {trecho}")
    # spr_talaiB_world não existe mais; os sprites de batalha ficam só na batalha.
    codigo = "\n".join(linha for linha in aplicar.splitlines()
                       if not linha.strip().startswith("//"))
    for proibido in ("spr_talaiB_world", "spr_talaiB_up", "spr_talaiB_left",
                     "spr_talaiB_right"):
        if proibido in codigo:
            raise RuntimeError(f"talai_apply_form ainda usa {proibido} (sprite inexistente)")

    for arquivo in ("objects/ObjPlayer/Create_0.gml", "objects/ObjPlayer/Other_4.gml"):
        texto = (RAIZ / arquivo).read_text(encoding="utf-8")
        if "talai_apply_form();" not in texto:
            raise RuntimeError(f"{arquivo} não aplica a forma do Talai")

    print("[ok] TalaiB B/C/D/E só em rm_inicio/mundo da história (não na escola)")


def validar_cena_guarana() -> None:
    """rm_corredor_pra_praia: o guaraná rola, Talai se surpreende, ele se aproxima e começa a batalha."""
    cena = (RAIZ / "scripts/scr_cena_mundo/scr_cena_mundo.gml").read_text(encoding="utf-8")
    if 'case "mundo_guarana_encontro":' not in cena:
        raise RuntimeError("scr_cena_mundo não tem a cena do guaraná")
    inicio = cena.index('case "mundo_guarana_encontro":')
    trecho = cena[inicio:]
    for acao in ("cutscene_player_lock", "cutscene_face_dir", "cutscene_place_at",
                 "cutscene_set_visible", "cutscene_roll_to", "cutscene_face_player", "cutscene_wait",
                 '[cutscene_dialogue, "mundo_guarana_surpreso"]',
                 "cutscene_move_axis", "cutscene_battle_encounter"):
        if acao not in trecho:
            raise RuntimeError(f"a cena do guaraná perdeu a ação: {acao}")
    # A ação de batalha tem que vir DEPOIS da fala e da aproximação.
    if trecho.index("cutscene_battle_encounter") < trecho.index("mundo_guarana_surpreso"):
        raise RuntimeError("a batalha começa antes do diálogo")

    acoes = (RAIZ / "scripts/scr_cutscene_actions/scr_cutscene_actions.gml").read_text(encoding="utf-8")
    for funcao in ("function cutscene_place_at", "function cutscene_roll_to",
                   "function cutscene_battle_encounter"):
        if funcao not in acoes:
            raise RuntimeError(f"falta a ação {funcao}")
    # A rolagem tem que ser vertical: o guaraná é alinhado ao x do Talai antes de aparecer.
    if "[cutscene_place_at, _g, _stop_x, _g.y]" not in trecho:
        raise RuntimeError("o guaraná não é alinhado à coluna do Talai antes de rolar")
    if "var _stop_x = ObjPlayer.x;" not in trecho or "var _stop_y = ObjPlayer.y + _side * 88;" not in trecho:
        raise RuntimeError("o destino da rolagem não está na coluna do Talai")
    if '"Y_FIRST"' not in trecho:
        raise RuntimeError("a aproximação depois da fala não é vertical")
    rolagem = acoes[acoes.index("function cutscene_roll_to"):]
    for trecho2 in ("point_distance(_inst.x, _inst.y, _tx, _ty)",
                    "_inst.image_angle += _inst.roll_spd",
                    "_inst.image_angle = 0"):
        if trecho2 not in rolagem:
            raise RuntimeError(f"a rolagem não gira/para o guaraná: {trecho2}")
    batalha = acoes[acoes.index("function cutscene_battle_encounter"):]
    for trecho2 in ("instance_create_depth(0, 0, -50000, obj_battle_transition, {",
                    "enemy: _enemy", "enemy_id_value: _enemy_id"):
        if trecho2 not in batalha:
            raise RuntimeError(f"a transição de batalha está incompleta: {trecho2}")

    dialogo = (RAIZ / "scripts/scr_game_text/scr_game_text.gml").read_text(encoding="utf-8")
    if 'case "mundo_guarana_surpreso":' not in dialogo:
        raise RuntimeError("falta o diálogo do guaraná em scr_game_text")
    fala = 'scr_text("Oxi, o que um guaraná ta fazendo aqui???", "talaib-surpreso");'
    if fala not in dialogo:
        raise RuntimeError("o diálogo do guaraná não usa o retrato talaiB surpreso")

    sala = carregar_json(RAIZ / "rooms/rm_corredor_pra_praia/rm_corredor_pra_praia.yy")
    insts = {i["%Name"]: i for l in sala["layers"] for i in l.get("instances", [])}
    for nome, objeto in (("inst_39ECD459", "obj_cutscene_trigger"),
                         ("inst_1B9162E2", "obj_rh_en_guarana")):
        inst = insts.get(nome)
        if inst is None or inst["objectId"]["name"] != objeto:
            raise RuntimeError(f"{nome} não é mais um {objeto} em rm_corredor_pra_praia")

    gatilho = (RAIZ / "rooms/rm_corredor_pra_praia/InstanceCreationCode_inst_39ECD459.gml").read_text(encoding="utf-8")
    escondido = (RAIZ / "rooms/rm_corredor_pra_praia/InstanceCreationCode_inst_1B9162E2.gml").read_text(encoding="utf-8")
    nativo = (insts["inst_39ECD459"].get("hasCreationCode")
              and insts["inst_1B9162E2"].get("hasCreationCode")
              and 'scene_id = "mundo_guarana_encontro";' in gatilho
              and "visible = false;" in escondido)
    # O IDE reescreve .yy e pode derrubar os creation codes; o obj_settings cobre isso.
    settings = (RAIZ / "objects/obj_settings/Step_0.gml").read_text(encoding="utf-8")
    gatilho_obj = (RAIZ / "objects/obj_cutscene_trigger/Step_0.gml").read_text(encoding="utf-8")
    fallback = ('_t.scene_id = "mundo_guarana_encontro";' in settings
                and "with (obj_rh_en_guarana) visible = false;" in settings
                and 'if (scene_id == "")' in gatilho_obj)
    if not (nativo or fallback):
        raise RuntimeError("nem o creation code nem o fallback configuram o encontro")

    print("[ok] cutscene do guaraná: rola, Talai surpreso, aproxima e inicia batalha")


def validar_retorno_batalha() -> None:
    """Vitória volta ao ponto da luta com player recriado; derrota volta ao savepoint."""
    criar = (RAIZ / "objects/obj_settings/Create_0.gml").read_text(encoding="utf-8")
    for trecho in ("battle_return_pending", "battle_return_room", "battle_return_x",
                   "battle_return_y", "battle_return_face", "battle_scene_id",
                   "last_savepoint_room", "last_savepoint_x", "last_savepoint_y",
                   "last_savepoint_face", "pre_battle_face"):
        if trecho not in criar:
            raise RuntimeError(f"obj_settings/Create não inicializa {trecho}")

    passo = (RAIZ / "objects/obj_settings/Step_0.gml").read_text(encoding="utf-8")
    inicio = passo.index("// ── RETORNO DA BATALHA")
    trecho = passo[inicio:passo.index("if (room == RoomTeachers_1", inicio)]
    for exigido in ("room != rm_rh_battle", "if (!instance_exists(ObjPlayer))",
                    "instance_create_layer(global.battle_return_x, global.battle_return_y",
                    "camera_set_view_target(view_camera[0], _p)",
                    "layer_exists(\"Player\") ? \"Player\" : \"Instances\"",
                    "camera_set_view_pos(_cam,", "global.fade_active     = false"):
        if exigido not in trecho:
            raise RuntimeError(f"o retorno de batalha não garante o player/câmera: {exigido}")
    # layer_find_name() quebra nesta versão do GameMaker ("variable not set before reading").
    if "layer_find_name" in passo:
        raise RuntimeError("obj_settings/Step ainda usa layer_find_name()")

    transicao = (RAIZ / "objects/obj_battle_transition/Step_0.gml").read_text(encoding="utf-8")
    if "global.pre_battle_face = ObjPlayer.face;" not in transicao:
        raise RuntimeError("a transição não guarda a direção do player")

    ctrl = (RAIZ / "objects/obj_rh_battle_controller/Step_0.gml").read_text(encoding="utf-8")
    vitoria = ctrl[ctrl.index("case BATTLE_STATE.VICTORY"):ctrl.index("case BATTLE_STATE.DEFEAT")]
    derrota = ctrl[ctrl.index("case BATTLE_STATE.DEFEAT"):]
    for exigido in ("global.battle_return_room = global.pre_battle_room",
                    "global.battle_return_pending = true"):
        if exigido not in vitoria:
            raise RuntimeError(f"a vitória não prepara o retorno: {exigido}")
    for exigido in ("global.battle_return_room = global.last_savepoint_room",
                    "global.battle_return_x    = global.last_savepoint_x",
                    "global.hp = global.max_hp",
                    "global.pre_battle_x  = 0",
                    "variable_struct_remove(global.scenes_done, global.battle_scene_id)"):
        if exigido not in derrota:
            raise RuntimeError(f"a derrota não volta ao savepoint: {exigido}")

    save = (RAIZ / "scripts/scr_save_system/scr_save_system.gml").read_text(encoding="utf-8")
    gravar = save[save.index("function save_game"):save.index("// ── Fluxo de jogo")]
    carregar = save[save.index("function save_load_game"):]
    for exigido in ("global.last_savepoint_room = room", "global.last_savepoint_x    = _snap.x",
                    "global.last_savepoint_face = _snap.face"):
        if exigido not in gravar:
            raise RuntimeError(f"salvar não lembra o savepoint: {exigido}")
    for exigido in ("global.last_savepoint_room = _room", "global.last_savepoint_x    = _d.x",
                    "global.last_savepoint_face = _d.face"):
        if exigido not in carregar:
            raise RuntimeError(f"carregar não lembra o savepoint: {exigido}")
    reset = save[save.index("function save_reset_progress"):save.index("// NOVO JOGO")]
    if "global.last_savepoint_room = variable_global_exists(\"start_room\")" not in reset:
        raise RuntimeError("novo jogo não reseta o savepoint")

    acoes = (RAIZ / "scripts/scr_cutscene_actions/scr_cutscene_actions.gml").read_text(encoding="utf-8")
    if "function cutscene_battle_encounter(_enemy, _enemy_id, _scene_id" not in acoes:
        raise RuntimeError("a batalha por cutscene não informa a cena")
    cena = (RAIZ / "scripts/scr_cena_mundo/scr_cena_mundo.gml").read_text(encoding="utf-8")
    if '"mundo_guarana_encontro"]' not in cena:
        raise RuntimeError("a cena do guaraná não passa o ID da cena para a batalha")

    print("[ok] retorno de batalha: player recriado na vitória, savepoint na derrota")


def validar_fala_savepoint() -> None:
    """Fala única ao avistar o save point: Talai pergunta, Rodapé explica."""
    texto = (RAIZ / "scripts/scr_game_text/scr_game_text.gml").read_text(encoding="utf-8")
    if 'case "mundo_savepoint_visto":' not in texto:
        raise RuntimeError("falta o diálogo mundo_savepoint_visto")
    inicio = texto.index('case "mundo_savepoint_visto":')
    bloco = texto[inicio:texto.index("return;", inicio)]
    # Texto escrito pelo usuário no IDE: não sobrescrever, só conferir a estrutura.
    exigidos = (
        "coisa amarela flutuando", "surpreso",
        "savepoint", "rasiel-explicando", "progresso", "rasiel-falando",
        "derrotado", "rasiel-sorrindo", "talaib",
    )
    for trecho in exigidos:
        if trecho not in bloco:
            raise RuntimeError(f"a fala do save point não contém {trecho!r}")

    passo = (RAIZ / "objects/obj_save_point/Step_0.gml").read_text(encoding="utf-8")
    inicio = passo.index("// ── Primeira vez que o Talai VÊ")
    bloco = passo[inicio:passo.index("// Não abre durante diálogo", inicio)]
    for exigido in ("!global.savepoint_intro_done", "point_distance(x, y, ObjPlayer.x, ObjPlayer.y) < 120",
                    "create_textbox(\"mundo_savepoint_visto\")", "global.dialog_active = true",
                    "!global.dialog_active", "!instance_exists(obj_save_slots)",
                    "!global.cutscene_active", "!global.fade_active"):
        if exigido not in bloco:
            raise RuntimeError(f"o gatilho do save point não garante {exigido}")

    criar = (RAIZ / "objects/obj_settings/Create_0.gml").read_text(encoding="utf-8")
    if 'variable_global_exists("savepoint_intro_done")' not in criar:
        raise RuntimeError("obj_settings não inicializa savepoint_intro_done")
    save = (RAIZ / "scripts/scr_save_system/scr_save_system.gml").read_text(encoding="utf-8")
    if "global.savepoint_intro_done = false;" not in save[save.index("function save_reset_progress"):save.index("// NOVO JOGO")]:
        raise RuntimeError("novo jogo não reseta a fala do save point")

    print("[ok] fala do save point: Talai pergunta, Rodapé explica, dispara uma vez")


def validar_flags_apresentacao() -> None:
    """As falas de apresentação entram no save e valem uma única vez."""
    save = (RAIZ / "scripts/scr_save_system/scr_save_system.gml").read_text(encoding="utf-8")
    inicio = save.index("function save_extra_globals()")
    extras = save[inicio:save.index("// ── Nomes de arquivo", inicio)]
    for nome in ("carol_disappeared", "rodape_intro_done", "savepoint_intro_done"):
        if f'"{nome}"' not in extras:
            raise RuntimeError(f"save_extra_globals não grava {nome}")
    reset = save[save.index("function save_reset_progress"):save.index("// NOVO JOGO")]
    for nome in ("rodape_intro_done", "savepoint_intro_done"):
        if not re.search(rf"global\.{nome}\s*=\s*false;", reset):
            raise RuntimeError(f"novo jogo não reseta {nome}")

    criar = (RAIZ / "objects/obj_settings/Create_0.gml").read_text(encoding="utf-8")
    if 'variable_global_exists("rodape_intro_done")' not in criar:
        raise RuntimeError("obj_settings não inicializa rodape_intro_done antes do CONTINUAR")

    party = (RAIZ / "scripts/scr_party/scr_party.gml").read_text(encoding="utf-8")
    if "if (!global.rodape_intro_done && room == rm_inicio) {" not in party:
        raise RuntimeError("a apresentação do Rodapé não está protegida pela flag")
    print("[ok] flags de apresentação salvas/CONTINUAR: Rodapé e save point uma vez só")


def validar_anti_loop_warps() -> None:
    """Destinos de warp que caem sobre outra máscara não podem re-disparar na chegada."""
    for nome in ("obj_warp", "obj_warp1", "obj_warpClick"):
        passo = (RAIZ / f"objects/{nome}/Step_0.gml").read_text(encoding="utf-8")
        if 'variable_global_exists("warp_suppressed")' not in passo:
            raise RuntimeError(f"{nome} não inicializa warp_suppressed")
        if "if (global.warp_suppressed) exit;" not in passo:
            raise RuntimeError(f"{nome} não respeita o travamento anti-loop")
        if "global.warp_suppressed = true;" not in passo:
            raise RuntimeError(f"{nome} não travava os warps ao disparar")

    passo = (RAIZ / "objects/obj_settings/Step_0.gml").read_text(encoding="utf-8")
    inicio = passo.index("// ── ANTI-LOOP DE WARPS")
    bloco = passo[inicio:passo.index("// ── RETORNO DA BATALHA", inicio)]
    for nome in ("obj_warp", "obj_warp1", "obj_warpClick"):
        if f"with ({nome})" not in bloco:
            raise RuntimeError(f"a liberação do travamento ignora {nome}")
    for trecho in ("place_meeting(x, y, ObjPlayer)", "if (!_on_warp) global.warp_suppressed = false;"):
        if trecho not in bloco:
            raise RuntimeError(f"a liberação do travamento perdeu: {trecho}")

    save = (RAIZ / "scripts/scr_save_system/scr_save_system.gml").read_text(encoding="utf-8")
    reset = save[save.index("function save_reset_progress"):save.index("// NOVO JOGO")]
    if "global.warp_suppressed      = false;" not in reset:
        raise RuntimeError("novo jogo não libera o travamento de warps")
    carregar = save[save.index("function save_load_game"):]
    if "global.warp_suppressed = true;" not in carregar:
        raise RuntimeError("carregar um save sobre um warp pode disparar a transição de novo")

    print("[ok] warps anti-loop: travados ao trocar de sala, liberados ao sair da máscara")


def validar_save_derrotas() -> None:
    """Derrotas e cenas 'once' (guaraná) sobrevivem ao salvar/carregar."""
    save = (RAIZ / "scripts/scr_save_system/scr_save_system.gml").read_text(encoding="utf-8")
    for trecho in ("function save_enemy_defeated(_id)",
                   'scenes_done:       global.scenes_done',
                   'variable_struct_exists(_d, "scenes_done")',
                   'variable_struct_exists(_d, "defeated_enemies")',
                   "global.scenes_done = {};"):
        if trecho not in save:
            raise RuntimeError(f"o save não preserva derrotas/cenas: {trecho}")
    reset = save[save.index("function save_reset_progress"):save.index("// NOVO JOGO")]
    if not re.search(r"global\.scenes_done\s*=\s*\{\};", reset):
        raise RuntimeError("novo jogo não limpa as cenas já tocadas")

    passo = (RAIZ / "objects/obj_settings/Step_0.gml").read_text(encoding="utf-8")
    if 'save_enemy_defeated("Guarana")' not in passo:
        raise RuntimeError("rm_inicio não consulta se o guaraná já foi derrotado")
    cena = (RAIZ / "scripts/scr_cena_mundo/scr_cena_mundo.gml").read_text(encoding="utf-8")
    if 'if (save_enemy_defeated("Guarana")) return [];' not in cena:
        raise RuntimeError("a cena do guaraná pode repetir após a vitória")
    ctrl = (RAIZ / "objects/obj_rh_battle_controller/Step_0.gml").read_text(encoding="utf-8")
    vitoria = ctrl[ctrl.index("case BATTLE_STATE.VICTORY"):ctrl.index("case BATTLE_STATE.DEFEAT")]
    if "variable_struct_set(global.scenes_done, global.battle_scene_id, true);" not in vitoria:
        raise RuntimeError("a vitória não marca a cena 'once' como concluída")
    print("[ok] save de derrotas: inimigo e cena do guaraná não repetem ao carregar")


def validar_diagonal_companion() -> None:
    """O seguidor usa a mesma regra de face do Talai (horizontal manda na diagonal)."""
    party = (RAIZ / "scripts/scr_party/scr_party.gml").read_text(encoding="utf-8")
    for trecho in ("function follower_face_update(_dx, _dy)",
                   "if (_dx > 0 && follow_dir == LEFT)  follow_dir = RIGHT;",
                   "if (_dx < 0 && follow_dir == RIGHT) follow_dir = LEFT;",
                   "if (_dy > 0 && follow_dir == UP)   follow_dir = DOWN;",
                   "if (_dy < 0 && follow_dir == DOWN) follow_dir = UP;",
                   "var _ix = ObjPlayer.xspd, _iy = ObjPlayer.yspd;",
                   "follower_face_update(_ix, _iy);"):
        if trecho not in party:
            raise RuntimeError(f"o companion perdeu a regra diagonal do Talai: {trecho}")
    if "abs(_dx) > abs(_dy)" in party:
        raise RuntimeError("o companion ainda escolhe o sprite comparando abs(dx) > abs(dy)")

    jogador = (RAIZ / "objects/ObjPlayer/Step_0.gml").read_text(encoding="utf-8")
    regras = (
        "if yspd == 0 {",
        "if xspd > 0 && face == LEFT  { face = RIGHT };",
        "if xspd < 0 && face == RIGHT { face = LEFT };",
        "if yspd > 0 && face == UP   { face = DOWN };",
        "if yspd < 0 && face == DOWN { face = UP };",
    )
    for trecho in regras:
        if trecho not in jogador:
            raise RuntimeError(f"a regra de face do Talai mudou: {trecho}")
    print("[ok] companion diagonal: mesma regra de face do Talai, sem flicker")


def validar_sons() -> None:
    """Os 5 sons pedidos existem no .yyp e estão ligados aos eventos certos."""
    yyp = carregar_json(RAIZ / "printizin2meajuda_corrigido.yyp")
    registrados = {r["id"]["name"] for r in yyp["resources"] if r["id"]["path"].startswith("sounds/")}
    for nome in ("sfxDanielVc", "vc_text", "sfxSave", "sfxFall", "sfxDamagePlayer"):
        if nome not in registrados:
            raise RuntimeError(f"som {nome} não está registrado no .yyp")

    texto = (RAIZ / "scripts/scr_text/scr_text.gml").read_text(encoding="utf-8")
    # Talai normal e talaiB (cada um com a sua variante de emoção).
    if len(re.findall(r"snd\[page_number\]\s*=\s*sfxDanielVc;", texto)) < 2:
        raise RuntimeError("as falas do Talai não usam sfxDanielVc")
    if not re.search(r"argument_count\s*<=\s*1", texto) or not re.search(
        r"snd\[page_number\]\s*=\s*vc_text;", texto
    ):
        raise RuntimeError("textos sem retrato não usam vc_text")

    slots = (RAIZ / "objects/obj_save_slots/Create_0.gml").read_text(encoding="utf-8")
    salvar = slots[slots.index("do_save = function"):slots.index("do_copy = function")]
    if "audio_play_sound(sfxSave, 0, false);" not in salvar:
        raise RuntimeError("salvar/sobrescrever não toca sfxSave")

    acoes = (RAIZ / "scripts/scr_cutscene_actions/scr_cutscene_actions.gml").read_text(encoding="utf-8")
    if "function cutscene_player_fall_out(_grav, _snd = noone)" not in acoes:
        raise RuntimeError("a queda da cutscene não aceita som")
    cena = (RAIZ / "scripts/scr_cena_teachers/scr_cena_teachers.gml").read_text(encoding="utf-8")
    if "[cutscene_player_fall_out, 0.3, sfxFall]" not in cena:
        raise RuntimeError("a queda da RoomTeachers não toca sfxFall")

    dano = (RAIZ / "scripts/scr_damage_calculator/scr_damage_calculator.gml").read_text(encoding="utf-8")
    bloco = dano[dano.index("function apply_damage_to_player"):dano.index("function apply_damage_to_enemy")]
    if "audio_play_sound(sfxDamagePlayer, 0, false);" not in bloco:
        raise RuntimeError("o dano do player na batalha não toca sfxDamagePlayer")
    print("[ok] sons:Talai=sfxDanielVc, sem sprite=vc_text, save=sfxSave, queda=sfxFall, dano=sfxDamagePlayer")


def validar_musica_overworld() -> None:
    """SndCastleFunk nas salas da pasta overworld, entre a abertura e a RoomTeachers."""
    vn = (RAIZ / "scripts/scr_visual_novel/scr_visual_novel.gml").read_text(encoding="utf-8")
    inicio = vn.index("function room_is_overworld")
    bloco = vn[inicio:vn.index("/// Sprite de visual novel", inicio)]

    da_pasta = set()
    for p in (RAIZ / "rooms").glob("*/*.yy"):
        dados = carregar_json(p)
        caminho_pasta = dados.get("parent", {}).get("path", "")
        if caminho_pasta.startswith("folders/Rooms/overworld"):
            da_pasta.add(p.parent.name)
    if not da_pasta:
        raise RuntimeError("nenhuma sala da pasta overworld foi encontrada")
    for sala in sorted(da_pasta):
        if f"case {sala}:" not in bloco:
            raise RuntimeError(f"room_is_overworld() não inclui {sala} (pasta overworld)")

    passo = (RAIZ / "objects/obj_settings/Step_0.gml").read_text(encoding="utf-8")
    inicio = passo.index("// ── MÚSICA POR SALA")
    musica = passo[inicio:passo.index("// ── TEMPO DE JOGO", inicio)]
    for trecho in ("room_is_overworld(room)", "room != RoomTeachers_1",
                   "global.overworld_music_finished", "global.cutscene_active",
                   "!instance_exists(obj_fade_intro)", "!global.dialog_active",
                   "audio_play_sound(_wanted_track, 10, true)",
                   "stop_all_ambient_music()"):
        if trecho not in musica:
            raise RuntimeError(f"a música do overworld perdeu: {trecho}")

    criar = (RAIZ / "objects/obj_settings/Create_0.gml").read_text(encoding="utf-8")
    if 'variable_global_exists("overworld_music_on")' not in criar:
        raise RuntimeError("obj_settings não inicializa o estado da música")
    save = (RAIZ / "scripts/scr_save_system/scr_save_system.gml").read_text(encoding="utf-8")
    if '"overworld_music_finished"' not in save[save.index("function save_extra_globals"):save.index("// ── Nomes de arquivo")]:
        raise RuntimeError("o save não guarda se a música do overworld já terminou")
    transicao = (RAIZ / "objects/obj_battle_transition/Step_0.gml").read_text(encoding="utf-8")
    if "global.overworld_music_on = false;" not in transicao:
        raise RuntimeError("a batalha não libera a música para voltar a tocar")
    print("[ok] música overworld: SndCastleFunk após a abertura, para na RoomTeachers")


def validar_indicadores_enter() -> None:
    """Pedra interativa e indicador de ENTER em todos os interagíveis do mundo."""
    texto = (RAIZ / "scripts/scr_text/scr_text.gml").read_text(encoding="utf-8")
    for trecho in ("function draw_interact_hint(", "function draw_interact_hint_if_free(",
                   "function interact_hint_source()", "function draw_interact_hint_self(",
                   "sprite_get_width(_spr) / 2 - sprite_get_xoffset(_spr)",
                   "y - sprite_get_yoffset(_spr) * image_yscale",
                   '"ENTER", 0.55 * _scale, 0.55 * _scale, 0'):
        if trecho not in texto:
            raise RuntimeError(f"o indicador de ENTER perdeu: {trecho}")

    party = (RAIZ / "scripts/scr_party/scr_party.gml").read_text(encoding="utf-8")
    for trecho in ("function tutorial_stone_ensure_spawn()",
                   'text_id      = "cena1_pedra"', "mask_index   = spr_pedrassa"):
        if trecho not in party:
            raise RuntimeError(f"a pedra interativa perdeu: {trecho}")
    for arquivo in ("objects/ObjPlayer/Other_4.gml", "objects/obj_settings/Step_0.gml"):
        if "tutorial_stone_ensure_spawn();" not in (RAIZ / arquivo).read_text(encoding="utf-8"):
            raise RuntimeError(f"{arquivo} não cria a pedra interativa")

    alvos = {
        "obj_speakblock": "place_meeting(x, y, ObjPlayer)",
        "obj_save_point": "if (near_player)",
        "obj_item_coletavel": "if (no_alcance)",
        "obj_warpClick": "place_meeting(x, y, ObjPlayer)",
        "obj_cutscene_trigger": 'if (!interact || scene_id == ""',
        "obj_carol_teachers_room": "place_meeting(x + 20, y + 20, ObjPlayer)",
    }
    for obj, trecho in alvos.items():
        yy = carregar_json(RAIZ / "objects" / obj / f"{obj}.yy")
        if not any(e.get("eventType") == 8 and e.get("eventNum") == 0
                   for e in yy.get("eventList", [])):
            raise RuntimeError(f"{obj} não tem evento Draw para o indicador")
        desenho = (RAIZ / "objects" / obj / "Draw_0.gml").read_text(encoding="utf-8")
        if "draw_interact_hint_self(" not in desenho or trecho not in desenho:
            raise RuntimeError(f"o Draw de {obj} não centraliza o ENTER quando devia")

    # O warp que exige ENTER (obj_warpClick) continua invisível: o Draw não
    # chama draw_self(), senão o sprite do warp apareceria na sala.
    if "draw_self()" in (RAIZ / "objects/obj_warpClick/Draw_0.gml").read_text(encoding="utf-8"):
        raise RuntimeError("o Draw do warp desenhou o sprite que devia ficar invisível")

    # Caixa de diálogo: mesma dica, agora dentro da caixa, enquanto espera ENTER.
    caixa = (RAIZ / "objects/obj_textbox/Draw_0.gml").read_text(encoding="utf-8")
    for trecho in ("var _box_alive = true;", "if (_box_alive) {",
                   "draw_interact_hint(_hint_x, _hint_y, 0.6)",
                   "textbox_x + textbox_width - 18",
                   "textbox_y + textbox_height - 13"):
        if trecho not in caixa:
            raise RuntimeError(f"a caixa de diálogo não mostra o ENTER: {trecho}")

    # Estes dois eram invisíveis: sem visible=true o evento Draw nunca rodaria.
    for obj in ("obj_warpClick", "obj_cutscene_trigger"):
        yy = carregar_json(RAIZ / "objects" / obj / f"{obj}.yy")
        if yy.get("visible") is not True:
            raise RuntimeError(f"{obj} precisa ficar visível para desenhar o indicador")

    fala = (RAIZ / "objects/obj_speakblock/Step_0.gml").read_text(encoding="utf-8")
    if 'text_id != ""' not in fala and '_alvo != ""' not in fala:
        raise RuntimeError("o speakblock ainda pode abrir caixa vazia sem text_id")
    print("[ok] ENTER centralizado na pedra, NPCs, warps e caixa de diálogo")


def simular() -> None:
    # Round 1: salvas em 10/80/150/220, aviso 22, 8 frames de espaçamento.
    print("\n[linha do tempo] Round 1 — lanças laterais")
    for s, inicio in enumerate([10, 80, 150, 220]):
        extras = [1, 1, 2, 2][s]
        n = 1 + extras
        primeiro = inicio + 22
        ultimo = primeiro + (n - 1) * 8
        fim = ultimo + 40  # 165 px / 4.2 = 40 frames até sair da caixa
        print(f"  salva {s+1}: aviso {inicio}..{primeiro-1} | voo {primeiro}..{fim} (<= {fim < 300})")

    print("\n[linha do tempo] Round 2 — lanças verticais")
    for s, inicio in enumerate([8, 84, 160, 236]):
        n_top = 3
        primeiro = inicio + 20
        ultimo_top = primeiro + (n_top - 1) * 4
        fim_top = ultimo_top + 35  # 144 px / 4.2 = 35 frames
        fim_baixo = inicio + 20 + 35
        mais = f" | baixo ate {fim_baixo}" if s % 2 == 0 else ""
        print(f"  salva {s+1}: aviso {inicio}..{primeiro-1} | tops {primeiro}..{fim_top}{mais} (<= {max(fim_top, fim_baixo) < 300})")

    print("\n[linha do tempo] Round 3 — formações sorteadas")
    # ossos por vaso: pontas=2, centro=4, terços=3 (máximo 8 simultâneos, sem espera)
    for nome, por_vaso in [("pontas", 2), ("centro", 4), ("terços", 3)]:
        total = por_vaso * 2
        ultimo = 24 + por_vaso * 9          # t >= aviso + (dropped-1)*intervalo
        fim = ultimo + 62 + 8               # vy=-3.8 => ~62f de voo + 8f de afundar
        print(f"  {nome:7s}: {total} ossos, aviso 24f, último osso ~{ultimo}f, fim ~{fim}f "
              f"-> onda 2 termina em ~{150 + fim}f ('<' 300: {150 + fim < 300})")

    # Varredura das três formações com jitter, para todos os x possíveis do coração.
    print("\n[vasos] varredura de x do coração 109..201 (200 jitter por caso)")
    bx1, bx2, vw = 106, 204, 27
    meio = (bx1 + bx2) / 2
    lo, hi = bx1 - 18, bx2 - vw + 18
    random.seed(20261125)

    def posicoes(tipo: int) -> tuple[float, float]:
        if tipo == 0:
            return bx1 + 2 + random.randint(0, 8), bx2 - vw - 2 - random.randint(0, 8)
        if tipo == 1:
            return (meio - 20 - vw / 2 + random.randint(-6, 6),
                    meio + 20 - vw / 2 + random.randint(-6, 6))
        return (bx1 + 13.5 + 14 - vw / 2 + random.randint(-6, 6),
                bx2 - 13.5 - 14 - vw / 2 + random.randint(-6, 6))

    def ajustar(x1: float, x2: float, hx: int) -> tuple[float, float]:
        if x1 > x2:
            x1, x2 = x2, x1
        for _ in range(6):
            xs = [x1, x2]
            for i, x in enumerate(xs):
                centro = x + vw / 2
                if abs(centro - hx) < 18:
                    x += (-1 if centro < hx else 1) * (18 - abs(centro - hx))
                    xs[i] = max(lo, min(hi, x))
            x1, x2 = xs
            sep = abs((x2 + vw / 2) - (x1 + vw / 2))
            if sep >= 36:
                break
            falta = 36 - sep + 0.5
            d1, d2 = abs(x1 + vw / 2 - hx), abs(x2 + vw / 2 - hx)
            if d1 >= d2:
                x1 += (-1 if x1 < x2 else 1) * falta
            else:
                x2 += (1 if x2 > x1 else -1) * falta
            x1, x2 = max(lo, min(hi, x1)), max(lo, min(hi, x2))
        return x1, x2

    for tipo, nome in enumerate(["pontas", "centro", "terços"]):
        pior_sep, pior_dist = 999, 999
        for hx in range(109, 202):
            for _ in range(200):
                x1, x2 = ajustar(*posicoes(tipo), hx)
                pior_sep = min(pior_sep, abs((x2 + vw / 2) - (x1 + vw / 2)))
                pior_dist = min(pior_dist, min(abs(x1 + vw / 2 - hx),
                                               abs(x2 + vw / 2 - hx)))
        print(f"  {nome:7s}: separação mínima {pior_sep:.1f} px | distância mínima ao coração {pior_dist:.1f} px")

    # Cobertura: dois agrupamentos com giro máximo de 14 graus.
    largura_giro = 7 * math.cos(math.radians(14)) + 50 * math.sin(math.radians(14))
    print(f"\n[cobertura] 2 agrupamentos com giro de 14° = ~{2 * largura_giro:.0f} px "
          f"de 98 px ({2 * largura_giro / 98 * 100:.0f}% < 40%)")


def validar_video_cutscene() -> None:
    """Vídeo da animação: depois da queda em RoomTeachers_1, antes da fala em rm_inicio."""
    video = RAIZ / "datafiles/design_sem_nome.mp4"
    if not video.is_file() or video.stat().st_size < 1000:
        raise RuntimeError("o vídeo da animação não está em datafiles/design_sem_nome.mp4")
    yyp = carregar_json(RAIZ / "printizin2meajuda_corrigido.yyp")
    if not any(f.get("name") == "design_sem_nome.mp4" for f in yyp.get("IncludedFiles", [])):
        raise RuntimeError("o vídeo não está registrado como Included File no .yyp")

    cena = (RAIZ / "scripts/scr_cena_teachers/scr_cena_teachers.gml").read_text(encoding="utf-8")
    queda = "[cutscene_player_fall_out, 0.3, sfxFall]"
    video_acao = '[cutscene_play_video, "design_sem_nome.mp4"]'
    ida = "[cutscene_goto_room, rm_inicio, 193, 408, \"\"]"
    if queda not in cena or video_acao not in cena or ida not in cena:
        raise RuntimeError("a cena teachers_livro perdeu a queda, o vídeo ou a ida para rm_inicio")
    if not (cena.index(queda) < cena.index(video_acao) < cena.index(ida)):
        raise RuntimeError("o vídeo não está entre a queda e a chegada ao mundo da história")

    acoes = (RAIZ / "scripts/scr_cutscene_actions/scr_cutscene_actions.gml").read_text(encoding="utf-8")
    if "function cutscene_play_video" not in acoes or "video_open(_file)" not in acoes:
        raise RuntimeError("falta a ação que abre/toca o vídeo")
    if ("function cutscene_video_set_16_9" not in acoes
            or "function cutscene_video_restore_aspect" not in acoes
            or "cutscene_video_set_16_9();" not in acoes
            or "cutscene_video_restore_aspect();" not in acoes):
        raise RuntimeError("a troca 4:3 -> 16:9 -> 4:3 do vídeo não está ligada")
    desenho = (RAIZ / "objects/obj_cutscene/Draw_0.gml").read_text(encoding="utf-8")
    limpeza = (RAIZ / "objects/obj_cutscene/CleanUp_0.gml").read_text(encoding="utf-8")
    if "video_draw()" not in desenho or "video_close()" not in limpeza:
        raise RuntimeError("o vídeo não é desenhado ou não é fechado ao trocar de sala")
    if "cutscene_video_restore_aspect();" not in limpeza:
        raise RuntimeError("a proporção 4:3 não volta se a sala mudar durante o vídeo")
    print("[ok] vídeo da animação: queda -> vídeo 16:9 -> volta 4:3 no gameplay")


def validar_fase_aldeia_roda() -> None:
    """Fase das frutas curativas, escolha do Alferes e roda do Itagibe."""
    efeitos = {
        "effect_fruta_maracuja": 5,
        "effect_fruta_caju": 6,
        "effect_fruta_cacau": 8,
        "effect_fruta_cupuacu": 10,
        "effect_fruta_abacaxi": 12,
    }
    novos_scripts = [
        *efeitos,
        "scr_dialogo_indigena_paje", "scr_dialogo_indigena_cacadora",
        "scr_dialogo_indigena_crianca", "scr_dialogo_indigena_guardi",
        "scr_dialogo_alferes", "scr_dialogo_roda",
    ]
    novos_objetos = ["ObjMonsterMoncoes", "obj_roda_visual"]
    novas_rooms = ["rm_aldeia_indigena_vazia", "rm_roda_itagibe"]

    yyp = (RAIZ / "printizin2meajuda_corrigido.yyp").read_text(encoding="utf-8")
    for nome in novos_scripts + novos_objetos + novas_rooms:
        if f'"name":"{nome}"' not in yyp:
            raise RuntimeError(f"recurso da fase não registrado no .yyp: {nome}")
    for nome in novas_rooms:
        if f'"roomId":{{"name":"{nome}"' not in yyp:
            raise RuntimeError(f"room não está no RoomOrderNodes: {nome}")
    print("[ok] fase da aldeia/roda registrada no .yyp e no RoomOrderNodes")

    # Cura: efeito,HP e inventário reconhecendo o efeito.
    uso = (RAIZ / "scripts/scr_inventory_use/scr_inventory_use.gml").read_text(encoding="utf-8")
    for nome, hp in efeitos.items():
        codigo = (RAIZ / "scripts" / nome / f"{nome}.gml").read_text(encoding="utf-8")
        if f"apply_heal_to_player({hp});" not in codigo:
            raise RuntimeError(f"{nome} não cura {hp} PV")
        if f'"{nome}"' not in uso:
            raise RuntimeError(f"item_is_heal() não reconhece {nome}")

    item = (RAIZ / "scripts/scr_dialogo_item/scr_dialogo_item.gml").read_text(encoding="utf-8")
    frutas = {
        "item_fruta_maracuja": "spr_maracuja",
        "item_fruta_caju": "spr_caju",
        "item_fruta_cacau": "spr_cacau",
        "item_fruta_cupuacu": "spr_cupuacu_eu_acho",
        "item_fruta_abacaxi": "spr_abacaxi",
    }
    for text_id, sprite in frutas.items():
        if f'case "{text_id}":' not in item or "scr_inventory_add(" not in item:
            raise RuntimeError(f"falta o diálogo de coleta de {text_id}")
        if sprite not in item:
            raise RuntimeError(f"{text_id} não usa o sprite {sprite}")
    print("[ok] 5 frutas curativas: efeito, HP, sprite e item_is_heal()")

    # Rotas explícitas: o prefixo "ind" não resolve por convenção.
    game_text = (RAIZ / "scripts/scr_game_text/scr_game_text.gml").read_text(encoding="utf-8")
    for rota in [
        "ind_paje_frutas", "ind_cacadora_frutas", "ind_crianca_frutas",
        "ind_guardi_dilema", "alferes_missao", "roda_aviso",
        "scr_dialogo_indigena_paje", "scr_dialogo_indigena_cacadora",
        "scr_dialogo_indigena_crianca", "scr_dialogo_indigena_guardi",
        "scr_dialogo_alferes", "scr_dialogo_roda",
    ]:
        if rota not in game_text:
            raise RuntimeError(f"rota ausente em scr_game_text: {rota}")
    print("[ok] diálogos indígenas e da escolha têm scripts separados e rotas explícitas")

    # Instâncias na aldeia: 4 interlocutores + 5 frutas com UID único.
    aldeia = carregar_json(RAIZ / "rooms/rm_aldeia_indigena/rm_aldeia_indigena.yy")
    insts = [i for camada in aldeia["layers"] for i in (camada.get("instances") or [])]
    fala = [i for i in insts if i["objectId"]["name"] == "obj_speakblock"]
    colhe = [i for i in insts if i["objectId"]["name"] == "obj_item_coletavel"]
    if {fala[i]["%Name"] for i in range(len(fala))} != {
        "inst_A1000001", "inst_A1000002", "inst_A1000003", "inst_A1000004"
    }:
        raise RuntimeError("aldeia não tem os 4 speakblocks indígenas")
    uids = []
    for instancia in colhe:
        nome = instancia["%Name"]
        codigo = RAIZ / "rooms/rm_aldeia_indigena" / f"InstanceCreationCode_{nome}.gml"
        texto = codigo.read_text(encoding="utf-8") if codigo.exists() else ""
        uid = re.search(r'item_uid\s*=\s*"([^"]+)"', texto)
        if not uid or uid.group(1) in uids:
            raise RuntimeError(f"fruta da aldeia sem item_uid único: {nome}")
        uids.append(uid.group(1))
    if len(colhe) != 5:
        raise RuntimeError("aldeia deve ter 5 frutas colhíveis")
    print("[ok] aldeia: 4 indígenas interativos e 5 frutas com UIDs distintos")

    # Vila vazia: clonada sem as 12 pessoas e sem falas.
    vazia = carregar_json(RAIZ / "rooms/rm_aldeia_indigena_vazia/rm_aldeia_indigena_vazia.yy")
    Graficos = {a.get("%Name") for camada in vazia["layers"] for a in (camada.get("assets") or [])}
    pessoas = {
        "graphic_68AB8C1A", "graphic_613606A5", "graphic_310BDE26", "graphic_688AE759",
        "graphic_2CECBBA2", "graphic_6B4852FA", "graphic_54C50421", "graphic_E8BC8ED",
        "graphic_3921FF44", "graphic_37CF282F", "graphic_46CAE348", "graphic_5D383F68",
    }
    if Graficos & pessoas:
        raise RuntimeError("a vila clonada ainda mostra pessoas indígenas")
    insts_vazia = [i for camada in vazia["layers"] for i in (camada.get("instances") or [])]
    if any(i["objectId"]["name"] == "obj_speakblock" for i in insts_vazia):
        raise RuntimeError("a vila vazia ainda tem interlocutores")
    if not (RAIZ / "rooms/rm_aldeia_indigena_vazia/InstanceCreationCode_inst_44975551.gml").is_file():
        raise RuntimeError("o warp de saída da vila vazia perdeu o Creation Code")
    print("[ok] vila vazia: 12 pessoas removidas e warp preservado")

    # Roda: o IDE manteve o círculo de spr_copa e o Itagibe; as instâncias
    # geradas por código (obj_roda_visual / Moncoes) foram descartadas nele.
    roda = carregar_json(RAIZ / "rooms/rm_roda_itagibe/rm_roda_itagibe.yy")
    objs_roda = {i["objectId"]["name"] for camada in roda["layers"]
                 for i in (camada.get("instances") or [])}
    for preciso in ["ObjMonsterItagibe", "obj_warpClick"]:
        if preciso not in objs_roda:
            raise RuntimeError(f"a roda não tem {preciso}")
    sprites_roda = {a.get("spriteId", {}).get("name") for camada in roda["layers"]
                    for a in (camada.get("assets") or [])}
    if "spr_copa" not in sprites_roda:
        raise RuntimeError("a roda perdeu o círculo de spr_copa salvo no IDE")
    moncoes = (RAIZ / "objects/ObjMonsterMoncoes/Create_0.gml").read_text(encoding="utf-8")
    if moncoes.index('enemy_id = "MonstroDasMocoes";') > moncoes.index("event_inherited();"):
        raise RuntimeError("enemy_id do mini-boss deve vir antes de event_inherited()")
    dano = (RAIZ / "scripts/scr_damage_calculator/scr_damage_calculator.gml").read_text(encoding="utf-8")
    if 'case "MonstroDasMocoes":' not in dano or "obj_rh_en_monstro_das_mocoes" not in dano:
        raise RuntimeError("o ID do mini-boss não aponta para o inimigo RH certo")
    print("[ok] roda: Itagibe + círculo spr_copa + batalha RH do Monstro das Monções")

    # Escolha persistente e efeitos no fechamento da caixa.
    alferes = (RAIZ / "scripts/scr_dialogo_alferes/scr_dialogo_alferes.gml").read_text(encoding="utf-8")
    for trecho in ['scr_option("Entregar os indígenas"', 'scr_option("Recusar e defender a aldeia"',
                   '"alferes_escolha_entregar"', '"alferes_escolha_recusar"',
                   '"entregar_indigenas"', '"recusar_entrega"']:
        if trecho not in alferes:
            raise RuntimeError(f"a escolha do Alferes perdeu: {trecho}")
    caixa = (RAIZ / "objects/obj_textbox/Draw_0.gml").read_text(encoding="utf-8")
    if 'case "entregar_indigenas":' not in caixa or "room_goto(rm_aldeia_indigena_vazia);" not in caixa:
        raise RuntimeError("entregar os indígenas não leva à vila vazia")
    if 'case "recusar_entrega":' not in caixa or "room_goto(rm_roda_itagibe);" not in caixa:
        raise RuntimeError("recusar a entrega não leva à roda")
    fade = (RAIZ / "objects/obj_fade/Other_7.gml").read_text(encoding="utf-8")
    if "target_room == rm_aldeia_indigena" not in fade or "rm_aldeia_indigena_vazia" not in fade:
        raise RuntimeError("os warps para a aldeia não respeitam a escolha")
    missao = (RAIZ / "scripts/scr_dialogo_colonizador_primeiro_encontro/"
              "scr_dialogo_colonizador_primeiro_encontro.gml").read_text(encoding="utf-8")
    if "Alferes Joaquim de Albuquerque" not in missao or "a Oeste" not in missao:
        raise RuntimeError("a missão do colonizador 1 não aponta para o Alferes a Oeste")

    save = (RAIZ / "scripts/scr_save_system/scr_save_system.gml").read_text(encoding="utf-8")
    for flag in ["indigenas_entregues", "dilema_respondido", "roda_aviso_visto",
                 "ind_paje1", "ind_cacadora1", "ind_crianca1", "ind_guardi1"]:
        if f'"{flag}"' not in save or not re.search(rf"global\.{flag}\s*=\s*false;", save):
            raise RuntimeError(f"flag da fase não salva/reseta: {flag}")
    print("[ok] escolha do Alferes: opções, teleporte, persistência e missão conectada")


def validar_sequencia_escolha() -> None:
    """Itagibe -> paje -> reencontro com o Alferes -> escolha; Rodapé e warps."""
    save = (RAIZ / "scripts/scr_save_system/scr_save_system.gml").read_text(encoding="utf-8")
    for funcao in ["function dilema_itagibe_vencido()",
                   "function dilema_paje_revisitado()",
                   "function dilema_preparado_para_reencontro()",
                   "function dilema_pode_ser_escolhido()"]:
        if funcao not in save:
            raise RuntimeError(f"falta a função de progresso: {funcao}")
    flags = ["missao_reconhecimento_dada", "ind_paje_pos_itagibe", "colonizador_reencontro"]
    for flag in flags:
        if f'"{flag}"' not in save or f"global.{flag} = false;" not in save:
            raise RuntimeError(f"flag da sequência não salva/reseta: {flag}")
    settings = (RAIZ / "objects/obj_settings/Create_0.gml").read_text(encoding="utf-8")
    for flag in flags:
        if f'global.{flag} = false;' not in settings:
            raise RuntimeError(f"flag da sequência sem init em obj_settings: {flag}")
    print("[ok] sequência: funções de progresso, flags salvas/resetadas/iniciadas")

    # O primeiro colonizador só encaminha ao Alferes; quem dá a missão é o da Praia Oeste.
    colonizador = (RAIZ / "scripts/scr_dialogo_colonizador_primeiro_encontro/"
                   "scr_dialogo_colonizador_primeiro_encontro.gml").read_text(encoding="utf-8")
    if "Alferes Joaquim de Albuquerque" not in colonizador or "a Oeste" not in colonizador:
        raise RuntimeError("o primeiro colonizador não manda falar com o Alferes a Oeste")
    if "reconhecer os povos naturais" in colonizador or "scr_option(" in colonizador:
        raise RuntimeError("a missão/escolha não pode ficar no primeiro colonizador")

    alferes = (RAIZ / "scripts/scr_dialogo_alferes/scr_dialogo_alferes.gml").read_text(encoding="utf-8")
    for trecho in ["Sua missão é reconhecer os povos naturais destas terras.",
                   "capacitá-los à civilização", "história do Brasil",
                   "global.missao_reconhecimento_dada = true;",
                   "dilema_preparado_para_reencontro()",
                   "global.colonizador_reencontro = true;",
                   'scr_option("Entregar os indígenas", "alferes_escolha_entregar")',
                   'scr_option("Recusar e defender a aldeia", "alferes_escolha_recusar")']:
        if trecho not in alferes:
            raise RuntimeError(f"a missão/escolha do Alferes perdeu: {trecho}")
    paje = (RAIZ / "scripts/scr_dialogo_indigena_paje/scr_dialogo_indigena_paje.gml").read_text(encoding="utf-8")
    if "global.ind_paje_pos_itagibe = true;" not in paje or "dilema_itagibe_vencido()" not in paje:
        raise RuntimeError("o paje não confirma a segunda conversa pós-Itagibe")
    print("[ok] missão no Alferes: Itagibe -> paje -> reencontro na Praia Oeste -> escolha")

    # Rodapé/Rasiel: cede o ENTER aos NPCs e comenta cada etapa da missão.
    party = (RAIZ / "scripts/scr_party/scr_party.gml").read_text(encoding="utf-8")
    for trecho in ["function companion_interaction_blocked()", "function companion_dialogue_id()",
                   "is_companion = true;", 'return "rasiel_pos_itagibe";', 'return "rasiel_pos_paje";',
                   'return "rasiel_reencontro";']:
        if trecho not in party:
            raise RuntimeError(f"o companion perdeu: {trecho}")
    speak = (RAIZ / "objects/obj_speakblock/Step_0.gml").read_text(encoding="utf-8")
    if "companion_interaction_blocked()" not in speak or "companion_dialogue_id()" not in speak:
        raise RuntimeError("o speakblock ainda não usa a fala dinâmica do Rodapé")
    desenho = (RAIZ / "objects/obj_speakblock/Draw_0.gml").read_text(encoding="utf-8")
    if "companion_interaction_blocked()" not in desenho:
        raise RuntimeError("o Rodapé ainda desenha o ENTER em cima dos NPCs")
    texto = (RAIZ / "scripts/scr_game_text/scr_game_text.gml").read_text(encoding="utf-8")
    for caso in ["rasiel_praia", "rasiel_aldeia", "rasiel_roda", "rasiel_missao",
                 "rasiel_pos_itagibe", "rasiel_pos_paje", "rasiel_reencontro",
                 "rasiel_pos_recusa", "rasiel_pos_entrega"]:
        if f'case "{caso}":' not in texto:
            raise RuntimeError(f"falta a fala contextual do Rodapé: {caso}")
    print("[ok] Rodapé: cede ENTER aos NPCs e fala conforme a missão")

    # Warps alterados pela escolha e pelas rooms da aldeia/roda.
    def instancias_de(nome: str):
        dados = carregar_json(RAIZ / "rooms" / nome / f"{nome}.yy")
        return [i for camada in dados["layers"] for i in (camada.get("instances") or [])]

    def codigo_de(nome: str, iid: str) -> str:
        arquivo = RAIZ / "rooms" / nome / f"InstanceCreationCode_{iid}.gml"
        if not arquivo.is_file():
            raise RuntimeError(f"{nome}/{iid} sem Creation Code")
        inst = next(i for i in instancias_de(nome) if i.get("%Name") == iid)
        if not inst.get("hasCreationCode"):
            raise RuntimeError(f"{nome}/{iid} não está marcado com hasCreationCode")
        return arquivo.read_text(encoding="utf-8")

    entrada = codigo_de("rm_praia_oeste", "inst_F1A00011")
    if "target_room = rm_roda_itagibe;" not in entrada:
        raise RuntimeError("o warp da praia não aponta para a roda")
    if not any(i.get("%Name") == "inst_F1A00011" for i in instancias_de("rm_praia_oeste")):
        raise RuntimeError("a praia não tem mais o warp de entrada da roda")
    if "target_room = rm_praia_oeste;" not in codigo_de("rm_roda_itagibe", "inst_R1000005"):
        raise RuntimeError("a saída da roda não volta ao Alferes na praia")
    if not any(i.get("%Name") == "inst_R1000006" for i in instancias_de("rm_roda_itagibe")):
        raise RuntimeError("a roda não tem o warp para a aldeia depois do Itagibe")
    if "target_room = rm_aldeia_indigena;" not in codigo_de("rm_roda_itagibe", "inst_R1000006"):
        raise RuntimeError("o warp da roda não leva ao paje na aldeia")
    if "target_room = rm_caminho_dps_dus_indiu;" not in codigo_de("rm_aldeia_indigena", "inst_43626FAE"):
        raise RuntimeError("a aldeia não tem a saída sul para o caminho da caravela")
    # obj_warp/obj_warp1 têm visible=false: o IDE esconde as instâncias e o
    # jogador não vê o aviso de ENTER. A aldeia principal usa obj_warpClick.
    for nome, iid in [("rm_aldeia_indigena", "inst_44975551"),
                      ("rm_aldeia_indigena", "inst_43626FAE"),
                      ("rm_aldeia_indigena_vazia", "inst_44975551"),
                      ("rm_aldeia_indigena_vazia", "inst_793EB18F"),
                      ("rm_roda_itagibe", "inst_R1000006")]:
        inst = next((i for i in instancias_de(nome) if i.get("%Name") == iid), None)
        if inst is None or inst["objectId"]["name"] != "obj_warpClick":
            raise RuntimeError(f"o warp {nome}/{iid} não é visível (obj_warpClick)")
    vazia = codigo_de("rm_aldeia_indigena_vazia", "inst_793EB18F")
    if "target_room = rm_caminho_dps_dus_indiu;" not in vazia:
        raise RuntimeError("a vila vazia não leva ao caminho da caravela")
    if "target_room = rm_praia_oeste;" not in codigo_de("rm_caminho_dps_dus_indiu", "inst_2AD805E1"):
        raise RuntimeError("a extremidade do caminho não volta à praia")
    y = re.search(r"target_y\s*=\s*(\d+)", vazia)
    if not y or int(y.group(1)) > 500:
        raise RuntimeError("o warp da vila vazia nasce fora da sala destino")
    for arquivo in RAIZ.glob("rooms/**/InstanceCreationCode_*.gml"):
        if re.search(r'target_room\s*=\s*"', arquivo.read_text(encoding="utf-8")):
            raise RuntimeError(f"target_room como string em {arquivo}")
    caixa = (RAIZ / "objects/obj_textbox/Draw_0.gml").read_text(encoding="utf-8")
    if "ObjPlayer.x = 388;" not in caixa or "ObjPlayer.y = 161;" not in caixa:
        raise RuntimeError("a recusa não nasce no ponto da roda usado pelo warp")
    print("[ok] warps: praia->roda->aldeia/praia, aldeia->caminho->praia e recusa na roda")


def validar_colisao_cenario() -> None:
    """O Talai não pode atravessar ocas/árvores da aldeia."""
    party = (RAIZ / "scripts/scr_party/scr_party.gml").read_text(encoding="utf-8")
    for trecho in ["function scenery_wall_ensure_spawn()",
                   "layer_get_id(\"Assets_1\")", "layer_get_all_elements",
                   "layer_get_element_type", "layerelementtype_sprite",
                   "layer_sprite_get_sprite", "spr_oca", "spr_arvore1",
                   "spr_arvore2", "spr_arvore3", "instance_create_depth",
                   "is_scenery_wall = true;", "mask_index   = SprWall;",
                   "image_xscale = _bw / 64;", "image_yscale = _bh / 64;",
                   "array_push(_livres", "point_in_rectangle"]:
        if trecho not in party:
            raise RuntimeError(f"a colisão do cenário perdeu: {trecho}")
    start = (RAIZ / "objects/ObjPlayer/Other_4.gml").read_text(encoding="utf-8")
    if "scenery_wall_ensure_spawn();" not in start:
        raise RuntimeError("o Room Start do player não cria as paredes do cenário")

    # A vila esvaziada precisa da mesma máscara do TalaiB, senão a colisão
    # muda de tamanho depois da escolha da caravela.
    vn = (RAIZ / "scripts/scr_visual_novel/scr_visual_novel.gml").read_text(encoding="utf-8")
    if "case rm_aldeia_indigena_vazia:" not in vn:
        raise RuntimeError("a vila vazia não usa a forma/máscara do TalaiB")

    # Os indígenas ficam em frente às ocas, fora da área recém-bloqueada.
    for iid, y in [("A1000001", 290), ("A1000002", 290),
                   ("A1000003", 360), ("A1000004", 470)]:
        codigo = (RAIZ / "rooms/rm_aldeia_indigena" /
                  f"InstanceCreationCode_inst_{iid}.gml").read_text(encoding="utf-8")
        if not re.search(rf"\by\s*=\s*{y}\s*;", codigo):
            raise RuntimeError(f"o interlocutor {iid} continua em cima da oca")
    print("[ok] colisão: ocas/árvores ganham paredes e NPCs ficam em frente")


def validar_encontro_itagibe() -> None:
    """O caminho da caravela mantém o grupo e a roda dispara a cena do guardião."""
    # O gatilho da roda chega sem Creation Code quando o IDE reescreve a sala.
    gatilho = (RAIZ / "objects/obj_cutscene_trigger/Step_0.gml").read_text(encoding="utf-8")
    for trecho in ['room == rm_roda_itagibe',
                   'scene_id = "mundo_itagibe_encontro";',
                   'cutscene_play(scene_id);']:
        if trecho not in gatilho:
            raise RuntimeError(f"o gatilho da roda perdeu: {trecho}")

    cena = (RAIZ / "scripts/scr_cena_mundo/scr_cena_mundo.gml").read_text(encoding="utf-8")
    for trecho in ['case "mundo_itagibe_encontro":',
                   'save_enemy_defeated("Itagibe")',
                   'instance_find(ObjMonsterItagibe, 0)',
                   '[cutscene_dialogue, "mundo_itagibe_aparece"]',
                   '[cutscene_dialogue, "mundo_itagibe_desafio"]',
                   '[cutscene_battle_encounter, _it, "Itagibe", "mundo_itagibe_encontro"]']:
        if trecho not in cena:
            raise RuntimeError(f"a cena do Itagibe perdeu: {trecho}")

    texto = (RAIZ / "scripts/scr_game_text/scr_game_text.gml").read_text(encoding="utf-8")
    for text_id in ("mundo_itagibe_aparece", "mundo_itagibe_desafio"):
        if f'case "{text_id}":' not in texto:
            raise RuntimeError(f"falta o texto da cena do Itagibe: {text_id}")

    party = (RAIZ / "scripts/scr_party/scr_party.gml").read_text(encoding="utf-8")
    if "room_is_story_world(room)" not in party:
        raise RuntimeError("o Rodapé deixou de acompanhar o Talai fora de rm_inicio")
    print("[ok] Itagibe: gatilho sem Creation Code, cena, falas e batalha conectados")


def validar_monstro_praia() -> None:
    """Mini-boss na praia -> cópias vazias -> falas indígenas diferentes."""
    for nome in ("rm_praia_oeste_vazia", "rm_conecta_caminho_praia_vazia"):
        pasta = RAIZ / "rooms" / nome
        if not (pasta / f"{nome}.yy").is_file():
            raise RuntimeError(f"falta a sala vazia {nome}")
        yyp = (RAIZ / "printizin2meajuda_corrigido.yyp").read_text(encoding="utf-8")
        if f'"name":"{nome}"' not in yyp or f'"roomId":{{"name":"{nome}"' not in yyp:
            raise RuntimeError(f"{nome} não está registrada no .yyp")

    vazia = carregar_json(RAIZ / "rooms/rm_praia_oeste_vazia/rm_praia_oeste_vazia.yy")
    insts = [i for camada in vazia["layers"] for i in (camada.get("instances") or [])]
    if any(i["objectId"]["name"] == "obj_speakblock" or i["%Name"] == "inst_F1A00011"
           for i in insts):
        raise RuntimeError("a praia vazia ainda tem o Alferes ou o warp da roda")
    if any(a.get("%Name") == "graphic_ALFERES01"
           for camada in vazia["layers"] for a in (camada.get("assets") or [])):
        raise RuntimeError("o gráfico do Alferes sobrou na praia vazia")
    codigo = (RAIZ / "rooms/rm_praia_oeste_vazia/"
              "InstanceCreationCode_inst_F1A00005.gml").read_text(encoding="utf-8")
    if "target_room = rm_conecta_caminho_praia_vazia;" not in codigo:
        raise RuntimeError("a praia vazia não leva ao conecta vazio")

    conecta = carregar_json(
        RAIZ / "rooms/rm_conecta_caminho_praia_vazia/rm_conecta_caminho_praia_vazia.yy")
    if any(i["objectId"]["name"] == "obj_speakblock"
           for camada in conecta["layers"] for i in (camada.get("instances") or [])):
        raise RuntimeError("o conecta vazio ainda tem o primeiro colonizador")
    if any(a.get("%Name") == "graphic_45AE7F57"
           for camada in conecta["layers"] for a in (camada.get("assets") or [])):
        raise RuntimeError("o gráfico do colonizador sobrou no conecta vazio")
    codigo = (RAIZ / "rooms/rm_conecta_caminho_praia_vazia/"
              "InstanceCreationCode_inst_F1B00001.gml").read_text(encoding="utf-8")
    if "target_room = rm_praia_oeste_vazia;" not in codigo:
        raise RuntimeError("o conecta vazio não volta à praia vazia")

    party = (RAIZ / "scripts/scr_party/scr_party.gml").read_text(encoding="utf-8")
    for trecho in ["function monstro_mocoes_ensure_spawn()",
                   "if (room != rm_praia_oeste) return false;",
                   "if (!dilema_itagibe_vencido()) return false;",
                   'save_enemy_defeated("MonstroDasMocoes")',
                   "instance_create_depth(620, 250, -100, ObjMonsterMoncoes)",
                   'return "rasiel_pos_moncoes";']:
        if trecho not in party:
            raise RuntimeError(f"o spawn do Monstro das Monções perdeu: {trecho}")
    if "monstro_mocoes_ensure_spawn();" not in (
            RAIZ / "objects/obj_settings/Step_0.gml").read_text(encoding="utf-8"):
        raise RuntimeError("o settings não chama o spawn do mini-boss")

    ctrl = (RAIZ / "objects/obj_rh_battle_controller/Step_0.gml").read_text(encoding="utf-8")
    if 'global.current_enemy_id == "MonstroDasMocoes"' not in ctrl or \
            "global.battle_return_room = rm_praia_oeste_vazia;" not in ctrl:
        raise RuntimeError("a vitória não devolve à praia vazia")
    fade = (RAIZ / "objects/obj_fade/Other_7.gml").read_text(encoding="utf-8")
    if "target_room = rm_praia_oeste_vazia;" not in fade or \
            "target_room = rm_conecta_caminho_praia_vazia;" not in fade:
        raise RuntimeError("o fade não redireciona para as cópias vazias")

    for script in ("paje", "cacadora", "crianca", "guardi"):
        texto = (RAIZ / f"scripts/scr_dialogo_indigena_{script}/"
                        f"scr_dialogo_indigena_{script}.gml").read_text(encoding="utf-8")
        if 'save_enemy_defeated("MonstroDasMocoes")' not in texto:
            raise RuntimeError(f"{script} não tem fala pós-Monstro das Monções")
    if 'case "rasiel_pos_moncoes":' not in (
            RAIZ / "scripts/scr_game_text/scr_game_text.gml").read_text(encoding="utf-8"):
        raise RuntimeError("falta a fala do Rodapé depois do mini-boss")

    monstro = (RAIZ / "objects/ObjMonsterMoncoes/Create_0.gml").read_text(encoding="utf-8")
    if monstro.index('enemy_id = "MonstroDasMocoes";') > monstro.index("event_inherited();"):
        raise RuntimeError("o enemy_id do Monstro das Monções tem de vir antes do inherited")
    print("[ok] Monstro das Monções: praia -> cópias vazias e falas indígenas distintas")


if __name__ == "__main__":
    recursos = validar_json()
    validar_camadas_sprites()
    validar_balanceamento()
    validar_nomes(recursos)
    validar_fundo_batalha()
    validar_projeteis()
    validar_battle_box()
    validar_dialogos()
    validar_companion()
    validar_cena1()
    validar_indicadores_enter()
    validar_forma_talai()
    validar_cena_guarana()
    validar_retorno_batalha()
    validar_fala_savepoint()
    validar_flags_apresentacao()
    validar_anti_loop_warps()
    validar_save_derrotas()
    validar_diagonal_companion()
    validar_video_cutscene()
    validar_sons()
    validar_musica_overworld()
    validar_fase_aldeia_roda()
    validar_sequencia_escolha()
    validar_colisao_cenario()
    validar_encontro_itagibe()
    validar_monstro_praia()
    simular()
