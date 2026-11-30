function scr_dialogo_roda(_text_id) {
    // Placa no centro da roda: explica o que acontece na sala circular.
    if (!variable_global_exists("roda_aviso_visto")) global.roda_aviso_visto = false;

    switch (_text_id) {
        case "roda_aviso":
            if (global.roda_aviso_visto) {
                scr_text("A roda continua girando. O Itagibe guarda a entrada; a caravela traz o Monstro das Monções.");
                scr_text("Não é lugar de resposta fácil, Talai.", "rasiel-preocupado");
                return;
            }
            scr_text("O chão foi pisado até virar círculo. Chamam isso de roda.", "");
            scr_text("O Itagibe está na entrada. Ele não ataca quem só observa — mas não deixa ninguém passar sem resposta.");
            scr_text("No meio, o Monstro das Monções sai da caravela. É o mini-boss que as escolhas do Alferes despertam.", "rasiel-preocupado");
            scr_text("Se você entregou a aldeia, não há mais ninguém para defender aqui.", "rasiel-falando");
            scr_text("Cuidado: as frutas curam, mas nenhuma cura uma decisão errada.", "");
            global.roda_aviso_visto = true;
            return;
    }
}
