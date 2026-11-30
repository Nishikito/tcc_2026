if (intro_timer > 0) intro_timer--;
if (ui_intro_timer > 0) ui_intro_timer--;

if (talai_hit_timer > 0) talai_hit_timer--;
cursor_timer += UI_CURSOR_BOB_SPEED;   // balanço do cursor (só o tempo; o Draw desenha)

// ── FICHA DO INIMIGO ──────────────────────────────────────────────
// Nome e HP vêm do objeto do inimigo (obj_rh_en_*). Lê aqui, no 1º Step, e não no Create: o inimigo
// nasce de um marcador da room e a ordem dos Creates não é garantida.
if (!enemy_stats_ready) {
    var _e = instance_find(obj_rh_battle_enemy, 0);   // pega também os filhos obj_rh_en_*
    if (_e != noone && variable_instance_exists(_e, "enemy_max_hp")) {
        enemy_name   = _e.enemy_name;
        enemy_max_hp = _e.enemy_max_hp;
        enemy_hp     = enemy_max_hp;
        global.battle_enemy_hp     = enemy_hp;
        global.battle_enemy_max_hp = enemy_max_hp;
        enemy_stats_ready = true;

        // Confirma a música pelo PRÓPRIO inimigo da batalha. O Create do controller
        // roda antes dos Creates da room, então isto corrige qualquer trilha
        // padrão que tenha começado antes do inimigo existir.
        var _track_from_enemy = get_enemy_battle_music(_e);
        if (_track_from_enemy != noone && _track_from_enemy != battle_music_track) {
            audio_stop_sound(battle_music_track);
            battle_music_track = _track_from_enemy;
            if (variable_global_exists("vol_bgm")) audio_sound_gain(battle_music_track, global.vol_bgm, 0);
            battle_music = audio_play_sound(battle_music_track, 10, true);
            battle_music_fade = false;
        }
    }
}

// ── MÚSICA: fade-out quando a batalha acaba (a música PÁRA de vez ao sair da sala: CleanUp) ──
if (!battle_music_fade && (state == BATTLE_STATE.VICTORY || state == BATTLE_STATE.DEFEAT)) {
    battle_music_fade = true;
    if (battle_music != noone) audio_sound_gain(battle_music, 0, 800);
}

