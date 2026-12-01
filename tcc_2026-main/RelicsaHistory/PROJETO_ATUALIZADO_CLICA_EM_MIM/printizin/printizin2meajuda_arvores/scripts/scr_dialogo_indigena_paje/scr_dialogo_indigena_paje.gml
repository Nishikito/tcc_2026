function scr_dialogo_indigena_paje(_text_id) {
    // Paje da aldeia: explica caju e cacau, planta a dúvida sobre os colonizadores
    // e, depois da batalha do Itagibe, confirma o segundo passo da missão.
    if (!variable_global_exists("ind_paje1")) global.ind_paje1 = false;
    if (!variable_global_exists("ind_paje_pos_itagibe")) global.ind_paje_pos_itagibe = false;

    switch (_text_id) {
        case "ind_paje_frutas":
        case "ind_paje_repeat":
            // Segunda conversa: só depois de vencer o Itagibe. É o que libera
            // o reencontro com o colonizador e, só então, a escolha.
            if (global.ind_paje1 && dilema_itagibe_vencido() && !global.ind_paje_pos_itagibe) {
                scr_text("Você voltou. E o chão da roda ainda treme.", "");
                scr_text("O Itagibe caiu, mas o navio não mudou de ideia.", "");
                scr_text("Volte ao homem que te deu a missão. Diga a ele que o paje falou.", "rasiel-falando");
                scr_text("(Reconhecer também é ouvir de novo.)", "talaiB-pensando");
                global.ind_paje_pos_itagibe = true;
                return;
            }

            // Depois do Monstro das Monções o paje não repete a lição: ele
            // reconhece que o Talai escolheu defender a aldeia.
            if (save_enemy_defeated("MonstroDasMocoes")) {
                if (dilema_itagibe_vencido()) global.ind_paje_pos_itagibe = true;
                scr_text("O monstro voltou para o mar. A praia ficou quieta, e o caminho também.", "");
                scr_text("Você lutou pela nossa terra, não pela caravela. Isso também é reconhecer.", "");
                scr_text("E agora, o que sobrou para defender?", "talaiB-preocupado");
                scr_text("O que não pode ser levado, Talai.", "rasiel-falando");
                return;
            }

            if (global.ind_paje1) {
                scr_text("As frutas continuam no mato. Colha só o que você precisa.");
                scr_text("Ele repete o chão, mas não repete a pergunta.", "rasiel-falando");
                if (!dilema_itagibe_vencido()) {
                    scr_text("E cuidado com a roda: o Itagibe ainda está lá.", "");
                }
                return;
            }

            scr_text("Você chegou com o corpo moído, cara amarela. A floresta tem remédio, não medo.");
            scr_text("O caju que a catadora apanha tem vitamina C: ajuda o corpo a não adoecer e a fechar feridas. Cura 6 pontos de vida.");
            scr_text("E o cacau? Meu avó dizia que o grão tostado alegra o peito e devolve o fôlego. Cura 8.");
            scr_text("Então é por isso que vocês comem antes das caçadas?", "talaiB-preocupado");
            scr_text("É por isso que a gente come antes de qualquer caminho longo. Nada aqui é só comida.");
            scr_text("Nada aqui é só 'recurso', como falam os homens do navio.", "rasiel-falando");
            scr_text("Vocês ouvem tudo, não é?", "");
            scr_text("A mata fala baixo. Quem escuta, aprende.", "");
            global.ind_paje1 = true;
            return;
    }
}
