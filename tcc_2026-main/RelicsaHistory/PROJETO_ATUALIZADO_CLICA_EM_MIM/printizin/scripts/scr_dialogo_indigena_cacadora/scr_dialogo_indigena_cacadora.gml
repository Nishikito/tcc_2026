function scr_dialogo_indigena_cacadora(_text_id) {
    // Catadora: explica abacaxi e cupuaçu com linguagem prática.
    if (!variable_global_exists("ind_cacadora1")) global.ind_cacadora1 = false;

    switch (_text_id) {
        case "ind_cacadora_frutas":
            // Vencido o monstro da caravela, a catadora fala do que ficou.
            if (save_enemy_defeated("MonstroDasMocoes")) {
                scr_text("O vento varreu a praia, mas as frutas continuam no mato.", "");
                scr_text("O abacaxi e o cupuaçu não foram levados. Colhe com calma.", "");
                scr_text("Ainda existe remédio aqui, mesmo depois da batalha.", "rasiel-falando");
                return;
            }
            if (global.ind_cacadora1) {
                scr_text("Leve abacaxi se o caminho for difícil. O resto você já sabe.");
                return;
            }
            scr_text("Você olha para a terra como se nunca tivesse visto comida crescer.", "");
            scr_text("O abacaxi acalma o estômago depois de andar sob o sol. É a cura maior: 12 pontos de vida.");
            scr_text("O cupuaçu é comida e remédio: água, polpa e força. Cura 10 pontos.");
            scr_text("Na sua escola, vocês chamam isso de 'nutrição'?", "talaiB-falando");
            scr_text("Aqui a gente chama de parentesco. A planta dá, a gente cuida, ela dá de novo.");
            scr_text("Os homens da caravela só veem o que dá para levar.", "rasiel-falando");
            scr_text("Levar? Eles querem levar vocês também?", "talaiB-preocupado");
            scr_text("Pergunta ao guardião. Ele guarda as palavras difíceis.");
            global.ind_cacadora1 = true;
            return;

        case "ind_cacadora_repeat":
            scr_text("Cupuaçu para o dia, abacaxi para a noite. A floresta dá quando você pede com calma.");
            scr_text("Ela não fala de cura como a gente fala de remédio.", "rasiel-falando");
            return;
    }
}
