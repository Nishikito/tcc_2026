// ══════════════════════════════════════════════════════════════════
// PARTY — seguidores que andam atrás do Talai (ex.: o Charles / ObjJanitor)
// ──────────────────────────────────────────────────────────────────
// Funções usadas pelas cutscenes (scr_cutscene_actions), por scr_cena_janitor e pelo
// ObjJanitor. A party é uma lista GLOBAL de OBJETOS (não de instâncias), então sobrevive à
// troca de sala. Quem segue precisa ter, no Create, as variáveis criadas por party_npc_init().
// ══════════════════════════════════════════════════════════════════

#macro PARTY_FOLLOW_DELAY  14   // quantos passos do player o seguidor fica atrás. MAIOR = mais longe

function party_list() {
    if (!variable_global_exists("party_members")) global.party_members = [];
    return global.party_members;
}

/// O objeto (índice de objeto) está na party?
function party_has(_obj) {
    var _l = party_list();
    for (var i = 0; i < array_length(_l); i++) {
        if (_l[i] == _obj) return true;
    }
    return false;
}

/// Tira o objeto da party e faz as instâncias dele pararem de seguir.
function party_remove(_obj) {
    var _l = party_list();
    for (var i = array_length(_l) - 1; i >= 0; i--) {
        if (_l[i] == _obj) array_delete(_l, i, 1);
    }
    with (_obj) {
        is_following = false;
    }
}

/// Chamada no Create do seguidor. Devolve false se a instância foi destruída (já existe outra).
function party_npc_init() {
    // só pode haver uma instância de cada membro
    if (instance_number(object_index) > 1) {
        instance_destroy();
        return false;
    }
    is_following    = false;
    follow_trail    = [];
    follow_last_px  = 0;
    follow_last_py  = 0;
    follow_dir      = DOWN;
    // se já está na party (voltou de outra sala), continua seguindo
    if (party_has(object_index) && instance_exists(ObjPlayer)) {
        party_begin_follow(id);
    }
    return true;
}

/// Começa a seguir o player (entra na party).
function party_begin_follow(_inst) {
    if (!instance_exists(_inst) || !instance_exists(ObjPlayer)) return false;
    if (!party_has(_inst.object_index)) array_push(party_list(), _inst.object_index);
    with (_inst) {
        is_following   = true;
        follow_trail   = [];
        follow_last_px = ObjPlayer.x;
        follow_last_py = ObjPlayer.y;
    }
    return true;
}

/// Mesma regra de direção usada pelo Talai (ObjPlayer/Step_0):
///   - vertical sozinho  -> UP/DOWN
///   - horizontal sozinho -> LEFT/RIGHT
///   - na diagonal, o HORIZONTAL manda e o vertical só corrige quando ele parou.
/// Antes o seguidor comparava abs(dx) > abs(dy); na diagonal os dois são quase
/// iguais e o sprite alternava a cada frame (flicker).
function follower_face_update(_dx, _dy) {
    if (_dy == 0) {
        if (_dx > 0) follow_dir = RIGHT;
        if (_dx < 0) follow_dir = LEFT;
    }
    if (_dx > 0 && follow_dir == LEFT)  follow_dir = RIGHT;
    if (_dx < 0 && follow_dir == RIGHT) follow_dir = LEFT;
    if (_dx == 0) {
        if (_dy > 0) follow_dir = DOWN;
        if (_dy < 0) follow_dir = UP;
    }
    if (_dy > 0 && follow_dir == UP)   follow_dir = DOWN;
    if (_dy < 0 && follow_dir == DOWN) follow_dir = UP;
}

/// Chamada TODO frame no Step Final (Step_2) do seguidor, depois do player andar.
function party_follower_step() {
    if (!instance_exists(ObjPlayer)) return;
    if (global.dialog_active || global.cutscene_active) return;

    var _px = ObjPlayer.x, _py = ObjPlayer.y;

    // só grava o rastro quando o player se mexeu
    if (_px != follow_last_px || _py != follow_last_py) {
        array_push(follow_trail, [_px, _py]);
        follow_last_px = _px;
        follow_last_py = _py;
    }

    var _moved = false;
    if (array_length(follow_trail) > PARTY_FOLLOW_DELAY) {
        var _p  = follow_trail[0];
        array_delete(follow_trail, 0, 1);
        var _dx = _p[0] - x, _dy = _p[1] - y;

        // Usa o MESMO input do Talai (xspd/yspd) para escolher o sprite. Se o
        // player já parou, aproveita o último passo do rastro para terminar a animação.
        var _ix = ObjPlayer.xspd, _iy = ObjPlayer.yspd;
        if (_ix == 0 && _iy == 0) { _ix = _dx; _iy = _dy; }
        follower_face_update(_ix, _iy);

        x = _p[0];
        y = _p[1];
        sprite_index = sprite[follow_dir];
        _moved = (_dx != 0 || _dy != 0);
    }
    if (_moved) {
        image_speed = 1;
    } else {
        image_speed = 0;
        image_index = 0;
    }
    depth = -bbox_bottom;
}

