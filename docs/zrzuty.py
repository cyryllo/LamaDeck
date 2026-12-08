#!/usr/bin/env python3
# WHAT: zrzuty ekranu do instrukcji (docs/img/<język>/) i README - z PRAWDZIWYMI danymi tego
#       komputera (hosty, modele, usługi), okno 1600x900 bez wyświetlania (offscreen).
# WHY:  zrzuty trzeba odświeżać po zmianach w wyglądzie - jedno polecenie zamiast ręcznego
#       klikania. Rozmowy z "czat" zapisują się do katalogu tymczasowego (nie do Twojej historii),
#       a na zrzucie i tak widać zwykłą ścieżkę rozmów.
# UWAGA: "czat" wysyła PRAWDZIWE pytanie (z wyszukiwaniem w internecie) do gemma4 na tym
#        komputerze - zajmuje Ollamę na 2-3 minuty.
# Użycie: QT_QPA_PLATFORM=offscreen python3 docs/zrzuty.py <pl|en> docs/img/<pl|en> [czat] [katalog]
#         (katalog daje też podglad.png - zapisany plik w panelu podglądu)
#         "tylko-katalog" (BEZ offscreen, okno na pulpicie): same katalog/zapis/podglad - widok Strona
#         "katalog" = katalog roboczy na tymczasowym folderze z index.html (prawdziwa gemma4,
#         zgoda na zapis klikana automatycznie, prawdziwe okienko zgody trafia do zapis.png)
#         "mcp" = prawdziwa gemma4 rysuje diagram w ArchFlow przez serwer MCP z Twoich Ustawień
#         (mcp.png + okno zgody mcp-zgoda.png; diagram zostaje w ArchFlow - usuń go po zrzutach)
#         potem panel/czat/zasobnik kopiuje się do screenshots/lamadeck-*(_pl).png
import os, sys, time, tempfile
from pathlib import Path
jezyk, wyjscie = sys.argv[1], Path(sys.argv[2]); z_czatem = "czat" in sys.argv[3:]
z_mcp = "mcp" in sys.argv[3:]  # WHY: prawdziwa gemma4 + ArchFlow (zrzuty mcp.png, mcp-zgoda.png)
z_katalogiem = "katalog" in sys.argv[3:]  # WHY: prawdziwa praca gemma4 na plikach (zrzuty katalog.png, zapis.png)
# WHY: "tylko-katalog" = same zrzuty katalogu i podglądu - na ZWYKŁYM pulpicie (bez offscreen), bo
#      w trybie offscreen Chromium (widok "Strona") rysuje tła, ale nie tekst
tylko_katalog = "tylko-katalog" in sys.argv[3:]
z_katalogiem = z_katalogiem or tylko_katalog
sys.argv = ["x"]; sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import lamadeck as om
czaty = Path(tempfile.mkdtemp())
_prawdziwy_katalog = om.katalog_rozmow
# WHY: rozmowy z testu w katalogu tymczasowym, ale podpowiedź na ekranie pokazuje zwykłą ścieżkę
om.katalog_rozmow = lambda: _prawdziwy_katalog() if sys._getframe(1).f_code.co_name == "_strona_czat" else czaty
om._wczytaj_jezyk_zapisany = lambda: jezyk
# WHY: działający LamaDeck trzyma już port czatu w przeglądarce - okno zrzutów bierze wolny port,
#      a karta i tak pokazuje zwykły adres (bez tego zrzut Ustawień pokazywał "nie uruchomiono")
import socket
def _wolny_port():
    with socket.socket() as g:
        g.bind(("127.0.0.1", 0)); return g.getsockname()[1]
_uruchom_www, _adresy_www = om.SerwerCzatu.uruchom, om.www_adresy
om.SerwerCzatu.uruchom = lambda self, port, lan: _uruchom_www(self, _wolny_port(), lan)
om.www_adresy = lambda port=None: _adresy_www(om.WWW_PORT_DOMYSLNY)
om._wczytaj_jezyk(jezyk)
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QEventLoop, QTimer
app = QApplication(["lamadeck"]); app.setApplicationName(om.NAZWA_PROGRAMU); om._wczytaj_motyw(app)
wyjscie.mkdir(parents=True, exist_ok=True)

