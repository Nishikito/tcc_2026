function scr_dialogo_indigena_guardi(_text_id) {
    // Guardião da roda: resume o saber das frutas e coloca o dilema moral.
    if (!variable_global_exists("ind_guardi1")) global.ind_guardi1 = false;

    switch (_text_id) {
        case "ind_guardi_dilema":
            // Depois da batalha na praia, o guardião cobra o que vem agora.
            if (save_enemy_defeated("MonstroDasMocoes")) {
                scr_text("Você venceu o que saiu da caravela. A praia e o caminho ficaram vazios.", "");
                scr_text("A roda continua girando. A escolha não acabou com a batalha.", "");
                scr_text("Eu escolhi defender. Ainda dá para curar o que sobrou?", "talaiB-preocupado");
                scr_text("A aldeia ainda está aqui. Comece por ela.", "rasiel-falando");
                return;
            }
            if (global.ind_guardi1) {
                scr_text("A roda continua girando. Decida com o coração, não com o medo.");
                return;
            }
            scr_text("Você aprendeu das frutas. Maracujá acalma, caju protege, cacau aquece, cupuaçu sustenta, abacaxi salva.");
            scr_text("Aprender a curar o corpo é fácil. Curar a escolha é difícil.");
            scr_text("O Alferes vai te pedir a aldeia. Vai dizer que é para o nosso bem.", "");
            scr_text("Se você entregar, ninguém aqui vai gritar. Só vai ficar silêncio.");
            scr_text("Se você recusar, o monstro das monções vai sair da caravela. Ele é a soma de todas as promessas quebradas.");
            scr_text("Não sou bom, não sou mau. Sou o que sobra quando ninguém escuta.", "");
            scr_text("Vá até a roda. O Itagibe também está lá, esperando sua resposta.", "rasiel-falando");
            global.ind_guardi1 = true;
            return;

        case "ind_guardi_repeat":
            scr_text("Entregar é fácil. Defender custa caro. Nenhuma fruta cura essa escolha por você.");
            scr_text("Ele não vai escolher por você, Talai.", "rasiel-falando");
            return;
    }
}
