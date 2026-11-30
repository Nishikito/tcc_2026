accept_key = keyboard_check_pressed(vk_enter);
var _box_alive = true;   // para não desenhar a dica na caixa que acabou de fechar

// A fonte e o alinhamento precisam ser refixados TODO frame: este objeto
// desenha primeiro (depth muito negativo) e outros objetos podem trocar o
// estado de desenho antes da próxima passada.
draw_set_font(global.font_main);
draw_set_valign(fa_top);
draw_set_halign(fa_left);

textbox_x = camera_get_view_x(view_camera[0]);
// Caixa colada na borda inferior da view (antes ficava 144px do topo).
textbox_y = camera_get_view_y(view_camera[0]) + camera_get_view_height(view_camera[0]) - textbox_height;

//---------------------------setup-----------------------------------------//
if setup == false
{
    setup = true;
    draw_set_font(global.font_main);
    draw_set_valign(fa_top);
    draw_set_halign(fa_left);

    //loop through the pages
    for (var p = 0; p < page_number; p++)
    {
        //find how many characters are on each page and store that number in the "text_length" array
        text_length[p] = string_length(text[p]);

	    //get the x position for the textbox	
		
			//character on the left
			text_x_offset[p] = 80;
			portrait_x_offset[p] = 8;

			//np character
			if speaker_sprite[p] = noone{
	        text_x_offset[p] = 60;
			}

			// Sprite GRANDE de visual novel: Talai fica à esquerda (texto começa em 80); o companion à direita (texto em 8)
			if (speaker_large_sprite[p] != noone) {
				text_x_offset[p] = (speaker_side[p] == -1) ? 8 : 80;
			}
			
			
			
		for(var c = 0; c < text_length[p]; c++){
	
			var _char_pos = c+1;
			
			//store individual character in char array
			char[c,p] = string_char_at(text[p], _char_pos);
			
			//get the current width of the line
			var _txt_up_to_char = string_copy(text[p], 1, _char_pos);
			var _current_txt_w = string_width(_txt_up_to_char) - string_width(char[c,p]);
			
			//get the last free space
			if char[c,p] == " " {last_free_space = _char_pos+1};
			
			//get the line breaks
			if (_current_txt_w - line_break_offset[p] > line_width)
			{
			    line_break_pos[line_break_num[p], p] = last_free_space;
			    line_break_num[p]++;
			    var _txt_up_to_last_space = string_copy(text[p], 1, last_free_space - 1);
			    var _last_free_space_string = string_char_at(text[p], last_free_space);
			    line_break_offset[p] = string_width(_txt_up_to_last_space) - string_width(_last_free_space_string);
			}
		}
		
		//getting each character coordinates
		for(var c = 0; c < text_length[p]; c++){
			var _char_pos = c+1;
			var _txt_x = textbox_x + text_x_offset[p] + border;
			var _txt_y = textbox_y + border;
			//get the current width of the line
			var _txt_up_to_char = string_copy(text[p], 1, _char_pos);
			var _current_txt_w = string_width(_txt_up_to_char) - string_width(char[c,p]);
			var _txt_line = 0;
			
			//compensate for string braks
			for (var lb = 0; lb < line_break_num[p]; lb++)
			{
			    // if the current looping character is after a line break
			    if (_char_pos >= line_break_pos[lb, p])
			    {
			        var _str_copy = string_copy(text[p], line_break_pos[lb, p], _char_pos - line_break_pos[lb, p]);
			        _current_txt_w = string_width(_str_copy);

			        // record the "line" this character should be on
			        _txt_line = lb + 1; // +1 since lb starts at 0
			    }
			}
			
			char_x[c,p]= _txt_x + _current_txt_w;
			char_y[c,p]= _txt_y + _txt_line*line_sep;
		}
    }
    draw_char = 0;
    exit;
}

//---------------------------typing the text-------------------------------//
if text_pause_timer <=0{
	if draw_char < text_length[page]
	{
	    draw_char += text_spd;
	    draw_char = clamp(draw_char, 0, text_length[page]);
		var _check_char = string_char_at(text[page], draw_char);
		if _check_char =="." || _check_char== "?" || _check_char == "!" || _check_char== ","{
			text_pause_timer = text_pause_time;
			}
		else{
		    //typing sound
		    if snd_count < snd_delay_array[page]{ 
		        snd_count++;
		    }else{
		        snd_count = 0;
		        audio_play_sound(snd[page], 8, false);
		    }
		}
	}
}else{
	text_pause_timer--;
}

