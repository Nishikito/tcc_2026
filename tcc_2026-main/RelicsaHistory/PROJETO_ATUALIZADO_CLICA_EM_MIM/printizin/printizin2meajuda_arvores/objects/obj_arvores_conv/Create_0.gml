// As árvores continuam nas camadas de Assets (nada muda de lugar).
// Aqui só guardamos os dados delas para redesenhar as folhas por cima de quem cruzar o sprite.
// Semântica (B): sempre que houver sobreposição, ator fica ABAIXO da copa (parte de cima da árvore)
// e ACIMA do tronco (parte de baixo). Tronco não é redesenhado.
depth = -5000;
arvores = [];
arvores_pronto = false;

// Parte da altura que é COPA (o resto é tronco). Nos sprites de árvore a copa termina em ~58-60%.
proporcao_copa = 0.6;

// Sprites de árvore do jogo (RoomPatio usa SprArvoreV1/sprArvoreV2/sprArvoreV3;
// as demais salas usam spr_arvore1/2/3).
sprites_arvore = [SprArvoreV1, sprArvoreV2, sprArvoreV3, spr_arvore1, spr_arvore2, spr_arvore3];

// Varre TODAS as camadas de assets da sala e guarda só as árvores.
// Chamado no Create, no Room Start (Other_4) e no primeiro Draw (lazy) para não depender
// da ordem de criação do GMS2 (instância antes dos assets da asset layer).
coletar_arvores = function() {
    arvores = [];

    var _camadas = layer_get_all();
    for (var c = 0; c < array_length(_camadas); c++) {
        var _els = layer_get_all_elements(_camadas[c]);
        for (var i = 0; i < array_length(_els); i++) {
            if (layer_get_element_type(_els[i]) != layerelementtype_sprite) continue;
            var _spr = layer_sprite_get_sprite(_els[i]);
            if (array_get_index(sprites_arvore, _spr) < 0) continue;
            if (layer_sprite_get_angle(_els[i]) != 0) continue;

            var _x  = layer_sprite_get_x(_els[i]);
            var _y  = layer_sprite_get_y(_els[i]);
            var _xs = layer_sprite_get_xscale(_els[i]);
            var _ys = layer_sprite_get_yscale(_els[i]);
            var _w  = sprite_get_width(_spr)  * abs(_xs);
            var _h  = sprite_get_height(_spr) * abs(_ys);
            var _y1 = (_ys < 0) ? _y - _h : _y;
            array_push(arvores, {
                spr: _spr, x: _x, y: _y1, xs: _xs, ys: _ys,
                flip: _xs < 0,
                x1: (_xs < 0) ? _x - _w : _x,   // espelhada: o sprite se estende para a esquerda de x
                x2: (_xs < 0) ? _x : _x + _w,
                ycopa: _y1 + _h * proporcao_copa,  // abaixo disso é tronco
                y2: _y1 + _h                              // o "pé" da árvore
            });
        }
    }
    // de trás para frente, pelo pé da árvore
    array_sort(arvores, function(a, b) { return a.y2 - b.y2; });
    arvores_pronto = true;
};

coletar_arvores();

// Redesenha, só na área do ator, só a metade superior (folhas) da árvore.
// Sem gate de "ator atrás": vale sempre que houver sobreposição. Tronco fica sob o ator nativamente.
sobrepor = function(_a) {
    var _s  = _a.sprite_index;
    if (_s < 0) return;
    var _ax1 = _a.x - sprite_get_xoffset(_s) * _a.image_xscale;
    var _ax2 = _ax1 + sprite_get_width(_s) * _a.image_xscale;
    var _ay1 = _a.y - sprite_get_yoffset(_s) * _a.image_yscale;
    var _ay2 = _ay1 + sprite_get_height(_s) * _a.image_yscale;
    var _t0 = min(_ax1, _ax2); _ax2 = max(_ax1, _ax2); _ax1 = _t0;
    _t0 = min(_ay1, _ay2);     _ay2 = max(_ay1, _ay2); _ay1 = _t0;

    for (var i = 0; i < array_length(arvores); i++) {
        var _t = arvores[i];
        var _ix1 = max(_ax1, _t.x1), _ix2 = min(_ax2, _t.x2);
        if (_ix1 >= _ix2) continue;
        var _iy1 = max(_ay1, _t.y), _iy2 = min(_ay2, _t.ycopa);   // só a copa
        if (_iy1 >= _iy2) continue;

        var _kx = abs(_t.xs), _ky = abs(_t.ys);
        var _sy = (_iy1 - _t.y) / _ky, _sh = (_iy2 - _iy1) / _ky;
        if (!_t.flip) {
            draw_sprite_part_ext(_t.spr, 0, (_ix1 - _t.x) / _kx, _sy, (_ix2 - _ix1) / _kx, _sh, _ix1, _iy1, _kx, _ky, c_white, 1);
        } else {
            draw_sprite_part_ext(_t.spr, 0, (_t.x2 - _ix2) / _kx, _sy, (_ix2 - _ix1) / _kx, _sh, _ix2, _iy1, -_kx, _ky, c_white, 1);
        }
    }
};
