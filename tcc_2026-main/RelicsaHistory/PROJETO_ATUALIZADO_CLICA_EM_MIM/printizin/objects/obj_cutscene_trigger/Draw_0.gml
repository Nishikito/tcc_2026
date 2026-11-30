// Gatilhos que exigem ENTER (interact == true) mostram o indicador ao pisar neles.
// Gatilhos com interact == false continuam invisíveis e disparam só ao encostar.
if (!interact || scene_id == "" || !instance_exists(ObjPlayer)) exit;
if (!place_meeting(x, y, ObjPlayer)) exit;

draw_interact_hint_self(8);
