// O warp continua invisível; só o indicador aparece quando o player pisa nele.
// Como existe evento de Draw, o sprite padrão NÃO é desenhado.
if (global.warp_suppressed || !instance_exists(ObjPlayer)) exit;
if (!place_meeting(x, y, ObjPlayer)) exit;

draw_interact_hint_self(10);
