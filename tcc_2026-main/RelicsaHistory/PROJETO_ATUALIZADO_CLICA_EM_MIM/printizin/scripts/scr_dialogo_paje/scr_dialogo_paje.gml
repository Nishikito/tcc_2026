function scr_dialogo_paje(_text_id){
	if(!variable_global_exists("paje1")){
		global.paje1 = false;
	}

	switch(_text_id){
			case "paje_encontro":
			case "paje_conversa": //text_id usado no speakblock de rm_conecta_caminho_praia
			//se o jogador já falou com o colonizador antes, mostra só a fala fixa
			if(global.paje1 == true){
				scr_text("Sinta-se a vontade para conhecer a aldeia");
				break;
			}
			//primeira vez falando com ele
			scr_text("Quem é você? Não parece com ninguém daqui, cara amarela.");
			scr_text("");
			scr_text("Que dissestes? Não logrei ouvir-vos.");
			scr_text("A-ah, é....", "talaiB-preocupado");
			scr_text("Desculpa senhor... E-eu entrei no barco sem q-querer, eu queria te ajudar com as viagens de caravela!", "talaiB-preocupado");
			scr_text("Não compreendo palavra do que dizeis. Que mal vos aflige, homem? Sois acaso algum tolo?");
			scr_text("Ele não fala o mesmo português que você.", "rasiel-falando");
			scr_text("C-como que eu falo com ele??", "talaiB-preocupado");
			scr_text("Já sei!", "rasiel-falando");
			scr_text("Você recebeu a Relíquia da Linguísica");
			scr_text("Pronto!", "rasiel-sorrindo");
			scr_text("I-isso funciona??", "talaiB-preocupado");
			scr_text("Ah, agora sim te compreendo!");
			scr_text("Agora, responda minha pergunta.");
			scr_text("Quem é você?");
			scr_text("E-eu sou Talai, eu vim escondido no seu navio pra te ajudar nas viagens...", "talaiB-preocupado");
			scr_text("...");
			scr_text("...", "talaiB-preocupado");
			scr_text("Você é muito corajoso, Talai.");
			scr_text("Navegar escondido por tamanha distância somente para me ajudar.");
			scr_text("Tamanho ato de corajem você demonstrou.");
			scr_text("O-obrigado senhor!", "talaiB-sorrindo");
			scr_text("Já que tu está aqui, vá falar com o Alferes Joaquim de Albuquerque.");
			scr_text("Ele te passará sua missão");
			scr_text("(O que que eu tô fazendo da minha vida!?!?!)", "talaiB-pensando");
			scr_text("Tudo bem senhor.", "talaiB-falando");
			scr_text("Ele estará a Oeste.");
			//marca que o jogador já falou com o colonizador
			global.paje1 = true;
			break;
		}
}
