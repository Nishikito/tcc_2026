function scr_dialogo_colonizador_primeiro_encontro(_text_id){
	// Primeiro colonizador (rm_conecta_caminho_praia): ele só entrega a Relíquia e
	// MANDA PRO ALFERES, na Praia Oeste. Toda a missão de reconhecimento dos povos
	// naturais fica com o Alferes Joaquim de Albuquerque (scr_dialogo_alferes).
	if(!variable_global_exists("colonizador1")){
		global.colonizador1 = false;
	}

	switch(_text_id){
		case "colonizador_primeiro_contato":
		case "colonizador_primeiro_encontro": //text_id usado no speakblock de rm_conecta_caminho_praia
			if(global.colonizador1 == false){
				scr_text("Mas que é isto? Quem sois vós? Não me pareceis com homem algum desta tripulação.");
				scr_text("A-ah, é....", "talaiB-preocupado");
				scr_text("Talai, tá tudo bem?", "rasiel-preocupado");
				scr_text("Eu não faço ideia do que falar pra ele!", "talaiB-preocupado");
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
				// Ele não dá a missão: só encaminha ao colega que a explica.
				scr_text("Fala com o Alferes Joaquim de Albuquerque. Ele está a Oeste, na praia.", "");
				scr_text("É ele quem cuida do reconhecimento destes povos.", "rasiel-preocupado");
				scr_text("O que que eu tô fazendo da minha vida!?!?!", "talaiB-pensando");
				scr_text("Tudo bem senhor.", "talaiB-falando");
				global.colonizador1 = true;
				return;
			}

			// Falas posteriores: só o encaminhamento, nunca a missão nem a escolha.
			scr_text("O Alferes Joaquim de Albuquerque está a Oeste. Fala com ele.", "");
			scr_text("Ele tem o resto da missão, Talai.", "rasiel-falando");
			return;
	}
}
