// Gatilho movido de sala pode perder o creation code no IDE e chegar aqui com
// scene_id vazio. Nunca chamar variable_struct_set com nome vazio (erro fatal).
if (scene_id == "") {
    // Recupera o encontro do guaraná (corredor) e do Itagibe (roda) nas salas
    // onde eles existem; qualquer outro gatilho sem ID é descartado em vez de
    // quebrar o jogo. O IDE reapaga Creation Codes, então o fallback fica aqui.
    if (room == rm_inicio || room == rm_corredor_pra_praia) {
        scene_id = "mundo_guarana_encontro";
        once = true;
    } else if (room == rm_roda_itagibe) {
        scene_id = "mundo_itagibe_encontro";
        once = true;
    } else {
        instance_destroy();
        exit;
    }
}

if (once && variable_struct_exists(global.scenes_done, scene_id)) { instance_destroy(); exit; }
if (global.dialog_active || global.fade_active || global.cutscene_active || global.math_battle_active) exit;
if (!place_meeting(x, y, ObjPlayer)) exit;
if (interact && !keyboard_check_pressed(vk_enter)) exit;

if (once) variable_struct_set(global.scenes_done, scene_id, true);
cutscene_play(scene_id);