switch (state) {

    // ── MENU ──────────────────────────────────────────────────────
    case BATTLE_STATE.MENU:
        if (keyboard_check_pressed(vk_right) || keyboard_check_pressed(global.key_right)) {
            menu_option = (menu_option + 1) % array_length(menu_names);
        }
        if (keyboard_check_pressed(vk_left) || keyboard_check_pressed(global.key_left)) {
            menu_option--;
            if (menu_option < 0) menu_option = array_length(menu_names) - 1;
        }

        if (keyboard_check_pressed(vk_enter) || keyboard_check_pressed(ord("Z"))) {
            switch (menu_option) {
                case 0: // LUTAR → pergunta, ou ataque direto se ainda há rodadas livres
                    if (free_rounds_left > 0) {
                        // Rodada livre: sem pergunta. A média atual faz o papel da nota
                        free_rounds_left--;
                        last_answer_score = global.knowledge_average;
                        attack_damage_max = calculate_player_damage_max(last_answer_score);
                        result_text = "Rodada livre! Média " + string_format(global.knowledge_average, 1, 1)
                                    + " | Dano máx: " + string(attack_damage_max)
                                    + " | Livres: " + string(free_rounds_left);
                        result_timer = result_timer_max;
                        state = BATTLE_STATE.QUESTION_RESULT;
                    } else {
                        current_question = get_random_question();
                        selected_option  = 0;
                        state = BATTLE_STATE.QUESTION;
                    }
                    break;

                case 1: // ITEM → abre a lista de consumíveis (não gasta o turno ainda)
                    item_sel       = 0;
                    item_view_top  = 0;
                    item_msg       = "";
                    item_msg_timer = 0;
                    state = BATTLE_STATE.ITEM_MENU;
                    break;

                case 2: // DEFENDER — reduz dano recebido neste turno
                    is_defending = true;
                    state = BATTLE_STATE.ENEMY_TURN;
                    enemy_turn_timer = enemy_turn_max_time;
                    break;
            }
        }
        break;

    // ── MENU DE ITENS ─────────────────────────────────────────────
    // Lê global.inventory_consumables (o MESMO array do inventário normal),
    // então gastar aqui já reflete lá. Usar um item CONSOME o turno.
    //   Z / Enter → usar   |   X → voltar ao menu (sem gastar turno)
    case BATTLE_STATE.ITEM_MENU:
        if (item_msg_timer > 0) item_msg_timer--;

        var _item_count = array_length(global.inventory_consumables);

        // Voltar
        if (keyboard_check_pressed(ord("X"))) {
            state = BATTLE_STATE.MENU;
            break;
        }

        if (_item_count > 0) {
            // Navegar
            if (keyboard_check_pressed(vk_down) || keyboard_check_pressed(global.key_down)) {
                item_sel = min(item_sel + 1, _item_count - 1);
            }
            if (keyboard_check_pressed(vk_up) || keyboard_check_pressed(global.key_up)) {
                item_sel = max(item_sel - 1, 0);
            }

            // Rolagem: mantém o item selecionado dentro das linhas visíveis
            if (item_sel < item_view_top) {
                item_view_top = item_sel;
            }
            if (item_sel >= item_view_top + item_rows_visible) {
                item_view_top = item_sel - item_rows_visible + 1;
            }

            // Usar
            if (keyboard_check_pressed(vk_enter) || keyboard_check_pressed(ord("Z"))) {
                var _item_chosen = global.inventory_consumables[item_sel];

                // Não gasta cura com HP cheio (mesma regra do inventário normal,
                // estendida ao bolo da cantina, que também cura)
                if (item_is_heal(_item_chosen.effect) && global.hp >= global.max_hp) {
                    item_msg       = "HP já está cheio!";
                    item_msg_timer = 90;
                } else {
                    item_used_name = _item_chosen.name;
                    scr_inventory_use(global.inventory_consumables, item_sel);

                    // Usar item gasta o turno → vai para o turno do inimigo
                    state = BATTLE_STATE.ENEMY_TURN;
                    enemy_turn_timer = enemy_turn_max_time;
                }
            }
        }
        break;

    // ── QUESTÃO ───────────────────────────────────────────────────
    case BATTLE_STATE.QUESTION:
        if (keyboard_check_pressed(vk_down) || keyboard_check_pressed(global.key_down)) {
            selected_option = (selected_option + 1) % 4;
        }
        if (keyboard_check_pressed(vk_up) || keyboard_check_pressed(global.key_up)) {
            selected_option--;
            if (selected_option < 0) selected_option = 3;
        }

        if (keyboard_check_pressed(vk_enter) || keyboard_check_pressed(ord("Z"))) {
            // Registra a resposta e atualiza a média
            last_answer_score = get_answer_score(current_question, selected_option);
            register_answer_score(last_answer_score);
            free_rounds_left = get_free_rounds();   // a nova média define quantas rodadas livres ganha

            // Calcula o dano máximo da barra já com o modificador da nova média
            attack_damage_max = calculate_player_damage_max(last_answer_score);

            // Monta o texto de feedback
            var _mod_label;
            if (get_attack_modifier() >= 1.0) {
                _mod_label = "↑ Bônus de ataque!";
            } else {
                _mod_label = "↓ Penalidade de ataque.";
            }
            result_text = "Média: " + string_format(global.knowledge_average, 1, 1)
                        + " (" + get_knowledge_label() + ")  "
                        + _mod_label
                        + "  |  Dano máx: " + string(attack_damage_max)
                        + (free_rounds_left > 0 ? "  |  Livres: " + string(free_rounds_left) : "");

            result_timer = result_timer_max;
            state = BATTLE_STATE.QUESTION_RESULT;
        }
        break;

    // ── RESULTADO DA QUESTÃO (caixa de diálogo inferior) ─────────
    case BATTLE_STATE.QUESTION_RESULT:
        result_timer--;
        if (result_timer <= 0) {
            // Configura o minigame com o dano máximo calculado
            attack_state     = 0;
            attack_bar_speed = ATTACK_BAR_SPEED;

            // Trilha: mesmas contas que o Draw usa para a caixa (GUI 320 de largura)
            attack_lane_x1  = 4 + 8;
            attack_lane_x2  = (display_get_gui_width() - 4) - 8;
            attack_target_x = attack_lane_x1 + 48;
            attack_bar_x    = attack_lane_x2;

            // Zona escalada pela média: reaproveita o mesmo modificador do dano
            // (1.3 se média > 5, 0.7 caso contrário). Uma fonte só, sem duplicar.
            var _zmod = get_attack_modifier();
            attack_zone_perfect = ATTACK_ZONE_PERFECT * _zmod;
            attack_zone_great   = ATTACK_ZONE_GREAT   * _zmod;
            attack_zone_ok      = ATTACK_ZONE_OK      * _zmod;

            attack_result_text = "";
            attack_damage    = 0;
            state = BATTLE_STATE.ATTACK_MINIGAME;
        }
        break;

    // ── MINIGAME DE ATAQUE ────────────────────────────────────────
    // A barra desliza até o jogador apertar (ou chegar ao fim da trilha).
    // Quando isso acontece, a LÓGICA é resolvida aqui (UMA vez) e a batalha
    // passa para ATTACK_ANIM, que só mostra o resultado visualmente.
    case BATTLE_STATE.ATTACK_MINIGAME:
        attack_bar_x -= attack_bar_speed;

        if (keyboard_check_pressed(vk_enter) || keyboard_check_pressed(ord("Z"))) {
            attack_state = 1;

            var _dist = abs(attack_bar_x - attack_target_x);
            var _ratio = 0.0; // 0 = miss, 1 = perfect

            if (_dist <= attack_zone_perfect) {
                attack_result_text = "PERFEITO!!";
                _ratio = 1.0;
            } else if (_dist <= attack_zone_great) {
                attack_result_text = "ÓTIMO!";
                _ratio = 0.75;
            } else if (_dist <= attack_zone_ok) {
                attack_result_text = "OK";
                _ratio = 0.4;
            } else {
                attack_result_text = "ERROU";
                _ratio = 0.0;
            }

            // Dano proporcional ao acerto × dano máximo já modificado pela média
            attack_damage = round(attack_damage_max * _ratio);

            // ── LÓGICA DO DANO: acontece AQUI, uma única vez ──────
            // (a mudança de estado abaixo impede este bloco de rodar de novo)
            if (instance_exists(obj_rh_battle_enemy)) {
                enemy_hp = apply_damage_to_enemy(enemy_hp, attack_damage);
                global.battle_enemy_hp = enemy_hp;
            }

            // ── Entrega para a animação (só visual) ───────────────
            anim_timer       = 0;
            anim_swing       = true;
            anim_hit         = (attack_damage > 0);
            anim_impact_done = false;
            anim_end_frame   = 0; // definido no impacto
            state = BATTLE_STATE.ATTACK_ANIM;

        } else if (attack_bar_x <= attack_lane_x1) {
            // Barra chegou ao fim sem o jogador apertar: erro, sem golpe.
            attack_state       = 1;
            attack_result_text = "ERROU";
            attack_damage      = 0;

            anim_timer       = 0;
            anim_swing       = false;
            anim_hit         = false;
            anim_impact_done = false;
            anim_end_frame   = ANIM_MISS_HOLD_DURATION;
            state = BATTLE_STATE.ATTACK_ANIM;
        }
        break;

    // ── ANIMAÇÃO DE ATAQUE ────────────────────────────────────────
    // Nenhuma entrada do jogador é lida aqui: é isso que bloqueia
    // novas ações. NENHUM dano é calculado aqui: só tempo e visual.
    //   frame 0 .. ANIM_ATTACK_WINDUP_FRAMES   → Talai prepara (recua)
    //   frame ANIM_ATTACK_WINDUP_FRAMES        → orbe sai do livro e VIAJA
    //   até ANIM_ATTACK_DURATION               → orbe chega ao inimigo
    //   frame ANIM_ATTACK_DURATION             → IMPACTO (dispara 1 vez)
    //   depois                                 → reação do inimigo + número de dano
    //   anim_end_frame                         → próximo estado
    case BATTLE_STATE.ATTACK_ANIM:
        anim_timer++;

        // Momento do impacto
        if (anim_swing && !anim_impact_done && anim_timer >= ANIM_ATTACK_DURATION) {
            anim_impact_done = true;

            if (anim_hit) {
                // Liga a reação visual no inimigo (ele mesmo desliga ao zerar o timer)
                with (obj_rh_battle_enemy) {
                    hit_duration = ANIM_ENEMY_HIT_DURATION;
                    hit_timer    = ANIM_ENEMY_HIT_DURATION;
                }
                anim_end_frame = ANIM_ATTACK_DURATION
                               + max(ANIM_ENEMY_HIT_DURATION,
                                     ANIM_DAMAGE_DELAY + ANIM_DAMAGE_DISPLAY_DURATION);
            } else {
                anim_end_frame = ANIM_ATTACK_DURATION + ANIM_MISS_HOLD_DURATION;
            }
        }

        // Fim da animação → mesmo fluxo que já existia depois do minigame
        if (anim_end_frame > 0 && anim_timer >= anim_end_frame) {
            with (obj_rh_battle_enemy) hit_timer = 0; // garante que o inimigo volta ao normal

            // Verifica vitória antes de passar o turno
            if (enemy_hp <= 0) {
                state = BATTLE_STATE.VICTORY;
            } else {
                state = BATTLE_STATE.ENEMY_TURN;
                enemy_turn_timer = enemy_turn_max_time;
                menu_option = 0;
            }
        }
        break;

    // ── TURNO DO INIMIGO ──────────────────────────────────────────
    case BATTLE_STATE.ENEMY_TURN:
        // O tempo do turno só corre com a Battle Box 100% aberta: a animação de
        // abertura não "come" o tempo de jogo do jogador.
        if (!instance_exists(obj_rh_battle_box) || obj_rh_battle_box.is_open) {
            enemy_turn_timer--;
        }

        // ── TRONO VAZIO ────────────────────────────────────────────
        // Só ele usa o controller isolado. Os outros inimigos seguem com os
        // patterns antigos em obj_rh_battle_enemy, sem nenhuma alteração.
        if (instance_exists(obj_rh_en_trono_vazio)) {
            // Teclas de teste (temporárias): F1..F4 forçam o ataque, F5..F7 o nível.
            // Removê-las depois não afeta a sequência normal.
            if (keyboard_check_pressed(vk_f1)) { trono_test_attack = 1; trono_test_level = 1; }
            if (keyboard_check_pressed(vk_f2)) { trono_test_attack = 2; trono_test_level = 1; }
            if (keyboard_check_pressed(vk_f3)) { trono_test_attack = 3; trono_test_level = 1; }
            if (keyboard_check_pressed(vk_f4)) { trono_test_attack = 4; trono_test_level = 1; }
            if (keyboard_check_pressed(vk_f5)) trono_test_level = 1;
            if (keyboard_check_pressed(vk_f6)) trono_test_level = 2;
            if (keyboard_check_pressed(vk_f7)) trono_test_level = 3;

            if (!trono_attack_spawned) {
                trono_attack_spawned = true;

                var _attack = 0;
                var _level  = 1;
                if (trono_test_attack > 0) {
                    // Modo teste consome a escolha para não repetir no turno seguinte.
                    _attack = trono_test_attack;
                    _level  = trono_test_level;
                    trono_test_attack = 0;
                } else {
                    var _next = scr_trono_next_attack(trono_last_attack, trono_last_level);
                    _attack = _next.attack;
                    _level  = _next.level;
                }
                trono_last_attack = _attack;
                trono_last_level  = _level;

                var _ac = instance_create_depth(0, 0, 0, obj_trono_attack_controller);
                _ac.attack_id = _attack;
                _ac.level     = _level;
            }

            // ── TICK DOS ATAQUES ────────────────────────────────────
            // Chamado daqui (e não do Step dos objetos novos) porque o evento
            // Step deles não roda de forma confiável neste projeto.
            if (instance_exists(obj_trono_attack_controller)) {
                trono_tick_controller(instance_find(obj_trono_attack_controller, 0));
            }
            with (obj_trono_coroa)     trono_tick_coroa(id);
            with (obj_trono_fragmento) trono_tick_fragmento(id);
            with (obj_trono_espada)    trono_tick_espada(id);
            with (obj_trono_corte)     trono_tick_corte(id);

            // O controller se destrói quando o último projétil some: fechamos o
            // turno na hora em vez de esperar os 300 frames antigos.
            if (!instance_exists(obj_trono_attack_controller)) {
                enemy_turn_timer = 0;
            }
        }

        // Morte imediata: HP chegou a 0 durante o turno → não espera o timer.
        // (o coração só se mexe no ENEMY_TURN, então sair do estado já o congela)
        if (global.hp <= 0) {
            // Instrumentação Fase 0: toda limpeza em massa informa o motivo (via RH_DEBUG).
            with (obj_rh_battle_bullet) {
                rh_debug_destroy("limpeza: HP do coração zerou");
                instance_destroy();
            }
            item_used_name = "";
            is_defending   = false;
            trono_attack_spawned = false;
            state = BATTLE_STATE.DEFEAT;
            break;
        }

        if (enemy_turn_timer <= 0) {
            // Instrumentação Fase 0: fim de turno também é uma destruição com motivo.
            with (obj_rh_battle_bullet) {
                rh_debug_destroy("limpeza: fim do turno (300 frames)");
                instance_destroy();
            }
            // O controller não é filho de bullet, então precisa ser limpo à parte.
            if (instance_exists(obj_trono_attack_controller)) {
                instance_destroy(obj_trono_attack_controller);
            }
            trono_attack_spawned = false;
            item_used_name = ""; // limpa a mensagem do item usado neste turno
            is_defending   = false; // a defesa vale só para ESTE turno
            if (global.hp <= 0) {
                state = BATTLE_STATE.DEFEAT;
            } else {
                state = BATTLE_STATE.MENU;
                menu_option = 0;
            }
        }
        break;

    // ── VITÓRIA ───────────────────────────────────────────────────
    case BATTLE_STATE.VICTORY:
    if (keyboard_check_pressed(vk_enter) || keyboard_check_pressed(ord("Z"))) {
        global.battle_result = "victory";
        global.dialog_active = false; // ← garante input normal ao voltar

        // O HP com que o Talai terminou a batalha É o HP que ele mantém.
        // pre_battle_hp = 0 desliga a restauração do HP "de antes da batalha" no ObjPlayer.
        global.pre_battle_hp = 0;

        // Marca inimigo como derrotado
        if (!variable_global_exists("defeated_enemies")) {
            global.defeated_enemies = [];
        }
        var _already = false;
        for (var i = 0; i < array_length(global.defeated_enemies); i++) {
            if (global.defeated_enemies[i] == global.current_enemy_id) {
                _already = true;
                break;
            }
        }
        if (!_already) array_push(global.defeated_enemies, global.current_enemy_id);

        // A cena "once" que originou a luta também fica concluída, para não
        // disparar de novo ao voltar / carregar o jogo.
        if (variable_global_exists("battle_scene_id") && global.battle_scene_id != "") {
            if (!variable_global_exists("scenes_done")) global.scenes_done = {};
            variable_struct_set(global.scenes_done, global.battle_scene_id, true);
            global.battle_scene_id = "";
        }

        // Volta para onde a batalha começou. O ObjPlayer precisa ser recriado
        // pelo obj_settings (muitas salas não têm um no editor).
        global.battle_return_room = global.pre_battle_room;

        // O Monstro das Monções é vencido na praia: a praia e o caminho que
        // vêm depois passam a ser as cópias vazias (como a vila na entrega).
        if (global.current_enemy_id == "MonstroDasMocoes") {
            global.battle_return_room = rm_praia_oeste_vazia;
        }
        global.battle_return_x    = global.pre_battle_x;
        global.battle_return_y    = global.pre_battle_y;
        global.battle_return_face = global.pre_battle_face;
        global.battle_return_pending = true;
        room_goto(global.battle_return_room);
    }
    break;

case BATTLE_STATE.DEFEAT:
    if (keyboard_check_pressed(vk_enter) || keyboard_check_pressed(ord("Z"))) {
        global.battle_result  = "defeat";
        global.dialog_active  = false;

        // Volta ao ÚLTIMO SAVEPOINT usado (não ao local da batalha), com HP cheio.
        global.battle_return_room = global.last_savepoint_room;
        global.battle_return_x    = global.last_savepoint_x;
        global.battle_return_y    = global.last_savepoint_y;
        global.battle_return_face = global.last_savepoint_face;
        global.battle_return_pending = true;

        // O Create do ObjPlayer não pode devolver o player ao ponto da batalha.
        global.pre_battle_hp = 0;
        global.pre_battle_x  = 0;
        global.pre_battle_y  = 0;
        global.hp = global.max_hp;   // savepoint cura (SAVE_HEAL_ON_SAVE)

        // Se a batalha veio de uma cutscene "once", deixa ela tocar de novo.
        if (variable_global_exists("battle_scene_id") && global.battle_scene_id != "") {
            if (variable_struct_exists(global.scenes_done, global.battle_scene_id)) {
                variable_struct_remove(global.scenes_done, global.battle_scene_id);
            }
            global.battle_scene_id = "";
        }

        room_goto(global.battle_return_room);
    }
    break;
}