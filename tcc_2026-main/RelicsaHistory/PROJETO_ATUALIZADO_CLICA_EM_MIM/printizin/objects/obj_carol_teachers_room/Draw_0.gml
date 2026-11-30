// Como há evento de Draw, precisamos desenhar a Carol explicitamente.
draw_self();

if (!instance_exists(ObjPlayer)) exit;
if (!place_meeting(x + 20, y + 20, ObjPlayer)) exit;

draw_interact_hint_self(10);