def czekaj(ms):
    p = QEventLoop(); QTimer.singleShot(ms, p.quit); p.exec()

def zrzut(widget, nazwa):
    # WHY: pasek stanu pokazuje ostatni komunikat, np. adres czatu w sieci domowej (Twój adres IP)
    if hasattr(widget, "statusBar"):
        widget.statusBar().clearMessage(); czekaj(50)
    obraz = widget.grab()
    # WHY: grab() okna nie łapie treści QWebEngineView (Chromium rysuje osobno) - widok strony
    #      zrzucany sam i wklejany w swoje miejsce
    if om.QWebEngineView is not None:
        from PyQt6.QtGui import QPainter
        for web in widget.findChildren(om.QWebEngineView):
            if web.isVisible():
                p = QPainter(obraz); p.drawPixmap(web.mapTo(widget, om.QPoint(0, 0)), web.grab()); p.end()
    obraz.save(str(wyjscie / f"{nazwa}.png"))
    print("  ", nazwa)

w = om.MainWindow(); w.resize(1600, 900); w.show()
# WHY: bez rozumowania modelu na zrzutach (zasłaniało odpowiedź) - tylko w tym oknie, ustawienie zostaje
w.widok_czatu.pokaz_myslenie = False
if not tylko_katalog:
    w._przejdz("panel"); czekaj(9000)
    zrzut(w, "panel")
    w._przejdz("hosty"); czekaj(4000); zrzut(w, "hosty")
    w._przejdz("router"); czekaj(5000); zrzut(w, "router")
    w._przejdz("modele"); czekaj(4000)
    w.pole_szukaj_model.setText("qwen3"); w.szukaj_modeli()
    for _ in range(60):
        czekaj(500)
        if w.tabela_wynikow.rowCount() and not w._w_toku("szukaj"): break
    for r in range(w.tabela_wynikow.rowCount()):
        if w.tabela_wynikow.item(r, 0).text() == "qwen3":
            w.tabela_wynikow.selectRow(r); break
    for _ in range(60):
        czekaj(500)
        if w.tabela_wariantow.rowCount(): break
    for r in range(w.tabela_wariantow.rowCount()):
        if "30b-a3b" in w.tabela_wariantow.item(r, 0).text() and "q4_K_M" in w.tabela_wariantow.item(r, 0).text():
            w.tabela_wariantow.selectRow(r); break
    else:
        w.tabela_wariantow.selectRow(0)
    czekaj(800); zrzut(w, "modele")
    w._przejdz("dziennik"); czekaj(4000); zrzut(w, "dziennik")
    w._przejdz("ustawienia"); czekaj(2500); zrzut(w, "ustawienia")
    karta_czatu = w.combo_model_rag.parentWidget().parentWidget()
    zrzut(karta_czatu, "ustawienia-czat")
    # WHAT: okno "Dodaj ArchFlow" - gotowy wpis, bez Twojego tokenu (pole Certyfikat (CA) widać przy HTTP)
    okno_mcp = om.DialogSerwerMcp(dict(om.ARCHFLOW_MCP_HTTP), [], w, archflow=True)
    okno_mcp.show(); czekaj(500); zrzut(okno_mcp, "serwer-mcp"); okno_mcp.close()
    # WHAT: okno zgody na polecenie z konsoli (1.5) - przykładowe polecenie, bez modelu
    projekt = str(Path.home() / "Projekty" / "sklep")
    zgoda = om.DialogPolecenia({"polecenie": "npm test", "katalog": projekt, "siec": False, "git": True,
                                "regula": "npm test", "proste": True,   # WHY: przyciski reguł jak w programie
                                "cel": {"pl": "Uruchamiam testy po zmianie w koszyku.",
                                        "en": "Running the tests after the change in the cart."}[jezyk]}, w)
    zgoda.show(); czekaj(500); zrzut(zgoda, "konsola-zgoda"); zgoda.close()

