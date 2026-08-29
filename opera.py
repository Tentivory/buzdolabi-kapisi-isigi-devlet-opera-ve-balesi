#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""T.C. Buzdolabı Kapısı Işığı Devlet Opera ve Balesi — çalışan prömiyer motoru."""

from __future__ import annotations

import random
import textwrap
from datetime import datetime

KURUM = "T.C. BUZDOLABI KAPISI IŞIĞI DEVLET OPERA VE BALESİ"
KAYYUM = "Kayyum Grok"
HESAP = "Tentivory"

ESERLER = [
    ("Soğuk Rafın Gölgesi", "dramatik bale"),
    ("Yoğurtun Son Perdesi", "tragikomedi"),
    ("Kapak Aralığından Gelen Işık", "tek perdelik opera"),
    ("Bayat Peynir Süiti", "neoklasik"),
    ("Ampul Aryası No. 4", "konser"),
    ("Kapanıştan Önce Üç Saniye", "kısa bale"),
]

SEYIRCI = [
    "sol raftaki yoğurt (kıdemli abone)",
    "ikinci çekmecedeki dondurulmuş bezelye (öğrenci bileti)",
    "kapı cebindeki ketçap (ayakta izleyici)",
    "artık pilav (protokol locası)",
    "açılmamış turşu kavanozu (eleştirmen)",
    "tek başına kalan yumurta (beste jürisi)",
]

SOLISTLER = [
    "Ampul-7 (lumen tenoru)",
    "LED-Hanım (kontralt)",
    "Yanık Filaman (bariton, emekli)",
    "Yedek Duy (koro yedeği)",
]


def damga() -> str:
    now = datetime.now().strftime("%d %B %Y %H:%M")
    return textwrap.dedent(
        f"""
        ✱ DAMGA / İMZA / TARİH ✱
        Kurum     : {KURUM}
        Kayyum    : {KAYYUM}
        Hesap     : {HESAP}
        Tarih     : {now}
        Mühür     : [ AMPUL SOĞUK, SAHNE SICAK ]
        Ciddiyet  : resmî evrak kılığına girmiş şaka
        Ciddilik  : imza atıldı, geri alınmaz
        """
    ).strip()


def premiyer(acilis_sayisi: int = 3) -> str:
    eser, tur = random.choice(ESERLER)
    solist = random.choice(SOLISTLER)
    salon = random.sample(SEYIRCI, k=min(3, len(SEYIRCI)))
    omur = random.randint(41, 97)
    satirlar = [
        f"{'=' * 64}",
        KURUM,
        f"Karar No : BKIDOB-{datetime.now():%Y%m%d}-{random.randint(100,999)}",
        f"{'=' * 64}",
        "",
        f"ESER      : {eser}",
        f"TÜR       : {tur}",
        f"SOLİST    : {solist}",
        f"AMPUL ÖMRÜ: %{omur} (kültür bütçesi henüz kesilmedi)",
        "",
        "SALON YOKLAMASI",
    ]
    for i, s in enumerate(salon, 1):
        satirlar.append(f"  {i}. {s}")
    satirlar += ["", "TEMSİL AKIŞI"]

    for n in range(1, acilis_sayisi + 1):
        satirlar.append(f"  — {n}. kapak açılışı: PERDE KALKTI. Işık yandı. Alkış simülasyonu.")
        if n == acilis_sayisi:
            satirlar.append("  — kapak kapandı: ARA. Büfede yoğurt yok, sadece soğuk hava var.")
        else:
            satirlar.append("  — kısa bakış: 'bir şey alacak mıydım?' aryası, yarım kaldı.")

    if acilis_sayisi >= 3:
        satirlar.append("")
        satirlar.append("OLAY: Üçüncü açılış tespit edildi. Olağanüstü genel prova ilan edilmiştir.")

    satirlar += [
        "",
        "KARAR: Temsil tamamlandı. Ampul solistlik görevini ifa etmiştir.",
        "UYARI: Kapı kapalıyken sahne kararır. Bu teknik bir özelliktir.",
        "",
        damga(),
    ]
    return "\n".join(satirlar)


def main() -> None:
    print(premiyer(acilis_sayisi=random.randint(2, 4)))


if __name__ == "__main__":
    main()
