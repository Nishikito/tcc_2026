var _s = id;
var _alvo = text_id;
var _companion = variable_instance_exists(id, "is_companion") && is_companion;

// O Rodapé/Rasiel é um speakblock que segue o jogador. Ele NÃO pode roubar o
// ENTER dos NPCs: se houver outro interlocutor ao alcance, quem fala é ele.
// Quando não há ninguém por perto, a fala é escolhida pelo contexto da missão.
if (_companion) {
	if (companion_interaction_blocked()) exit;
	_alvo = companion_dialogue_id();
}

if place_meeting(x,y,ObjPlayer) and keyboard_check_pressed(vk_enter) and !global.dialog_active and _alvo != "" {
	create_textbox(_alvo);
	global.dialog_active = true;
}