//---------------------------flip through pages----------------------------//
if accept_key
{
    //if the typing is done
    if draw_char == text_length[page]
    {
        //next page
        if page < page_number - 1
        {
            page++;
            draw_char = 0;
        }
        //destroy textbox OR go to option
        else
        {
            if option_number > 0 {
                audio_play_sound(sfxSelect, 0, false);
                create_textbox(option_link_id[option_pos]);
                _box_alive = false;
                instance_destroy();
            } else {
                global.dialog_active = false;
                global.dialog_ended = true;
                if (global.after_dialog_action != "") {
                    switch(global.after_dialog_action) {
                        case "battle_carol":
                            global.previous_room = room;
                            room_goto(rm_math_battle);
                            break;

                        // Escolha do Alferes: a vila fica vazia e o Talai segue vivo.
                        case "entregar_indigenas":
                            global.warp_suppressed = true;
                            if (instance_exists(ObjPlayer)) {
                                ObjPlayer.x = 22;
                                ObjPlayer.y = 159;
                            }
                            room_goto(rm_aldeia_indigena_vazia);
                            break;

                        // Recusa: vai para a roda do Itagibe/Monstro das Monções.
                        // (388,161) é o mesmo ponto usado pelo warp da praia.
                        case "recusar_entrega":
                            global.warp_suppressed = true;
                            if (instance_exists(ObjPlayer)) {
                                ObjPlayer.x = 388;
                                ObjPlayer.y = 161;
                            }
                            room_goto(rm_roda_itagibe);
                            break;
                    }
                    global.after_dialog_action = "";
                    _box_alive = false;
                    instance_destroy();
                    exit; 
                }

                process_carol_cutscene();

                _box_alive = false;
                instance_destroy();
            }
        }
    }
    //if not done typing
    else
    {
        draw_char = text_length[page];
    }
}

//---------------------------draw the textbox--------------------------------//
var _txtb_x = textbox_x + text_x_offset[page];
var _txtb_y = textbox_y;

txtb_img += txtb_img_spd;	
txtb_spr_w = sprite_get_width(txtb_spr[page]);
txtb_spr_h = sprite_get_height(txtb_spr[page]);

//draw the speaker
if speaker_sprite[page] != noone{
	sprite_index = speaker_sprite[page];
	if draw_char == text_length[page]{image_index = 0};
	var _speaker_x = textbox_x + portrait_x_offset[page];
	if (speaker_side[page] == -1) { _speaker_x += sprite_width }

	// draw the speaker
	draw_sprite_ext(txtb_spr[page], txtb_img, textbox_x + portrait_x_offset[page], textbox_y, sprite_width/txtb_spr_w, sprite_height/txtb_spr_h, 0, c_white, 1);
	draw_sprite_ext(sprite_index, image_index, _speaker_x, textbox_y, speaker_side[page], 1, 0, c_white, 1);

}

// sprite grande de visual novel (atrás da caixa, ancorado no pé da tela)
if (speaker_large_sprite[page] != noone) {
	var _lspr = speaker_large_sprite[page];
	var _vcam = view_camera[0];
	var _lw   = sprite_get_width(_lspr);
	var _lh   = sprite_get_height(_lspr);
	var _esc  = speaker_side[page];   // -1 = retrato à direita (Rasiel), virado para a esquerda
	var _lx   = (_esc == -1) ? camera_get_view_x(_vcam) + camera_get_view_width(_vcam) - _lw + 6
	                        : camera_get_view_x(_vcam) + 2;
	// Com origem no canto, espelhar faz o sprite crescer para a esquerda:
	// desloca para manter o retrato na mesma faixa da tela.
	if (_esc == -1) _lx += _lw;
	draw_sprite_ext(_lspr, 0, _lx, camera_get_view_y(_vcam) + camera_get_view_height(_vcam) - _lh,
	                _esc, 1, 0, c_white, 1);
}

