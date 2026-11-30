// Estrela balançando
draw_sprite(sprite_index, 0, x, y + round(sin(bob_timer) * 2));

// Dica de ENTER quando o Talai está perto (mesmo indicador dos outros objetos)
if (near_player) {
    draw_interact_hint_self(8 + round(sin(bob_timer) * 2));
}
