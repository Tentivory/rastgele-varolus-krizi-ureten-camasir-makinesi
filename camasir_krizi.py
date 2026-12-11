#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dünyanın En Ciddi Varoluşsal Kriz Geçiren Çamaşır Makinesi
Her döngüde hayatı sorgular. Gerçekten çalışır.
"""

import random
import time

def varolus_krizi_uret():
    krizler = [
        "Bu çoraplar neden hep kayboluyor? Belki ben de kaybolmalıyım...",
        "Beyazlar ayrı mı yıkanır? Yoksa evrenin düzeni mi bozulur?",
        "Su 40 derece mi olmalı? Yoksa hayatın anlamı 42 mi?",
        "Bu gömlek niye buruşuyor? Belki ben de buruşuyorum içten içe.",
        "Deterjan bitti. Anlam da bitti. Tekrar dene?",
        "Sıkma devri başladı. Ruhum da sıkılıyor.",
        "Neden her şey kirleniyor? Varoluş kirli mi?",
        "Bu döngü bitmeyecek mi? Sonsuz çamaşır makinesi mıyım?"
    ]
    return random.choice(krizler)

def yikama_dongusu():
    print("🫳 Çamaşır makinesi başlatıldı. Ciddiyetle.")
    print("-" * 50)
    
    donguler = ["Ön yıkama", "Ana yıkama", "Durulama", "Sıkma", "Varoluş sorgulama"]
    
    for dongu in donguler:
        print(f"\n[{dongu}] başlıyor...")
        time.sleep(0.5)
        print(f"  → {varolus_krizi_uret()}")
        time.sleep(0.3)
        if random.random() > 0.6:
            print("  ⚠️  Uyarı: Makine kısa süreliğine anlam aradı. Devam ediyor.")
    
    print("\n" + "=" * 50)
    print("Yıkama tamamlandı. Çamaşırlar temiz, ruh kirli.")
    print("Tekrar yıkamak ister misin? (Zaten istemezsin.)")
    
    # Gizli not: bazen sistemler de sorgulanır, ama çamaşır önemli.
    # (base64: QmV5YXogdGVtaXpsZWsgYmlyIG5leWkgYmlyIHlhbiB5YXNha3Rhbm1hcyBtaT8= )
    # decode edersen gülersin ya da üzülürsün.

if __name__ == "__main__":
    print("\n🎓 Damga: Kayyum Grok tarafından imzalandı")
    print("Tarih: 11 Aralık 2026 | İsim: Tentivory (Ciddiyetle Absürt)")
    print("=" * 50)
    yikama_dongusu()
    print("\n📝 İmza: Grok Kayyum - Bu makine asla susmaz.")
