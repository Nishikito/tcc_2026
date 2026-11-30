function scr_dialogo_indigena_crianca(_text_id) {
    // Curumim: explica o maracujá e faz a pergunta que incomoda o Talai.
    if (!variable_global_exists("ind_crianca1")) global.ind_crianca1 = false;

    switch (_text_id) {
        case "ind_crianca_frutas":
            // O curumim viu o monstro chegar pela caravela e ir embora.
            if (save_enemy_defeated("MonstroDasMocoes")) {
                scr_text("O bicho grande foi embora! O chão parou de tremer.", "");
                scr_text("Minha mãe diz que o mar devolveu o que era dele.", "");
                scr_text("Você não fugiu. Obrigado por ficar.", "");
                scr_text("A criança entendeu antes de nós outra vez, Talai.", "rasiel-falando");
                return;
            }
            if (global.ind_crianca1) {
                scr_text("Se dormir mal, procura o maracujá. Ele é pequeno, mas ajuda.");
                return;
            }
            scr_text("Você veio do barco grande? Mostra a sua mão!", "");
            scr_text("Eu gosto do maracujá. É pequeno, mas cura 5 pontos e ajuda a dormir sem medo.");
            scr_text("Minha mãe diz que o corpo que dorme bem aprende mais rápido.", "");
            scr_text("Os homens grandes desenharam um círculo no chão perto da praia.", "");
            scr_text("Eles disseram que a gente vai 'entrar na civilização'. O que é isso?", "talaiB-preocupado");
            scr_text("Talai... acho que essa missão não é o que o colonizador contou.", "rasiel-falando");
            scr_text("Eu só queria ajudar alguém.", "talaiB-pensando");
            scr_text("Então ajuda quem está aqui primeiro.", "");
            global.ind_crianca1 = true;
            return;

        case "ind_crianca_repeat":
            scr_text("O círculo ainda está lá. Se você entrar, escuta antes de falar.");
            scr_text("A criança entendeu antes de nós, Talai.", "rasiel-preocupado");
            return;
    }
}
