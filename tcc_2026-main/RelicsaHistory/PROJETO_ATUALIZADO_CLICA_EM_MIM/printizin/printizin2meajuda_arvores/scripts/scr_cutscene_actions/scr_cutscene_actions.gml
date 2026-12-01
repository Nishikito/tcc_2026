// ---------- helpers ----------
function cutscene_set_dir(_inst, _dir) {
    with (_inst) {
        face = _dir;
        if (variable_instance_exists(id, "sprite")) sprite_index = sprite[_dir];
    }
}

// ---------- player ----------
function cutscene_player_lock() {
    global.dialog_active = true;
    if (instance_exists(ObjPlayer)) { ObjPlayer.image_speed = 0; ObjPlayer.image_index = 0; }
    return true;
}

function cutscene_player_unlock() {
    global.dialog_active = false;
    if (instance_exists(ObjPlayer)) ObjPlayer.image_speed = 1;
    return true;
}

function cutscene_fade_to_room(_room, _x, _y, _next_scene) {
    if (!action_started) {
        action_started = true;
        global.dialog_active = false;
        global.fade_active = true;
        global.pending_scene = _next_scene;
        var _f = instance_create_depth(0, 0, -99999, obj_fade);
        _f.target_x = _x;
        _f.target_y = _y;
        _f.target_room = _room;
    }
    return false;
}

// Trava a câmera centralizada onde o player está (o ponto de pouso)
function cutscene_camera_freeze() {
    var _cam = view_camera[0];
    camera_set_view_target(_cam, noone);
    var _w = camera_get_view_width(_cam), _h = camera_get_view_height(_cam);
    camera_set_view_pos(_cam,
        clamp(ObjPlayer.x - _w / 2, 0, max(0, room_width  - _w)),
        clamp(ObjPlayer.y - _h / 2, 0, max(0, room_height - _h)));
    return true;
}

// Câmera volta a seguir o player
function cutscene_camera_follow_player() {
    camera_set_view_target(view_camera[0], ObjPlayer);
    return true;
}

// O player cai de cima da tela até a posição em que está agora (_grav = aceleração)
function cutscene_player_fall(_grav) {
    if (!action_started) {
        action_started = true;
        target_y = ObjPlayer.y;                                  // onde vai pousar
        ObjPlayer.y = camera_get_view_y(view_camera[0]) - 30;    // começa acima da tela
        timer = 0;                                               // velocidade de queda
        cutscene_set_dir(ObjPlayer, DOWN);
        ObjPlayer.image_speed = 0;
        ObjPlayer.image_index = 0;
    }
    timer += _grav;
    ObjPlayer.y = min(ObjPlayer.y + timer, target_y);
    return (ObjPlayer.y >= target_y);
}

// ---------- tempo e diálogo ----------
function cutscene_wait(_frames) {
    if (!action_started) { action_started = true; timer = _frames; }
    timer--;
    if (timer <= 0) { action_started = false; return true; }
    return false;
}

function cutscene_dialogue(_text_id) {
    if (!action_started) {
        action_started = true;
        create_textbox(_text_id);
    }
    if (!instance_exists(obj_textbox)) { action_started = false; return true; }
    return false;
}

