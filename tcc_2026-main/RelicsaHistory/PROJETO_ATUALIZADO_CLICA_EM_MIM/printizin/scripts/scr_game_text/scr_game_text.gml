///@param text_id
function scr_game_text(_text_id){
	// ── Diálogos da história ───────────────────────────────────────────
	// Ficam aqui, dentro de um script já registrado, porque o IDE reescreve o
	// .yyp ao salvar e descarta scripts novos que ainda não foram abertos nele.
	// scr_text() resolve "talai-<emoção>" para os sprites *_visual_novel.
	switch (_text_id) {
		case "historia_acordar":
			scr_text("Nossa... Eu dormi pra caramba... Já até deu o horário do almoço...", "talai-preocupado");
			return;

		case "historia_corredor":
			scr_text("Onde será que o René deve estar? Vou ver com alguém da nossa sala.", "talai-pensando");
			return;

		// Encontro com o guaraná em rm_inicio (retrato talaiB explícito).
		case "mundo_guarana_surpreso":
			scr_text("Oxi, o que um guaraná ta fazendo aqui???", "talaib-surpreso");
			return;

		// Encontro com o Itagibe na roda, antes da batalha do guardião.
		case "mundo_itagibe_aparece":
			scr_text("O círculo fechou. O guardião da roda está bem ali.", "rasiel-preocupado");
			scr_text("Itagibe... então é você quem guarda esse lugar?", "talaib-surpreso");
			return;

		case "mundo_itagibe_desafio":
			scr_text("Eu guardo o chão, a roda e o que veio antes de você."); // Itagibe: sem retrato
			scr_text("Se quer passar, vem buscar. Não vou sair do caminho.", "");
			scr_text("Ele não está com vontade de conversar, Talai.", "rasiel-preocupado");
			scr_text("Então eu vou lutar.", "talaib-bravo");
			return;

		// Primeira vez que o Talai avista o save point: ele pergunta e o Rodapé explica.
		// "talai-"/"rasiel-" (sem o B) escolhem o retrato conforme a sala automaticamente.
		case "mundo_savepoint_visto":
			scr_text("Ei... o que é aquela coisa amarela flutuando ali?", "talaib-surpreso");
			scr_text("Isso é um savepoint, Talai.", "rasiel-explicando");
			scr_text("Serve pra você guardar seu progresso.", "rasiel-falando");
			scr_text("E caso você seja derrotado, você volta a partir daqui.", "rasiel-sorrindo");
			scr_text("COMO ASSIM SER DERROTADO???", "talaib-preocupado");
			scr_text("Enfim", "rasiel-desacreditado");
			scr_text("É só chegar perto de um que você vai ver o que acontece.", "rasiel-sorrindo");
			return;

		case "historia_bobalhao":
			scr_text("E aí mano, tudo bem?", "talai-falando");
			scr_text("Opa, tô bem.");                                  // Bobalhao: sem retrato
			scr_text("Cê viu pra onde o René foi por acaso?", "talai-falando");
			scr_text("Acho que ele foi pra sala do professor de matemática."); // sem retrato
			scr_text("Ah, valeu", "talai-sorrindo");
			return;

		// Companion Rasiel / Rodapé: fala ao apertar ENTER perto dele.
		// O ID é dinâmico (companion_dialogue_id) para que ele comente os NPCs
		// e a missão, em vez de repetir sempre a mesma frase só com o Talai.
		case "rasiel_conversa":
			scr_text("Vamos em frente, Talai. Eu estou com você.", "rasiel-falando");
			return;

		case "rasiel_praia":
			scr_text("O primeiro colonizador falava pouco.", "rasiel-falando");
			scr_text("Mas o Alferes aqui na praia tem a missão inteira: reconhecer os povos naturais.", "rasiel-explicando");
			scr_text("Escuta até o fim, Talai. A palavra 'capacitar' não soa como presente.", "rasiel-preocupado");
			return;

		case "rasiel_aldeia":
			scr_text("O paje ensina com as frutas. A catadora, com o trabalho. A criança, com a pergunta.", "rasiel-falando");
			scr_text("O guardião guarda a parte que ninguém quer ouvir.", "rasiel-preocupado");
			scr_text("São pessoas, Talai. Não são pontos num relatório.", "rasiel-falando");
			return;

		case "rasiel_roda":
			scr_text("Essa roda não foi feita para dançar.", "rasiel-preocupado");
			scr_text("O Itagibe na entrada, o monstro da caravela no meio. O Alferes chama isso de reconhecimento.", "rasiel-falando");
			return;

		case "rasiel_missao":
			scr_text("O Alferes chamou isso de reconhecer para capacitar à civilização.", "rasiel-falando");
			scr_text("A história do Brasil é escrita com essas palavras bonitas. Pergunta quem paga por elas.", "rasiel-preocupado");
			return;

		case "rasiel_pos_itagibe":
			scr_text("O Itagibe caiu, mas o navio não mudou de ideia.", "rasiel-preocupado");
			scr_text("Volta ao paje antes de falar com o Alferes. Ele ainda tem uma resposta pra ti.", "rasiel-falando");
			return;

		case "rasiel_pos_paje":
			scr_text("O paje falou. Agora o reconhecimento não é só o que o Alferes escreveu.", "rasiel-falando");
			scr_text("Volta à praia e repete isso a ele. A escolha vem depois desse reencontro.", "rasiel-explicando");
			return;

		case "rasiel_reencontro":
			scr_text("O Alferes ouviu o que você trouxe do paje.", "rasiel-falando");
			scr_text("Agora ele quer uma resposta. Não uma relatório: uma escolha.", "rasiel-preocupado");
			return;

		case "rasiel_pos_recusa":
			scr_text("Você escolheu ficar. A caravela não vai aceitar sem lutar.", "rasiel-falando");
			scr_text("A roda ainda está lá, Talai.", "rasiel-preocupado");
			return;

		case "rasiel_pos_moncoes":
			scr_text("O monstro da caravela caiu na praia. A praia e o caminho ficaram vazios.", "rasiel-preocupado");
			scr_text("Você ganhou uma batalha. Isso não responde pela aldeia, Talai.", "rasiel-falando");
			return;

		case "rasiel_pos_entrega":
			scr_text("A aldeia ficou vazia, mas o paje ainda sabe o seu nome.", "rasiel-preocupado");
			scr_text("Você não apagou ninguém. Só não quis olhar.", "rasiel-falando");
			return;

		// Encontro com o colonizador em rm_conecta_caminho_praia.
		// O prefixo "colonizador" faria o despacho procurar scr_dialogo_colonizador,
		// que não existe: a fala está em scr_dialogo_colonizador_primeiro_encontro.
		case "colonizador_primeiro_contato":
		case "colonizador_primeiro_encontro":
			scr_dialogo_colonizador_primeiro_encontro(_text_id);
			return;

		// Alferes Joaquim: escolha que muda o rumo do jogo.
		// O prefixo "alferes" já resolveria por convenção, mas deixamos explícito
		// para o validador conferir e para o IDE não depender do fallback.
		case "alferes_missao":
		case "alferes_escolha_entregar":
		case "alferes_escolha_recusar":
		case "alferes_escolha_pensar":
			scr_dialogo_alferes(_text_id);
			return;

		// Roda do Itagibe / Monstro das Monções (sala circular da caravela).
		case "roda_aviso":
			scr_dialogo_roda(_text_id);
			return;

		// Indígenas da aldeia: cada um tem um script separado. O prefixo "ind"
		// não resolve por convenção (procuraria scr_dialogo_ind), então as rotas
		// abaixo são obrigatórias.
		case "ind_paje_frutas":
		case "ind_paje_repeat":
			scr_dialogo_indigena_paje(_text_id);
			return;

		case "ind_cacadora_frutas":
		case "ind_cacadora_repeat":
			scr_dialogo_indigena_cacadora(_text_id);
			return;

		case "ind_crianca_frutas":
		case "ind_crianca_repeat":
			scr_dialogo_indigena_crianca(_text_id);
			return;

		case "ind_guardi_dilema":
		case "ind_guardi_repeat":
			scr_dialogo_indigena_guardi(_text_id);
			return;

		// ══════════════════════════════════════════════════════════════════
		// CENA 1 — FLORESTA: Talai acorda e conhece o Rodapé
		// As falas com "talaiB-" usam o retrato do explorador; "rasiel-" é o
		// Rodapé (o companheiro do projeto). Blocos marcados como deletados
		// foram removidos: só estas falas são chamadas pela cutscene.
		// ══════════════════════════════════════════════════════════════════

		case "cena1_acordar":
			scr_text("Q-QUEM É VOCÊ?! O-ONDE EU TÔ?!", "talaiB-preocupado");
			scr_text("Eu tava na sala... tinha o livro... aquela luz... e aí...", "talaiB-pensando");
			scr_text("...", "talaiB-pensando");
			scr_text("Cadê a sala? Cadê a escola? Cadê a PAREDE? CADÊ O MEU AMIGO!?", "talaiB-surpreso");
			scr_text("CALMA!", "rasiel-bravo");
			scr_text("Vai desmaiar assim!", "rasiel-falando");
			scr_text("...", "talaiB-preocupado");
			scr_text("O livro me sugou e eu vim parar... SABE-SE LÁ ONDE EU TÔ!", "talaiB-preocupado");
			scr_text("Eu só vim atrás do meu amigo... COMO QUE ISSO ACONTECEU???", "talaiB-preocupado");
			scr_text("Bem, se você se acalmar, eu consigo te explicar.", "rasiel-falando");
			scr_text("Você está no Brasil, mas-.", "rasiel-falando");
			scr_text("CÊ JURA??", "talaiB-bravo");
			scr_text("NOOOSSA, SE CÊ NÃO ME FALASSE!", "talaiB-bravo");
			scr_text("DEIXA EU TERMINAR DE FALAR!!!", "rasiel-bravo");
			scr_text("... foi mal.", "talaiB-preocupado");
			return;

		case "cena1_apresentacao":
			scr_text("Enfim...", "rasiel-desacreditado");
			scr_text("Faz séculos que ninguém cai aqui perto.", "rasiel-falando");
			scr_text("Deu pra ouvir o barulho das páginas se mexendo quando você caiu aqui.", "rasiel-falando");
			scr_text("Prazer! Eu sou o Rodapé, e você tá no Brasil na época dos bandeirantes.", "rasiel-sorrindo");
			scr_text("QUE?", "talaiB-preocupado");
			scr_text("Bem, você deu a sorte de cair nessa época da matéria de história. ", "rasiel-falando");
			scr_text("Isso não faz o menor sentido.", "talaiB-preocupado");
			scr_text("Bem... Eu não sei te explicar como funciona, infelizmente.", "rasiel-explicando");
			scr_text("Só consigo te falar que eu fui criado para te ajudar no seu caminho", "rasiel-explicando");
			scr_text("Ah, entendi.", "talaiB-falando");
			scr_text("Obrigado, eu acho...", "talaiB-falando");
			scr_text("E o que você é?", "talai-falando");
			scr_text("O que eu sou é auto-explicativo. Sou como uma nota de rodapé presente nos livros de história.", "rasiel-explicando");
			scr_text("E normalmente ninguém liga pra essas partes.", "rasiel-explicando");
			scr_text("Que legal!", "talaiB-sorrindo");
			scr_text("Eu sempre leio essas partes!", "talaiB-sorrindo");
			scr_text("... Sério?", "rasiel-desacreditado");
			scr_text("Sério!", "talaiB-sorrindo");
			scr_text("...", "rasiel-desacreditado");
			scr_text("...", "rasiel-triste");
			scr_text("Cê tá chorando?", "talaiB-surpreso");
			scr_text("N-não, é só tinta vazando dos meus olhos...", "rasiel-triste");
			scr_text("E-enfim", "rasiel-preocupado");
			scr_text("Seremos uma dupla, beleza? Vou te ajudar com o que precisar.", "rasiel-sorrindo");
			scr_text("Aliás, antes de você chegar aqui, outra pessoa caiu aqui nesse livro.", "rasiel-falando");
			scr_text("Deve ser ele!", "talaiB-preocupado");
			scr_text("Cê sabe onde ele pode ter caído?", "talaiB-preocupado");
			scr_text("Não sei te dizer...", "rasiel-preocupado");
			scr_text("Mas eu posso te ajudar a procurar.", "rasiel-sorrindo");
			scr_text("Obrigado!", "talaiB-sorrindo");
			scr_text("Disponha, vamos lá!", "rasiel-sorrindo");
			scr_text("Rodapé entrou na party.");
			return;

		// Pedra do tutorial: falas separadas. O player tem que andar até a
		// pedra em rm_inicio e apertar ENTER — a caixa de interação fica no
		// sprite spr_pedrassa, que antes era só cenografia.
		case "cena1_pedra":
			scr_text("Uma extrema e minúscula pedra. Só uma pedrinha.");
			scr_text("Mas tá aqui há uns 500 anos, então tem mais história que muita gente.");
			scr_text("Que bela pedrinha, não?", "rasiel-sorrindo");
			scr_text("Pedrinha?! Isso aqui é maior que Marília.", "talaiB-surpreso");
			return;

		// 1.3 — tutorial (as teclas abaixo são as configuradas no obj_settings:
		// WASD = mover, ENTER = interagir, I = Diário/Inventário).
		case "cena1_tutorial":
			scr_text("Antes de ir, o manual do usuário. Prometo que é curto.", "rasiel-falando");
			scr_text("Pra andar, use W/A/S/D.", "rasiel-explicando");
			scr_text("Pra falar com alguém, ler uma placa ou examinar algo suspeito, aperte ENTER.", "rasiel-explicando");
			scr_text("Tenta aquela pedra.", "rasiel-falando");
			scr_text("'I' abre seu Inventário. Lá ficam suas relíquias e tudo que você pegar pelo caminho.", "rasiel-explicando");
			scr_text("O que é uma relíquia?", "talaiB-pensando");
			scr_text("Você vai descobrir.", "rasiel-explicando");
			scr_text("Em alguns momentos, o você vai ter responder perguntas.", "rasiel-explicando");
			scr_text("São quatro alternativas, cada uma com uma pontuação diferente.", "rasiel-explicando");
			scr_text("A resposta mais completa vale mais do que a resposta só 'certa'.", "rasiel-explicando");
			scr_text("Então tem resposta mais ou menos certa?", "talaiB-pensando");
			scr_text("É isso por enquanto, caso precise de algo, só me falar.", "rasiel-sorrindo");
			return;
		
	}

	//Pega o prefixo do text_id(tudo antes do primeiro _)
	var _prefix = string_split(_text_id, "_")[0];
	
	//monta o nome do script automaticamente
	var _script_name = "scr_dialogo_" + _prefix;
	var _script = asset_get_index(_script_name);
	
	//se o script existir, chama ele
	if(script_exists(_script)){
		script_execute(_script, _text_id);
		return;
	}
	
	//se não achar o script, avisa no console
	show_debug_message("DIALOGO NÂO ENCONTRADO: " + _text_id + "|Script procurado: "+ _script_name);
}
