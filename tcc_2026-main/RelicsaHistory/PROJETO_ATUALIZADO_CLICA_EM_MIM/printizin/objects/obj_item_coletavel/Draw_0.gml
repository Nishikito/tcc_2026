draw_self();

// Indicador de ENTER — aparece só quando o jogador chega perto
if (no_alcance) {
    draw_interact_hint_self(8 + dsin(float_timer * 1.5));
}