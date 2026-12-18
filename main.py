import math
import flet as ft

def main(page: ft.Page):
    page.title = "Eslem Yapı & Dekorasyon"
    page.bgcolor = "#1C1C1C"
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = ft.ScrollMode.AUTO

    baslik = ft.Container(
        bgcolor="#2B2B2B", padding=15, border_radius=12,
        content=ft.Column([
            ft.Image(src="es_logo.png", width=90, height=70, error_content=ft.Text("ES", size=30, weight="bold", color="#26C6DA")),
            ft.Text("ESLEM YAPI & DEKORASYON", size=20, weight="bold", color="#FFFFFF"),
            ft.Text("Muhammed YALÇIN - 0554 691 66 06", size=14, color="#4DD0E1"),
        ], horizontal_alignment="center", spacing=4)
    )

    en_in = ft.TextField(label="En (m)", expand=True, border_color="#00ACC1")
    boy_in = ft.TextField(label="Boy (m)", expand=True, border_color="#00ACC1")
    yuk_in = ft.TextField(label="Yükseklik (m)", visible=False, border_color="#00ACC1")
    iscilik_in = ft.TextField(label="m² İşçilik (TL)", value="0", border_color="#00ACC1")
    sonuc = ft.Text("Ölçüleri girip HESAPLA butonuna basın.", size=15)

    def tur_degis(e):
        yuk_in.visible = "Bölme" in tur.value
        page.update()

    tur = ft.Dropdown(
        label="Uygulama Türü", value="Alçıpan Asma Tavan", on_change=tur_degis, border_color="#00ACC1",
        options=[
            ft.dropdown.Option("Alçıpan Asma Tavan"),
            ft.dropdown.Option("Bölme Duvar (Tek Taraf)"),
            ft.dropdown.Option("Bölme Duvar (Çift Taraf)"),
            ft.dropdown.Option("60x60 Klipin Tavan"),
            ft.dropdown.Option("30x30 Klipin Tavan"),
            ft.dropdown.Option("Taşyünü Asma Tavan"),
        ]
    )

    def hesapla(e):
        try:
            en = float((en_in.value or "0").replace(",", "."))
            boy = float((boy_in.value or "0").replace(",", "."))
            yuk = float((yuk_in.value or "0").replace(",", "."))
            isc = float((iscilik_in.value or "0").replace(",", "."))
        except ValueError:
            sonuc.value = "Lütfen sadece sayı girin."
            page.update()
            return

        t = tur.value
        if "Bölme" in t:
            if yuk <= 0 or (en + boy) <= 0:
                sonuc.value = "Yükseklik ve en az bir uzunluk (En/Boy) girin."
                page.update()
                return
            uzunluk = 2 * (en + boy) if (en > 0 and boy > 0) else (en + boy)
            m2 = uzunluk * yuk
            c_prof = math.ceil(((math.ceil(uzunluk / 0.6) + 1) * yuk) / 3.0)
            u_prof = math.ceil((uzunluk * 2) / 3.0)
            kat = 2 if "Çift" in t else 1
            plaka = math.ceil((m2 * kat) / 3.0)
            vida = math.ceil((m2 * kat) / 25.0)
            liste = [f"Alan: {m2:.2f} m² ({t})", f"• Plaka: {plaka} adet", f"• Duvar C: {c_prof} adet", f"• Duvar U: {u_prof} adet", f"• Vida: {vida} kutu"]
        else:
            if en <= 0 or boy <= 0:
                sonuc.value = "Tavan için En ve Boy girin."
                page.update()
                return
            m2, cevre = en * boy, 2 * (en + boy)
            l_u = math.ceil(cevre / 3.0)
            liste = [f"Alan: {m2:.2f} m² ({t})"]
            if t == "Alçıpan Asma Tavan":
                liste += [f"• Plaka: {math.ceil(m2/3)} adet", f"• Tavan C: {math.ceil(m2*2.2/3)} adet", f"• Tavan U: {l_u} adet", f"• Maşa: {math.ceil(m2*1.5)} adet", f"• Askı Teli: {math.ceil(m2*1.5)} adet", f"• Vida: {math.ceil(m2/25)} kutu"]
            elif "60x60" in t:
                p = math.ceil(m2 / 0.36)
                liste += [f"• Plaka: {p} adet ({math.ceil(p/20)} paket)", f"• Omega: {math.ceil(m2*1.7/3)} adet", f"• L Köşebent: {l_u} adet", f"• Maşa/Tel: {math.ceil(m2*1.3)} adet"]
            elif "30x30" in t:
                p = math.ceil(m2 / 0.09)
                liste += [f"• Plaka: {p} adet ({math.ceil(p/44)} paket)", f"• Omega: {math.ceil(m2*3.4/3)} adet", f"• L Köşebent: {l_u} adet", f"• Maşa/Tel: {math.ceil(m2*2.2)} adet"]
            else:
                p = math.ceil(m2 / 0.36)
                liste += [f"• Taşyünü: {p} adet ({math.ceil(p/16)} paket)", f"• Ana T24: {math.ceil(m2*0.85/3.6)} adet", f"• Ara 120: {math.ceil(m2*1.4)} adet", f"• Ara 60: {math.ceil(m2*1.4)} adet", f"• L Köşebent: {l_u} adet", f"• Askı Teli: {math.ceil(m2*1.2)} adet"]

        if isc > 0:
            liste.append(f"\nToplam İşçilik: {m2 * isc:,.2f} TL")
        sonuc.value = "\n".join(liste)
        page.update()

    btn = ft.ElevatedButton("HESAPLA", on_click=hesapla, bgcolor="#00838F", color="#FFFFFF", width=350, height=45)
    page.add(baslik, tur, ft.Row([en_in, boy_in]), yuk_in, iscilik_in, btn, ft.Container(content=sonuc, bgcolor="#262626", padding=15, border_radius=10))

ft.app(target=main, assets_dir=".")