// ---------- movimento em "L" (agora vira o sprite pela direção) ----------
function cutscene_move_axis(_inst, _tx, _ty, _spd, _order) {
    if (!instance_exists(_inst)) return true;

    var _x = _inst.x, _y = _inst.y;
    var _go_x = false, _go_y = false;

    if (_order == "X_FIRST") {
        if (_x != _tx) _go_x = true; else if (_y != _ty) _go_y = true;
    } else {
        if (_y != _ty) _go_y = true; else if (_x != _tx) _go_x = true;
    }

    if (_go_x) {
        var _s = sign(_tx - _x);
        _inst.x += _s * min(_spd, abs(_tx - _x));
        cutscene_set_dir(_inst, (_s > 0) ? RIGHT : LEFT);
    } else if (_go_y) {
        var _s = sign(_ty - _y);
        _inst.y += _s * min(_spd, abs(_ty - _y));
        cutscene_set_dir(_inst, (_s > 0) ? DOWN : UP);
    }

    if (_go_x || _go_y) {
        // andando: o player anima na velocidade proporcional ao movimento (mínimo 0.5), os NPCs na normal
        _inst.image_speed = (_inst.object_index == ObjPlayer) ? max(0.5, _spd / _inst.default_spd) : 1;

        // se for o player, grava o rastro pra party seguir
        if (_inst.object_index == ObjPlayer) array_push(ObjPlayer.pos_history, { x: ObjPlayer.x, y: ObjPlayer.y });
        return false;
    }

    // chegou: para a animação no frame parado
    _inst.image_speed = 0;
    _inst.image_index = 0;
    return true;
}

function cutscene_move_to_player_front(_npc, _dist, _spd, _order) {
    if (!instance_exists(_npc) || !instance_exists(ObjPlayer)) return true;
    if (!action_started) {
        action_started = true;
        target_x = ObjPlayer.x; target_y = ObjPlayer.y;
        switch (ObjPlayer.face) {
            case RIGHT: target_x += _dist; break;
            case LEFT:  target_x -= _dist; break;
            case UP:    target_y -= _dist; break;
            case DOWN:  target_y += _dist; break;
        }
    }
    var _done = cutscene_move_axis(_npc, target_x, target_y, _spd, _order);
    if (_done) cutscene_face_player(_npc);
    return _done;
}

// Treme a câmera por _frames frames (_strength = força em pixels). Depois volta tudo como estava.
function cutscene_screen_shake(_frames, _strength) {
    var _cam = view_camera[0];
    if (!action_started) {
        action_started = true;
        timer = _frames;
        target_x = camera_get_view_x(_cam);          // posição base da câmera
        target_y = camera_get_view_y(_cam);
        shake_target = camera_get_view_target(_cam); // guarda quem a câmera seguia
        camera_set_view_target(_cam, noone);         // solta a câmera pra poder tremer
    }
    timer--;
    if (timer > 0) {
        camera_set_view_pos(_cam,
            target_x + irandom_range(-_strength, _strength),
            target_y + irandom_range(-_strength, _strength));
        return false;
    }
    camera_set_view_pos(_cam, target_x, target_y);
    camera_set_view_target(_cam, shake_target);      // volta a seguir como antes
    return true;
}

// Troca de room NA HORA (sem fade) e deixa uma cutscene pra rodar na room nova
function cutscene_goto_room(_room, _x, _y, _next_scene) {
    global.pending_scene = _next_scene;
    ObjPlayer.x = _x;
    ObjPlayer.y = _y;
    room_goto(_room);
    return true;
}

// O player cai pra fora da tela (a câmera NÃO acompanha) e a ação termina quando ele sai de vista
function cutscene_player_fall_out(_grav, _snd = noone) {
    var _cam = view_camera[0];
    if (!action_started) {
        action_started = true;
        if (_snd != noone) audio_play_sound(_snd, 0, false);   // ex.: sfxFall na queda da RoomTeachers
        timer = 0;                                   // velocidade de queda
        cutscene_set_dir(ObjPlayer, DOWN);
    }
    timer += _grav;
    ObjPlayer.y += timer;
    return (ObjPlayer.y > camera_get_view_y(_cam) + camera_get_view_height(_cam) + 40);
}

function cutscene_move_to_player_back(_npc, _dist, _spd, _order) {
    if (!instance_exists(_npc) || !instance_exists(ObjPlayer)) return true;
    if (!action_started) {
        action_started = true;
        target_x = ObjPlayer.x; target_y = ObjPlayer.y;
        switch (ObjPlayer.face) {
            case RIGHT: target_x -= _dist; break;
            case LEFT:  target_x += _dist; break;
            case UP:    target_y += _dist; break;
            case DOWN:  target_y -= _dist; break;
        }
    }
    return cutscene_move_axis(_npc, target_x, target_y, _spd, _order);
}

