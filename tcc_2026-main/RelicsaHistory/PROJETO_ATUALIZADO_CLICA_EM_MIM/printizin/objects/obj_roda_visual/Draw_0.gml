// Círculo concêntrico no chão da sala circular da caravela.
draw_set_circle_precision(64);

draw_set_color($3A2E1B);
draw_circle(x, y, raio, false);

draw_set_color($B8912F);
draw_circle(x, y, raio, true);

draw_set_color($5E4A26);
draw_circle(x, y, raio - 20, true);

draw_set_color($D8B44A);
draw_circle(x, y, 20, false);

draw_set_color(c_white);
