// Desenho padrão do speakblock (NPC, placas e o Rodapé). A pedra do tutorial
// tem sprite_index = -1: o visual dela já está na camada de assets da sala.
if (sprite_index != -1) draw_self();

// Indicador de ENTER em cima de quem pode ser interagido.
if (text_id == "" || !instance_exists(ObjPlayer)) exit;
if (!place_meeting(x, y, ObjPlayer)) exit;

// O Rodapé some com o indicador quando um NPC está ao alcance, para não
// competir com ele (o mesmo teste do Step evita que ele abra a fala primeiro).
if (variable_instance_exists(id, "is_companion") && is_companion
    && companion_interaction_blocked()) exit;

// Centralizado no sprite (ou na máscara, no caso da pedra), não na origem.
draw_interact_hint_self(8);