// ══════════════════════════════════════════════════════════════════
// COMPANION RASIEL / RODAPÉ
// ──────────────────────────────────────────────────────────────────
// Criação centralizada: chamada pelo Room Start do ObjPlayer E pelo retorno de
// batalha no obj_settings. O player recriado após uma luta NÃO dispara Room Start,
// então, sem esta função, o Rodapé sumia até o jogador trocar de sala.
// Usa um obj_speakblock existente como "corpo": o IDE reescreve o .yyp e descarta
// objetos novos, então nenhum resource novo é criado aqui.
function companion_ensure_spawn() {
    if (!variable_global_exists("companion_inst"))    global.companion_inst    = noone;
    if (!variable_global_exists("rodape_intro_done")) global.rodape_intro_done = false;

    var _companion_room = (room == rm_inicio || room_is_story_world(room));
    if (!_companion_room) {
        if (instance_exists(global.companion_inst)) instance_destroy(global.companion_inst);
        global.companion_inst = noone;
        return false;
    }

    // Já existe (ex.: voltou de batalha com o speakblock preservado): não duplica.
    if (instance_exists(global.companion_inst)) return true;
    if (!instance_exists(ObjPlayer)) return false;

    var _px = ObjPlayer.x, _py = ObjPlayer.y;
    var _c = instance_create_depth(_px - 24, _py, -ObjPlayer.bbox_bottom, obj_speakblock);
    with (_c) {
        // Visual do Rodapé/Rasiel (o speakblock é invisível por padrão).
        sprite_index = spr_companionB;
        mask_index   = spr_companionB;
        visible      = true;
        image_speed  = 0;
        image_index  = 0;
        depth        = -bbox_bottom;
        // O Step do speakblock abre a fala com ENTER, mas usa o texto DINÂMICO
        // (companion_dialogue_id) em vez desta string fixa.
        text_id = "rasiel_conversa";
        is_companion = true;   // identifica o Rodapé para não roubar o ENTER dos NPCs

        // Variáveis exigidas pelo scr_party (mesmo rastro do Charles).
        // is_following começa false: a conversa de apresentação vem primeiro.
        is_following    = false;
        follow_trail    = [];
        follow_last_px  = _px;
        follow_last_py  = _py;
        follow_dir      = DOWN;
        sprite[DOWN]    = spr_companionB;
        sprite[UP]      = spr_companionC;
        sprite[RIGHT]   = spr_companionD;
        sprite[LEFT]    = spr_companionE;
    }
    global.companion_inst = _c;

    // Apresentação exclusiva de rm_inicio e UMA ÚNICA VEZ (flag salva no jogo).
    // Agora toca a Cena 1 completa (acordar + Rodapé + tutorial) pela cutscene;
    // o antigo "rodape_intro" fica só como legado. A cutscene, no último passo,
    // chama cutscene_start_following(global.companion_inst).
    if (!global.rodape_intro_done && room == rm_inicio) {
        global.rodape_intro_done = true;
        cutscene_play("mundo_floresta_abertura");
    } else {
        // Já apresentado — ou sala posterior: segue junto sem repetir a conversa.
        party_begin_follow(_c);
    }
    return true;
}

// ── Pedra do tutorial (rm_inicio) ───────────────────────────────────
// A pedra cenográfica (spr_pedrassa em 284,312) ganha uma caixa de interação
// em cima. Reaproveita obj_speakblock, que já está no .yyp — o IDE descarta
// objetos novos criados fora dele. A fala só abre com o player perto + ENTER.
function tutorial_stone_ensure_spawn() {
    if (room != rm_inicio || !instance_exists(ObjPlayer)) return false;

    var _found = false;
    with (obj_speakblock) {
        if (text_id == "cena1_pedra") _found = true;
    }
    if (_found) return true;

    var _p = instance_create_depth(284, 312, -10, obj_speakblock);
    with (_p) {
        text_id      = "cena1_pedra";
        sprite_index = -1;                 // o desenho da pedra já está na sala
        mask_index   = spr_pedrassa;       // contato do tamanho da pedra
        visible      = true;               // necessário para desenhar o ENTER
        image_speed  = 0;
        is_companion = false;
    }
    return true;
}