//back of the textbox
draw_sprite_ext(txtb_spr[page], txtb_img, _txtb_x, _txtb_y, textbox_width/txtb_spr_w, textbox_height/txtb_spr_h, 0, c_white, 1)

//----------------------------options----------------------------//
if draw_char == text_length[page] && page == page_number - 1 && option_number > 0
{
	//option select
	var _old_option_pos = option_pos;
	option_pos += keyboard_check_pressed(ord("S")) - keyboard_check_pressed(ord("W"));
	option_pos = clamp(option_pos, 0, option_number - 1);

	// Toca som quando muda de opção
	if (_old_option_pos != option_pos) {
	    audio_play_sound(sfxSwitch, 0, false);
	}

	// Caixas de opção: largura e ALTURA calculadas pelo texto, com quebra de
	// linha (o texto antigo era uma linha só e vazava da caixinha).
	// fnt_dialogo tem 8px: 10px de linha já dá respiro sem deixar a caixa gigante.
	var _op_line_h = 10;
	var _op_pad_x  = 3;
	var _op_pad_y  = 2;
	var _op_gap    = 2;
	var _op_x      = _txtb_x + 10;
	var _op_avail  = camera_get_view_width(view_camera[0]) - (_op_x - textbox_x) - 24;
	if (_op_avail < 80) _op_avail = 80;

	// 1ª passada: quebra cada opção em linhas e mede a altura da caixa.
	var _op_lines   = [];
	var _op_heights = [];
	var _op_total   = 0;
	for (var op = 0; op < option_number; op++)
	{
		var _raw = string(option[op]);
		var _lines = [""];
		var _cur = "";
		var _len = string_length(_raw);
		for (var c = 1; c <= _len; c++)
		{
			var _ch = string_char_at(_raw, c);
			if (_ch == "\n") {
				array_push(_lines, _cur);
				_cur = "";
				continue;
			}
			var _test = _cur + _ch;
			if (string_width(_test) > _op_avail && string_length(_cur) > 0) {
				array_push(_lines, _cur);
				_cur = _ch;
			} else {
				_cur = _test;
			}
		}
		array_push(_lines, _cur);
		if (array_length(_lines) > 1 && _lines[array_length(_lines) - 1] == "") {
			array_delete(_lines, array_length(_lines) - 1, 1);
		}
		_op_lines[op] = _lines;
		var _h = array_length(_lines) * _op_line_h + _op_pad_y * 2;
		_op_heights[op] = _h;
		_op_total += _h + _op_gap;
	}
	_op_total -= _op_gap;

	// 2ª passada: desenha de baixo para cima, terminando logo acima da caixa.
	var _op_y = _txtb_y - _op_total - 2;
	for (var op = 0; op < option_number; op++)
	{
		var _lines = _op_lines[op];
		var _h = _op_heights[op];
		var _w = 0;
		for (var l = 0; l < array_length(_lines); l++) {
			_w = max(_w, string_width(_lines[l]));
		}
		_w += _op_pad_x * 2;
		if (_w > _op_avail + _op_pad_x * 2) _w = _op_avail + _op_pad_x * 2;

		draw_sprite_ext(txtb_spr[page], txtb_img, _op_x, _op_y,
		                _w / txtb_spr_w, _h / txtb_spr_h, 0, c_white, 1);

		if (option_pos == op) {
			draw_sprite_ext(spr_textbox_arrow, 0, _txtb_x, _op_y + 1, 0.8, 0.8, 0, c_white, 1);
		}

		for (var l = 0; l < array_length(_lines); l++) {
			draw_text(_op_x + _op_pad_x, _op_y + _op_pad_y + l * _op_line_h, _lines[l]);
		}
		_op_y += _h + _op_gap;
	}
}

//draw the text

for(var c = 0; c < draw_char; c++){
	//the text
	draw_text(char_x[c, page], char_y[c, page], char[c, page]);
}

// Mesmo símbolo dos objetos do mundo: aparece na caixa enquanto ela espera
// ENTER para avançar a página, confirmar uma escolha ou fechar a fala.
if (_box_alive) {
	var _hint_x = textbox_x + textbox_width - 18;
	var _hint_y = textbox_y + textbox_height - 13;
	draw_interact_hint(_hint_x, _hint_y, 0.6);
}

