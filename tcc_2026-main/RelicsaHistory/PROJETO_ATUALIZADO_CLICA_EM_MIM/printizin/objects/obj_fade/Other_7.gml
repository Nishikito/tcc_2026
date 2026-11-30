// Depois de entregar os indígenas ao Alferes, qualquer warp para a aldeia
// leva à cópia vazia (sem os gráficos de pessoas). As coordenadas de destino
// continuam as mesmas: as duas rooms têm o mesmo layout.
if (!variable_global_exists("indigenas_entregues")) global.indigenas_entregues = false;
if (global.indigenas_entregues && target_room == rm_aldeia_indigena) {
	target_room = rm_aldeia_indigena_vazia;
}

// Depois de vencer o Monstro das Monções na praia, praia e conecta viram
// as cópias vazias. Cobre também os warps antigos que ainda apontam para
// as salas originais (caminho da caravela, por exemplo).
if (save_enemy_defeated("MonstroDasMocoes")) {
	if (target_room == rm_praia_oeste) target_room = rm_praia_oeste_vazia;
	else if (target_room == rm_conecta_caminho_praia) target_room = rm_conecta_caminho_praia_vazia;
}

room_goto(target_room)

ObjPlayer.x = target_x
ObjPlayer.y = target_y

image_speed = -0.5