// ══════════════════════════════════════════════════════════════════
// RODAPÉ / RASIEL — interação com os outros NPCs
// ──────────────────────────────────────────────────────────────────
// O Rodapé é um obj_speakblock que segue o Talai. Sem as duas funções
// abaixo ele concorria com os NPCs pelo mesmo ENTER e só dizia sempre a
// mesma frase ("Vamos em frente"), como se só falasse com o Talai.
// Agora ele cede a vez a qualquer interlocutor por perto e, quando o
// jogador escolhe conversar com ele, comenta a missão e os NPCs da sala.
function companion_interaction_blocked() {
    if (!instance_exists(ObjPlayer)) return true;
    var _bloqueado = false;
    with (obj_speakblock) {
        var _eh_companion = variable_instance_exists(id, "is_companion") && is_companion;
        if (!_eh_companion && text_id != "" && text_id != "rasiel_conversa"
            && place_meeting(x, y, ObjPlayer)) {
            _bloqueado = true;
        }
    }
    return _bloqueado;
}


function companion_dialogue_id() {
    if (!variable_global_exists("dilema_respondido"))       global.dilema_respondido       = false;
    if (!variable_global_exists("indigenas_entregues"))     global.indigenas_entregues     = false;
    if (!variable_global_exists("missao_reconhecimento_dada")) global.missao_reconhecimento_dada = false;
    if (!variable_global_exists("ind_paje_pos_itagibe"))    global.ind_paje_pos_itagibe    = false;
    if (!variable_global_exists("colonizador_reencontro"))  global.colonizador_reencontro  = false;

    if (save_enemy_defeated("MonstroDasMocoes"))                return "rasiel_pos_moncoes";
    if (global.dilema_respondido && global.indigenas_entregues) return "rasiel_pos_entrega";
    if (global.dilema_respondido)                               return "rasiel_pos_recusa";
    if (global.colonizador_reencontro)                          return "rasiel_reencontro";
    if (global.ind_paje_pos_itagibe)                            return "rasiel_pos_paje";
    if (dilema_itagibe_vencido())                               return "rasiel_pos_itagibe";
    if (global.missao_reconhecimento_dada)                      return "rasiel_missao";
    if (room == rm_roda_itagibe)                                return "rasiel_roda";
    if (room == rm_aldeia_indigena || room == rm_aldeia_indigena_vazia) return "rasiel_aldeia";
    if (room == rm_praia_oeste)                                 return "rasiel_praia";
    return "rasiel_conversa";
}


// ══════════════════════════════════════════════════════════════════
// MONSTRO DAS MONÇÕES — mini-boss na Praia Oeste
// ──────────────────────────────────────────────────────────────────
// Quem recusou a entrega fez a caravela mandar o monstro. Ele aparece na
// praia (não na roda, onde fica o Itagibe). Spawn por código porque o IDE
// descarta instâncias novas nos .yy ao reescrever a sala.
function monstro_mocoes_ensure_spawn() {
    if (room != rm_praia_oeste) return false;
    if (!variable_global_exists("dilema_respondido"))   global.dilema_respondido   = false;
    if (!variable_global_exists("indigenas_entregues")) global.indigenas_entregues = false;
    if (!global.dilema_respondido || global.indigenas_entregues) return false;
    // A fala do guardião manda começar pela roda: o Itagibe cai primeiro.
    if (!dilema_itagibe_vencido()) return false;
    if (save_enemy_defeated("MonstroDasMocoes")) return false;
    if (instance_exists(ObjMonsterMoncoes)) return true;
    if (!instance_exists(ObjPlayer)) return false;
    if (global.cutscene_active || instance_exists(obj_battle_transition)) return false;

    // (620,250) fica fora das paredes e das duas extremidades da praia.
    instance_create_depth(620, 250, -100, ObjMonsterMoncoes);
    return true;
}