// ---------- sprite / direção ----------
function cutscene_change_sprite(_inst, _sprite) {
    if (instance_exists(_inst)) _inst.sprite_index = _sprite;
    return true;
}

function cutscene_face_dir(_inst, _dir) {   // _dir = RIGHT / LEFT / UP / DOWN
    if (instance_exists(_inst)) cutscene_set_dir(_inst, _dir);
    return true;
}

function cutscene_face_player(_npc) {
    if (!instance_exists(_npc) || !instance_exists(ObjPlayer)) return true;
    var _dx = ObjPlayer.x - _npc.x, _dy = ObjPlayer.y - _npc.y;
    var _d = (abs(_dx) > abs(_dy)) ? ((_dx > 0) ? RIGHT : LEFT) : ((_dy > 0) ? DOWN : UP);
    cutscene_set_dir(_npc, _d);
    return true;
}

// ---------- instâncias e flags ----------
function cutscene_create_instance(_x, _y, _obj) {
    instance_create_depth(_x, _y, 0, _obj);
    return true;
}

function cutscene_destroy_instance(_obj) {
    if (instance_exists(_obj)) instance_destroy(_obj);
    return true;
}

function cutscene_set_flag(_name, _value) {
    variable_global_set(_name, _value);
    return true;
}

// ---------- party ----------
function cutscene_start_following(_obj) {
    if (instance_exists(_obj) && instance_exists(ObjPlayer)) party_begin_follow(_obj);
    return true;
}

// Pausa o seguir (mantém o lugar na party). Use antes de mover um seguidor numa cena.
function cutscene_stop_following(_obj) {
    if (instance_exists(_obj)) {
        _obj.is_following = false;
        _obj.image_speed = 0;
        _obj.image_index = 0;
    }
    return true;
}

// Sai da party de vez
function cutscene_leave_party(_obj) {
    if (instance_exists(_obj)) { _obj.is_following = false; party_remove(_obj.object_index); }
    return true;
}

// igual ao cutscene_fade_to_room, mas a tela fica preta um tempo e clareia bem devagar
function cutscene_fade_to_room_slow(_room, _x, _y, _next_scene) {
    if (!action_started) {
        action_started = true;
        global.dialog_active = false;
        global.fade_active = true;
        global.pending_scene = _next_scene;
        var _f = instance_create_depth(0, 0, -99999, obj_fade);
        _f.target_x = _x;
        _f.target_y = _y;
        _f.target_room = _room;
        _f.fade_in_spd = 0.05;   // ~3s pra clarear (padrão é 0.5)
        _f.fade_hold   = 90;     // 1,5s de tela preta antes de clarear
    }
    return false;
}

// deita o player no chão (sprite caído) / levanta de volta
// o 10 alinha o chão: em pé o pé fica 21px abaixo do y, deitado o sprite tem 31px a partir do y
function cutscene_lie_down(_inst) {
    if (instance_exists(_inst)) {
        _inst.sprite_index = SprPlayerDown;
        _inst.image_index = 0;
        _inst.image_speed = 0;
        _inst.y -= 10;
    }
    return true;
}
function cutscene_stand_up(_inst) {
    if (instance_exists(_inst)) {
        _inst.y += 10;
        cutscene_set_dir(_inst, DOWN);
    }
    return true;
}

// treme o personagem por _frames frames (força _s em pixels) e depois volta pro lugar
function cutscene_shake_inst(_inst, _frames, _s) {
    if (!instance_exists(_inst)) return true;
    if (!action_started) { action_started = true; timer = _frames; target_x = _inst.x; target_y = _inst.y; }
    timer--;
    if (timer > 0) {
        _inst.x = target_x + irandom_range(-_s, _s);
        return false;
    }
    _inst.x = target_x;
    _inst.y = target_y;
    action_started = false;
    return true;
}

