if (!arvores_pronto) coletar_arvores();

var _lista = [ObjPlayer, ObjJanitor];
for (var k = 0; k < array_length(_lista); k++) {
    if (!instance_exists(_lista[k])) continue;
    with (_lista[k]) other.sobrepor(id);
}
if (variable_global_exists("companion_inst") && instance_exists(global.companion_inst)) {
    with (global.companion_inst) other.sobrepor(id);
}