if z_czatem and not tylko_katalog:
    w._przejdz("czat"); czekaj(3000)
    c = w.combo_czat_model
    for i in range(c.count()):
        if "gemma4" in (c.itemData(i) or "") and "localhost" in (c.itemData(i) or ""):
            c.setCurrentIndex(i); break
    print("   model:", c.currentText())
    # WHY: od 1.5.0 przełączniki "Dostęp w tej rozmowie" zamiast ikon pod polem pytania
    w._przelacz_szukanie_w_internecie(True)
    pytanie = {"pl": "Jakie są nowości w najnowszej wersji Ollamy? Odpowiedz krótko, w kilku punktach.",
               "en": "What's new in the latest Ollama release? Keep it short, a few bullet points."}[jezyk]
    w.pole_czat.setPlainText(pytanie); w.wyslij_czat()
    start = time.time()
    while w._czat_worker is not None and time.time() - start < 900:
        czekaj(1000)
    czekaj(1500)
    print("   odpowiedź w %.0f s, źródeł: %d" % (time.time() - start, len(w._czat[-1].get("zrodla_www", []))))
    w.widok_czatu.verticalScrollBar().setValue(0); czekaj(300)
    print("   serwer www:", w.serwer_www.dziala, "przycisk:", w.btn_czat_www.isVisible())
    zrzut(w, "czat")
    w._przelacz_szukanie_w_internecie(False)

if z_mcp and not tylko_katalog:
    zgody_mcp = []
    def _zgoda_mcp(self):
        # WHY: prawdziwe okno zgody na narzędzie - zrzut pierwszego, potem "Zezwól"
        self.show(); czekaj(400)
        if not zgody_mcp:
            zrzut(self, "mcp-zgoda")
        zgody_mcp.append(1); self.hide(); return om.QDialog.DialogCode.Accepted
    om.DialogNarzedziaMcp.exec = _zgoda_mcp
    # WHY: okno zgody pojawia się przy narzędziach, które coś zmieniają, tylko w tym trybie - ustawiony
    #      w pamięci tego procesu, Twoje Ustawienia zostają bez zmian
    om.zgody_mcp = lambda: "zmiany"
    w._przejdz("czat"); czekaj(1500)
    w.nowa_rozmowa()
    c = w.combo_czat_model
    for i in range(c.count()):
        if "gemma4" in (c.itemData(i) or "") and "localhost" in (c.itemData(i) or ""):
            c.setCurrentIndex(i); break
    w._przelacz_szukanie_w_internecie(False)
    w._przelacz_mcp(True)
    pytanie = {"pl": "Narysuj w ArchFlow diagram mojego domowego AI: przeglądarka i telefon łączą się z LamaDeck, "
                     "a LamaDeck z Ollamą na dwóch komputerach.",
               "en": "Draw a diagram of my home AI in ArchFlow: a browser and a phone connect to LamaDeck, "
                     "and LamaDeck to Ollama on two computers."}[jezyk]
    w.pole_czat.setPlainText(pytanie); w.wyslij_czat()
    start = time.time()
    while w._czat_worker is not None and time.time() - start < 900:
        czekaj(1000)
    czekaj(1500)
    print("   mcp: %.0f s, kroki: %s" % (time.time() - start,
          [(k["nazwa"], k["stan"]) for k in w._czat[-1].get("narzedzia", [])]))
    pasek = w.widok_czatu.verticalScrollBar(); pasek.setValue(pasek.maximum()); czekaj(300)
    zrzut(w, "mcp")
    w._przelacz_mcp(False)