// move a câmera suavemente até centralizar em (_x, _y)
function cutscene_camera_pan(_x, _y, _frames) {
    var _cam = view_camera[0];
    var _w = camera_get_view_width(_cam), _h = camera_get_view_height(_cam);
    if (!action_started) {
        action_started = true;
        camera_set_view_target(_cam, noone);
        target_x = camera_get_view_x(_cam);
        target_y = camera_get_view_y(_cam);
        timer = 0;
    }
    timer++;
    var _t = clamp(timer / _frames, 0, 1);
    var _e = _t * _t * (3 - 2 * _t);   // começa e termina suave
    var _dx = clamp(_x - _w / 2, 0, max(0, room_width  - _w));
    var _dy = clamp(_y - _h / 2, 0, max(0, room_height - _h));
    camera_set_view_pos(_cam, round(lerp(target_x, _dx, _e)), round(lerp(target_y, _dy, _e)));
    if (_t >= 1) { action_started = false; return true; }
    return false;
}

function cutscene_set_visible(_inst, _vis) {
    if (instance_exists(_inst)) _inst.visible = _vis;
    return true;
}

// explosão centralizada em (_x, _y), por cima de tudo
function cutscene_explode(_x, _y) {
    // objExplosion ainda não existe no projeto: sem ele a cena segue sem a explosão
    var _expl = asset_get_index("objExplosion");
    if (_expl != -1) instance_create_depth(_x, _y, -9999, _expl);
    return true;
}
// tira o Charles da party e do mapa (pra cena poder criá-lo do zero)
function cutscene_reset_charles() {
    party_remove(ObjJanitor);
    if (instance_exists(ObjJanitor)) instance_destroy(ObjJanitor);
    return true;
}

// cria o Charles em (_x, _y), parado (ele ainda não segue)
function cutscene_spawn_charles(_x, _y) {
    party_remove(ObjJanitor);
    if (instance_exists(ObjJanitor)) instance_destroy(ObjJanitor);
    instance_create_depth(_x, _y, 0, ObjJanitor);
    return true;
}
function cutscene_wait_fade() {
    return !instance_exists(obj_fade);
}

// ── Vídeo da animação feita à mão ───────────────────────────────────
// A sala dos professores usa câmera/viewport 4:3 (320x240 -> 1280x960).
// Durante o vídeo trocamos tudo para 16:9 mantendo a mesma largura; ao voltar
// ao gameplay, a função abaixo devolve exatamente o estado anterior.
function cutscene_video_set_16_9() {
    if (video_size_changed) exit;

    var _cam = view_camera[0];
    video_old_view_w = camera_get_view_width(_cam);
    video_old_view_h = camera_get_view_height(_cam);
    video_old_view_x = camera_get_view_x(_cam);
    video_old_view_y = camera_get_view_y(_cam);
    video_old_port_w = view_get_wport(0);
    video_old_port_h = view_get_hport(0);
    video_old_surf_w = surface_get_width(application_surface);
    video_old_surf_h = surface_get_height(application_surface);
    video_old_win_w = window_get_width();
    video_old_win_h = window_get_height();
    video_old_win_x = window_get_x();
    video_old_win_y = window_get_y();

    var _w = (video_old_win_w > 0) ? video_old_win_w : video_old_port_w;
    var _h = round(_w * 9 / 16);
    var _vw = video_old_view_w;
    var _vh = round(_vw * 9 / 16);

    window_set_size(_w, _h);
    surface_resize(application_surface, _w, _h);
    view_set_wport(0, _w);
    view_set_hport(0, _h);
    camera_set_view_size(_cam, _vw, _vh);
    window_center();

    video_size_changed = true;
}

