// Mini-boss da caravela no mapa: persegue o jogador na roda e inicia a batalha
// RH do Monstro das Monções (ficha em obj_rh_en_monstro_das_mocoes).
// enemy_id precisa vir ANTES de event_inherited(): o pai checa derrotados com ele.
enemy_id = "MonstroDasMocoes";
event_inherited();

// Mesma escala dos outros monstros do mapa: altura ~48 px.
var _s = 48 / sprite_get_height(sprite_index);
image_xscale = _s;
image_yscale = _s;