if z_katalogiem:
    import shutil
    # WHAT: mały projekt w ~/.cache (krótka ścieżka na pasku katalogu), po zrzutach usuwany
    projekt = Path.home() / ".cache" / "lamadeck-zrzuty" / ("moja-strona" if jezyk == "pl" else "my-page")
    shutil.rmtree(projekt, ignore_errors=True)
    projekt.mkdir(parents=True)
    (projekt / "index.html").write_text(
        "<!doctype html>\n<html>\n<head>\n  <meta charset=\"utf-8\">\n  <title>Demo</title>\n</head>\n"
        "<body>\n  <h1>" + ("Moja strona" if jezyk == "pl" else "My page") + "</h1>\n</body>\n</html>\n")
    zgody = []
    def _zgoda(self):
        # WHY: prawdziwe okienko zgody - zrzut, potem "Zapisz" (tylko ta zmiana)
        self.resize(900, 520); self.show(); czekaj(400)
        if not zgody:  # WHY: pierwsza zmiana jest najczytelniejsza (dodanie przycisku)
            self.grab().save(str(wyjscie / "zapis.png")); print("   ", "zapis")
        zgody.append(1); self.wybor = "raz"; self.hide()
    om.DialogZmianyPliku.exec = _zgoda
    # WHY: konsola (1.5) - polecenia spoza listy "bez pytania" zatwierdzane jak przyciskiem "Uruchom polecenie"
    def _polecenie(self):
        self.wybor = "raz"; return om.QDialog.DialogCode.Accepted
    om.DialogPolecenia.exec = _polecenie
    w._przejdz("czat"); czekaj(1500)
    w.nowa_rozmowa()
    c = w.combo_czat_model
    # WHY: w trybie "tylko-katalog" lista modeli dopiero się wczytuje (nie było wcześniejszych ekranów)
    for _ in range(60):
        if any("gemma4" in (c.itemData(i) or "") for i in range(c.count())): break
        czekaj(500)
    for i in range(c.count()):
        if "gemma4" in (c.itemData(i) or "") and "localhost" in (c.itemData(i) or ""):
            c.setCurrentIndex(i); break
    w._przelacz_szukanie_w_internecie(False)
    w._ustaw_katalog_roboczy(str(projekt))
    w._przelacz_konsole(True)   # WHY: zrzut pokazuje też krok z konsoli; pamięć projektu jest domyślnie włączona
    pytanie = {"pl": "Dodaj do index.html przycisk, który po kliknięciu zmienia kolor tła na losowy. "
                     "Potem sprawdź poleceniem grep, czy przycisk jest w pliku.",
               "en": "Add a button to index.html that changes the background to a random colour when clicked. "
                     "Then check with grep that the button is in the file."}[jezyk]
    w.pole_czat.setPlainText(pytanie); w.wyslij_czat()
    start = time.time()
    while w._czat_worker is not None and time.time() - start < 900:
        czekaj(1000)
    czekaj(1500)
    print("   katalog: %.0f s, kroki: %s, zgód: %d" % (time.time() - start,
          [(k["nazwa"], k["stan"]) for k in w._czat[-1].get("narzedzia", [])], len(zgody)))
    # WHAT: wynik polecenia rozwinięty w rozmowie ("▾ zwiń wynik") - widać, co zwróciła konsola
    for krok in w._czat[-1].get("narzedzia", []):
        if krok.get("nazwa") == "run_command":
            w.widok_czatu._rozwiniete.add(id(krok))
    w._pokaz_czat(); czekaj(500)
    pasek = w.widok_czatu.verticalScrollBar(); pasek.setValue(pasek.maximum()); czekaj(300)
    zrzut(w, "katalog")
    # WHAT: podgląd zapisanego pliku obok rozmowy - od 1.5 otwiera się jako Kod, strona po kliknięciu "Strona"
    w._otworz_podglad("index.html"); czekaj(800)
    w._tryb_podgladu("strona"); czekaj(3500)
    zrzut(w, "podglad")
    w._zamknij_podglad()
    w._przelacz_konsole(False)
    w._ustaw_katalog_roboczy(None)
    shutil.rmtree(projekt.parent, ignore_errors=True)

if not tylko_katalog:
    w._przejdz("panel"); czekaj(3000)
    okienko = om.OknoZasobnika(w); w.okno_zasobnika = okienko
    okienko.show(); okienko.odswiez(); czekaj(2500); okienko.odswiez(); czekaj(500)
    zrzut(okienko, "zasobnik")