function cutscene_video_restore_aspect() {
    if (!video_size_changed) exit;

    var _cam = view_camera[0];
    camera_set_view_size(_cam, video_old_view_w, video_old_view_h);
    camera_set_view_pos(_cam, video_old_view_x, video_old_view_y);
    view_set_wport(0, video_old_port_w);
    view_set_hport(0, video_old_port_h);
    surface_resize(application_surface, video_old_surf_w, video_old_surf_h);
    window_set_size(video_old_win_w, video_old_win_h);
    window_set_position(video_old_win_x, video_old_win_y);

    video_size_changed = false;
}

// Toca o arquivo da pasta Included Files em tela cheia e só termina quando ele
// acabar (ou quando o player apertar ENTER, depois de 0,5 s).
function cutscene_play_video(_file = "design_sem_nome.mp4") {
    if (!action_started) {
        action_started = true;
        video_active = true;
        video_wait_frames = 0;
        cutscene_video_set_16_9();
        video_open(_file);
        video_enable_loop(false);
        video_set_volume(1);
    }
    video_wait_frames++;

    var _status = video_get_status();
    var _dur   = video_get_duration();
    var _pos   = video_get_position();
    var _done  = false;

    // video_get_position() vem em milissegundos (video_get_duration() também).
    if (_status == video_status_playing && _dur > 0 && _pos >= _dur - 100) _done = true;
    // Em algumas plataformas o vídeo fecha sozinho ao terminar.
    if (_status == video_status_closed && video_wait_frames > 10) _done = true;
    // Se o arquivo não abrir, não trava a cutscene para sempre (~90 s de folga).
    if (video_wait_frames > room_speed * 90) _done = true;
    if (video_wait_frames > room_speed / 2 && keyboard_check_pressed(vk_enter)) _done = true;

    if (_done) {
        video_close();
        video_active = false;
        cutscene_video_restore_aspect();
        action_started = false;
        return true;
    }
    return false;
}

// ── Encontro com o guaraná ──────────────────────────────────────────
// Reposiciona sem animar (alinha o guaraná à coluna do Talai antes da rolagem vertical).
function cutscene_place_at(_inst, _x, _y) {
    if (instance_exists(_inst)) {
        _inst.x = _x;
        _inst.y = _y;
        _inst.image_angle = 0;
    }
    return true;
}

// Rola de onde estava escondido até (_tx,_ty), girando o sprite; para em pé.
function cutscene_roll_to(_inst, _tx, _ty, _spd) {
    if (!instance_exists(_inst)) return true;
    if (!action_started) {
        action_started = true;
        target_x = _tx;
        target_y = _ty;
        var _dist = point_distance(_inst.x, _inst.y, _tx, _ty);
        // uma volta completa no tempo que leva para chegar
        _inst.roll_spd = (_dist > 0) ? 360 / max(1, ceil(_dist / max(0.1, _spd))) : 0;
        if (_dist <= 0) {
            _inst.image_angle = 0;
            action_started = false;
            return true;
        }
    }
    var _resto = point_distance(_inst.x, _inst.y, target_x, target_y);
    var _dir   = point_direction(_inst.x, _inst.y, target_x, target_y);
    var _passo = min(_spd, _resto);
    _inst.x += lengthdir_x(_passo, _dir);
    _inst.y += lengthdir_y(_passo, _dir);
    _inst.image_angle += _inst.roll_spd;
    if (_resto - _passo <= 0.5) {
        _inst.x = target_x;
        _inst.y = target_y;
        _inst.image_angle = 0;
        action_started = false;
        return true;
    }
    return false;
}

// Dispara a transição de batalha de RH com o inimigo que está no mapa.
// _scene_id é opcional: se a batalha vier de uma cena "once", a derrota libera a cena.
function cutscene_battle_encounter(_enemy, _enemy_id, _scene_id = "") {
    global.battle_scene_id = _scene_id;
    if (!instance_exists(obj_battle_transition)) {
        // Struct obrigatório: o Create da transição lê enemy/enemy_id_value antes da linha seguinte.
        instance_create_depth(0, 0, -50000, obj_battle_transition, {
            enemy: _enemy,
            enemy_id_value: _enemy_id
        });
    }
    return true;
}