// ══════════════════════════════════════════════════════════════════
// COLISÃO COM O CENÁRIO DA ALDEIA (ocas e árvores)
// ──────────────────────────────────────────────────────────────────
// As ocas e árvores são gráficos da camada Assets_1, não instâncias:
// place_meeting() do ObjPlayer não os via, então o Talai atravessava/
// desenhava por cima deles. Criamos paredes invisíveis (ObjWall) a partir
// dos próprios gráficos, no Room Start. Nada novo é salvo no .yy: o IDE
// pode reescrever a sala à vontade que as paredes são refeitas ao entrar.
function scenery_wall_ensure_spawn() {
    if (room != rm_aldeia_indigena && room != rm_aldeia_indigena_vazia) return false;

    // Room Start pode rodar de novo ao voltar à sala: limpa as geradas antes.
    with (ObjWall) {
        if (variable_instance_exists(id, "is_scenery_wall") && is_scenery_wall) {
            instance_destroy();
        }
    }

    var _layer = layer_get_id("Assets_1");
    if (_layer == -1) return false;
    var _elementos = layer_get_all_elements(_layer);
    var _n = array_length(_elementos);

    // Pontos que precisam continuar alcançáveis: warps, spawn, NPCs e frutas.
    var _livres = [
        [-7, 96], [310, 1141], [22, 159],
        [500, 400], [560, 560], [680, 700], [900, 800], [1050, 500]
    ];
    if (room == rm_aldeia_indigena) {
        // Na aldeia povoada os indígenas ficam em frente às ocas (y maior).
        array_push(_livres, [628, 290], [716, 290], [926, 360], [765, 470]);
    }

    for (var _i = 0; _i < _n; _i++) {
        var _el = _elementos[_i];
        if (layer_get_element_type(_el) != layerelementtype_sprite) continue;

        var _spr = layer_sprite_get_sprite(_el);
        var _oca = (_spr == spr_oca);
        var _arvore = (_spr == spr_arvore1 || _spr == spr_arvore2 || _spr == spr_arvore3);
        if (!_oca && !_arvore) continue;

        var _x  = layer_sprite_get_x(_el);
        var _y  = layer_sprite_get_y(_el);
        var _sx = layer_sprite_get_xscale(_el);
        var _sy = layer_sprite_get_yscale(_el);
        var _sw = sprite_get_width(_spr)  * _sx;
        var _sh = sprite_get_height(_spr) * _sy;

        var _cx, _cy, _bw, _bh;
        if (_oca) {
            // Bloqueia a estrutura inteira, deixando livre a faixa da entrada.
            _bw = _sw * 0.94;
            _bh = _sh * 0.70;
            _cx = _x + _sw / 2;
            _cy = _y + _bh / 2;
        } else {
            // Só o tronco (base da árvore): a copa pode passar por cima sem
            // transformar a aldeia inteira numa parede.
            _bw = min(22, _sw * 0.32);
            _bh = min(22, _sh * 0.18);
            _cx = _x + _sw / 2;
            _cy = _y + _sh * 0.86;
        }

        var _pode = true;
        for (var _j = 0; _j < array_length(_livres); _j++) {
            var _p = _livres[_j];
            if (point_in_rectangle(_p[0], _p[1],
                    _cx - _bw / 2 - 24, _cy - _bh / 2 - 24,
                    _cx + _bw / 2 + 24, _cy + _bh / 2 + 24)) {
                _pode = false;
                break;
            }
        }
        if (!_pode) continue;

        var _w = instance_create_depth(_cx, _cy, -100, ObjWall);
        with (_w) {
            is_scenery_wall = true;
            mask_index   = SprWall;
            image_xscale = _bw / 64;   // SprWall tem 64x64, origem no centro
            image_yscale = _bh / 64;
        }
    }
    return true;
}


/// Garante 1 único obj_arvores_conv na sala atual (ele redesenha a copa das árvores por cima do
/// player/companion/NPCs, deixando-os na frente do tronco e atrás da copa).
/// Chamado no Room Start do ObjPlayer (que é persistente e não roda Create ao trocar de sala).
function arvores_conv_ensure_spawn() {
    if (instance_exists(obj_arvores_conv)) {
        with (obj_arvores_conv) coletar_arvores();
        return true;
    }
    // Só cria se a sala realmente tiver alguma árvore (evita custo de Draw nas salas internas).
    var _spr = [SprArvoreV1, sprArvoreV2, sprArvoreV3, spr_arvore1, spr_arvore2, spr_arvore3];
    var _camadas = layer_get_all();
    for (var c = 0; c < array_length(_camadas); c++) {
        var _els = layer_get_all_elements(_camadas[c]);
        for (var i = 0; i < array_length(_els); i++) {
            if (layer_get_element_type(_els[i]) != layerelementtype_sprite) continue;
            if (array_get_index(_spr, layer_sprite_get_sprite(_els[i])) < 0) continue;
            instance_create_depth(0, 0, -5000, obj_arvores_conv);
            return true;
        }
    }
    return false;
}
