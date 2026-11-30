var _cam = view_camera[0];
var _vx = camera_get_view_x(_cam),     _vy = camera_get_view_y(_cam);
var _vw = camera_get_view_width(_cam), _vh = camera_get_view_height(_cam);

// Vídeo da animação: cobre a tela inteira e não deixa a escuridão passar por cima.
if (video_active) {
    var _frame = video_draw();
    draw_rectangle_color(_vx, _vy, _vx + _vw, _vy + _vh, c_black, c_black, c_black, c_black, false);
    if (_frame[0] == 0 && array_length(_frame) > 1 && surface_exists(_frame[1])) {
        draw_surface_stretched(_frame[1], _vx, _vy, _vw, _vh);
    }
    exit;
}

// Escuridão: tela preta com um "buraco" de luz em volta do player
if (dark_alpha <= 0.001) exit;

if (!surface_exists(dark_surf)) dark_surf = surface_create(_vw, _vh);

surface_set_target(dark_surf);
draw_clear_alpha(c_black, dark_alpha);

if (dark_radius > 0 && instance_exists(ObjPlayer)) {
    var _px = ObjPlayer.x - _vx;
    var _py = ObjPlayer.y - _vy;
    gpu_set_blendmode(bm_subtract);
    draw_set_color(c_white);
    draw_set_alpha(0.25);
    for (var i = 0; i < 4; i++) {                       // 4 círculos empilhados = borda macia
        draw_circle(_px, _py, dark_radius * (1 - i * 0.15), false);
    }
    draw_set_alpha(1);
    gpu_set_blendmode(bm_normal);
}
surface_reset_target();

draw_surface(dark_surf, _vx, _vy);
