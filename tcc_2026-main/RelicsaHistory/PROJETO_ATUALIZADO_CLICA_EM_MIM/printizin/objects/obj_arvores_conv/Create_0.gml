// As árvores continuam nas camadas de Assets (nada muda de lugar).
// Aqui só guardamos os dados delas para redesenhar as folhas por cima de quem cruzar o sprite.
// Semântica (B): sempre que houver sobreposição, ator fica ABAIXO das folhas (metade superior)
// e ACIMA do tronco (metade inferior). Tronco não é redesenhado.
depth = -5000;
arvores = [];
arvores_pronto = false;

// Varre Assets_2 e Assets_1 e guarda só as árvores (SprArvoreV1 / sprArvoreV2 / sprArvoreV3).
// Chamado no Create, no Room Start (Other_4) e no primeiro Draw (lazy) para não depender
// da ordem de criação do GMS2 (instância antes dos assets da asset layer).
coletar_arvores = function() {
    arvores = [];

    var _camadas = ["Assets_2", "Assets_1"];
    for (var c = 0; c < array_length(_camadas); c++) {
        if (!layer_exists(_camadas[c])) continue;
        var _els = layer_get_all_elements(_camadas[c]);
        for (var i = 0; i < array_length(_els); i++) {
            if (layer_get_element_type(_els[i]) != layerelementtype_sprite) continue;
            var _spr = layer_sprite_get_sprite(_els[i]);
            if (_spr != SprArvoreV1 && _spr != sprArvoreV2 && _spr != sprArvoreV3) continue;

            var _x = layer_sprite_get_x(_els[i]);
            var _y = layer_sprite_get_y(_els[i]);
            var _flip = layer_sprite_get_xscale(_els[i]) < 0;
            var _w = sprite_get_width(_spr);
            var _h = sprite_get_height(_spr);
            array_push(arvores, {
                spr: _spr, x: _x, y: _y, flip: _flip,
                x1: _flip ? _x - _w : _x,    // espelhada: o sprite se estende para a esquerda de x
                x2: _flip ? _x : _x + _w,
                ymid: _y + _h / 2,           // metade exata da altura: folhas (acima) / tronco (abaixo)
                y2: _y + _h                  // o "pé" da árvore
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
        var _iy1 = max(_ay1, _t.y), _iy2 = min(_ay2, _t.ymid);   // só metade superior (folhas)
        if (_iy1 >= _iy2) continue;

        if (!_t.flip) {
            draw_sprite_part(_t.spr, 0, _ix1 - _t.x, _iy1 - _t.y, _ix2 - _ix1, _iy2 - _iy1, _ix1, _iy1);
        } else {
            draw_sprite_part_ext(_t.spr, 0, _t.x - _ix2, _iy1 - _t.y, _ix2 - _ix1, _iy2 - _iy1, _ix2, _iy1, -1, 1, c_white, 1);
        }
    }
};
