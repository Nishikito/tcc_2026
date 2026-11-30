function scr_dialogo_item(_text_id) {
    switch (_text_id) {

        // ── CONSUMÍVEL 1 — cura pequena ───────────────────────────
        case "item_teste_erva":
            scr_text("Voce encontrou uma Erva Medicinal!", "");
            scr_text("Ela foi adicionada ao seu inventario.", "");
            scr_inventory_add(
                "consumable",
                "erva_medicinal",
                "Erva Medicinal",
                "Restaura 6 pontos de vida. Nao ultrapassa o maximo.",
                noone,
                1,
                "effect_erva_cura"
            );
            break;

        // ── CONSUMÍVEL 2 — cura maior ─────────────────────────────
        // Existe pra testar a navegação da lista de itens na batalha:
        // com um item só não dá pra saber se as setas funcionam.
        case "item_teste_bolo":
            scr_text("Um Bolo da Cantina, ainda quentinho!", "");
            scr_text("Guardado no inventario.", "");
            scr_inventory_add(
                "consumable",
                "bolo_cantina",
                "Bolo da Cantina",
                "Restaura 10 pontos de vida. Meio duro, mas resolve.",
                noone,
                1,
                "effect_bolo_cantina"
            );
            break;

        // ── RELÍQUIA ──────────────────────────────────────────────
        case "item_teste_reliquia":
            scr_text("Uma antiga moeda foi encontrada!", "");
            scr_text("Ela foi registrada no seu inventario.", "");
            scr_inventory_add(
                "relic",
                "reliquia_moeda",
                "Moeda Romana",
                "Uma moeda do seculo II encontrada nas ruinas.",
                noone,
                1
            );
            break;

        // ── FRUTAS DA ALDEIA INDÍGENA ──────────────────────────────
        // Cada fruta cura um valor diferente; os indígenas explicam o porquê
        // nos diálogos separados (scr_dialogo_indigena_*).
        case "item_fruta_maracuja":
            scr_text("Você colheu um maracujá.", "");
            scr_text("Restaura 5 pontos de vida. O paje diz que acalma o corpo depois da caminhada.", "");
            scr_inventory_add("consumable", "fruta_maracuja", "Maracujá",
                "Restaura 5 PV. Acalma e ajuda a descansar.", spr_maracuja, 1,
                "effect_fruta_maracuja");
            break;

        case "item_fruta_caju":
            scr_text("Você colheu um caju.", "");
            scr_text("Restaura 6 pontos de vida. A catadora diz que é remédio para o cansaço.", "");
            scr_inventory_add("consumable", "fruta_caju", "Caju",
                "Restaura 6 PV. Vitamina e força para seguir andando.", spr_caju, 1,
                "effect_fruta_caju");
            break;

        case "item_fruta_cacau":
            scr_text("Você colheu grãos de cacau.", "");
            scr_text("Restaura 8 pontos de vida. O paje diz que dá energia e alegra o coração.", "");
            scr_inventory_add("consumable", "fruta_cacau", "Cacau",
                "Restaura 8 PV. Energia e bom humor para a viagem.", spr_cacau, 1,
                "effect_fruta_cacau");
            break;

        case "item_fruta_cupuacu":
            scr_text("Você colheu um cupuaçu.", "");
            scr_text("Restaura 10 pontos de vida. É comida e remédio ao mesmo tempo.", "");
            scr_inventory_add("consumable", "fruta_cupuacu", "Cupuaçu",
                "Restaura 10 PV. Comida farta da floresta.", spr_cupuacu_eu_acho, 1,
                "effect_fruta_cupuacu");
            break;

        case "item_fruta_abacaxi":
            scr_text("Você colheu um abacaxi.", "");
            scr_text("Restaura 12 pontos de vida. O guardião diz que é a maior cura da aldeia.", "");
            scr_inventory_add("consumable", "fruta_abacaxi", "Abacaxi",
                "Restaura 12 PV. A cura mais forte que os indígenas te oferecem.", spr_abacaxi, 1,
                "effect_fruta_abacaxi");
            break;
    }
}