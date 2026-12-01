function scr_dialogo_alferes(_text_id) {
    // Alferes Joaquim de Albuquerque, na Praia Oeste. É o "outro colonizador":
    // ele entrega a missão de reconhecimento dos povos naturais, recebe o retorno
    // depois de Itagibe + paje e só então abre a escolha da caravela.
    if (!variable_global_exists("colonizador1"))            global.colonizador1            = false;
    if (!variable_global_exists("missao_reconhecimento_dada")) global.missao_reconhecimento_dada = false;
    if (!variable_global_exists("indigenas_entregues"))     global.indigenas_entregues     = false;
    if (!variable_global_exists("dilema_respondido"))       global.dilema_respondido       = false;
    if (!variable_global_exists("colonizador_reencontro"))  global.colonizador_reencontro  = false;
    if (!variable_global_exists("after_dialog_action"))     global.after_dialog_action     = "";

    switch (_text_id) {
        case "alferes_missao":
            // Depois da decisão: apenas o desfecho, sem reabrir a escolha.
            if (global.dilema_respondido) {
                if (global.indigenas_entregues) {
                    scr_text("O serviço está feito. A aldeia já não faz mais parte do seu caminho.", "");
                    scr_text("A caravela segue, mas aquele silêncio vai junto.", "rasiel-preocupado");
                } else {
                    scr_text("Ainda sem resposta? A roda continua girando.", "");
                    scr_text("E o paje continua esperando, Talai.", "rasiel-falando");
                }
                return;
            }

            // 1) Entrega da missão. Só o Alferes fala isso — o primeiro
            // colonizador apenas manda o jogador até aqui.
            if (!global.missao_reconhecimento_dada) {
                scr_text("Então você é o rapaz que o colonizador mandou. Eu sou o Alferes Joaquim de Albuquerque.", "");
                scr_text("Sua missão é reconhecer os povos naturais destas terras.", "");
                scr_text("Reconhecer para capacitá-los à civilização, como manda a história do Brasil.", "");
                scr_text("Ele fala como se a gente fosse um relatório a ser preenchido.", "rasiel-preocupado");
                scr_text("E o que a gente faz com o que a gente reconhece?", "talaiB-preocupado");
                scr_text("Primeiro você reconhece. Depois a caravela decide o que fazer com eles.", "");
                scr_text("Tem um círculo na praia e uma aldeia mais adiante. Comece por lá.", "");
                scr_text("Talai... esse 'reconhecer' tem cheiro de escolha escondida.", "rasiel-falando");
                global.missao_reconhecimento_dada = true;
                return;
            }

            // 2) Reencontro: o jogador já venceu Itagibe e ouviu o paje de novo.
            // É AQUI que o colonizador da Praia Oeste recebe o retorno e libera
            // as opções. Antes disso, o Alferes não oferece a escolha.
            // Aqui ainda não exigimos o reencontro: é esta fala que o registra.
            // Depois dela, dilema_pode_ser_escolhido() passa a valer para qualquer
            // outro NPC que queira saber se a escolha está liberada.
            if (!dilema_preparado_para_reencontro()) {
                if (!dilema_itagibe_vencido()) {
                    scr_text("Você ainda não venceu o Itagibe na roda. Volta quando o guardião cair.", "");
                    scr_text("O reconhecimento começa pela força, não pelo papel.", "rasiel-preocupado");
                } else if (!dilema_paje_revisitado()) {
                    scr_text("O Itagibe caiu, mas você ainda não voltou a falar com o paje.", "");
                    scr_text("Reconhecer também é ouvir de novo quem vive aqui.", "rasiel-falando");
                } else {
                    scr_text("Volta quando tiveres falado comigo depois da roda, Talai.", "");
                    scr_text("Ainda não disseste ao Alferes o que o paje respondeu.", "rasiel-falando");
                }
                return;
            }

            if (!global.colonizador_reencontro) {
                scr_text("Voltaste, Talai. Então o reconhecimento dos povos naturais está completo.", "");
                scr_text("O Itagibe caiu e o paje falou. Agora a missão muda de nome.", "");
                scr_text("Agora é entregá-los para serem capacitados à civilização.", "");
                scr_text("Ele chama 'capacitar' ao que o paje chama 'apagar'.", "rasiel-preocupado");
                global.colonizador_reencontro = true;
            } else {
                scr_text("A decisão continua nas tuas mãos.", "rasiel-falando");
            }

            scr_text("Escolha, Talai. O Alferes espera uma resposta.", "");
            scr_option("Entregar os indígenas", "alferes_escolha_entregar");
            scr_option("Recusar e defender a aldeia", "alferes_escolha_recusar");
            scr_option("Ainda preciso pensar", "alferes_escolha_pensar");
            return;

        case "alferes_escolha_entregar":
            scr_text("Está bem... eu entrego.", "talaiB-preocupado");
            scr_text("Sábia decisão. Amanhã a vila estará vazia e ninguém se machucará.", "");
            scr_text("Você sorri, mas alguma coisa dentro de você não sorri.", "rasiel-preocupado");
            scr_text("(Rasiel não disse mais nada.)", "talaiB-pensando");
            global.indigenas_entregues = true;
            global.dilema_respondido = true;
            global.after_dialog_action = "entregar_indigenas";
            return;

        case "alferes_escolha_recusar":
            scr_text("Não. Eles não são carga da sua caravela.", "talaiB-bravo");
            scr_text("Então a caravela vai buscar o que você não quis entregar.", "");
            scr_text("O círculo ao lado da praia já foi desenhado. Lá você vai encontrar o Itagibe e o Monstro das Monções.", "rasiel-falando");
            scr_text("Se você quer defender, começa pela roda.", "");
            global.indigenas_entregues = false;
            global.dilema_respondido = true;
            global.after_dialog_action = "recusar_entrega";
            return;

        case "alferes_escolha_pensar":
            scr_text("Volte quando decidir. A caravela espera, mas não espera para sempre.", "");
            scr_text("A gente também espera, Talai.", "rasiel-falando");
            return;
    }
}
