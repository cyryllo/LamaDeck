# LamaDeck — instrukcja

Co potrafi LamaDeck i jak włączyć każdą jego część. Ekrany są opisane w kolejności, w jakiej
widać je w pasku bocznym. *(In English: [GUIDE.md](GUIDE.md))*

## Instalacja i pierwsze uruchomienie

**Debian / Ubuntu** — repozytorium APT [deb.cyryllo.pl](https://deb.cyryllo.pl) dodajesz raz,
potem LamaDeck aktualizuje się razem z systemem:

```
curl -fsSLo /tmp/cyryllo-archive-keyring.deb https://deb.cyryllo.pl/cyryllo-archive-keyring.deb
sudo apt install /tmp/cyryllo-archive-keyring.deb
sudo apt update && sudo apt install lamadeck
```

Działają też pliki ze [strony wydań](https://github.com/cyryllo/LamaDeck/releases):
`sudo apt install ./cyryllo-archive-keyring.deb ./lamadeck_*_all.deb` (pierwszy dodaje to samo
repozytorium). Jeśli masz LamaDeck z dawnego repozytorium (cyryllo.github.io), zwykłe
`sudo apt update && sudo apt upgrade` samo przeniesie Cię na nowe.

**Każda inna dystrybucja** — pobierz `LamaDeck-<wersja>-x86_64.AppImage` ze strony wydań, potem
`chmod +x LamaDeck-*-x86_64.AppImage` i uruchom. Przy pierwszym starcie zapyta, czy dodać go do menu
aplikacji.

LamaDeck znajdziesz w menu w sekcji **Narzędzia**. Całą resztę — Ollamę, router, SearXNG —
instalujesz już z poziomu programu, każdą jednym przyciskiem.

> Do niczego, co opisuje ta instrukcja, nie potrzebujesz terminala. Gdy coś wymaga uprawnień
> administratora (instalacja Ollamy, zmiana jej ustawień), pojawia się zwykłe okienko hasła KDE.

## Panel główny

![Panel główny](img/pl/panel.png)

Pierwszy ekran pokazuje cały stos na tym komputerze:

- **Ollama** — przełącznik uruchamia i zatrzymuje usługę Ollama. Karta pokazuje hosty online,
  modele wczytane do pamięci i obciążenie karty graficznej.
- **Router LiteLLM** — jeden adres dla wszystkich programów (patrz [Router LiteLLM](#router-litellm)).
- **Zasoby komputera** (szeroka karta poniżej) — CPU, VRAM i RAM, ruch sieciowy i obciążenie
  procesora, odświeżane co dwie sekundy.

**Instalacja usług:** karta czegoś, czego jeszcze nie ma, pokazuje przycisk **Zainstaluj** zamiast
przełącznika. Ollama instaluje się oficjalnym skryptem (pyta o hasło); router instaluje się tylko
dla Twojego konta, bez hasła i bez Dockera. Instalacja idzie w tle, a gdy się
skończy, dostajesz powiadomienie na pulpicie.

Na górze **Wszystkie usługi** uruchamia albo zatrzymuje Ollamę i router we właściwej kolejności,
**Uruchom ponownie** uruchamia je od nowa, a **Zatrzymaj wszystko** zatrzymuje.

## Hosty Ollama

![Hosty Ollama](img/pl/hosty.png)

LamaDeck obsługuje Ollamę na kilku komputerach naraz — na tym i na innych w domowej sieci.

- **Dodaj host** — wpisz adres drugiego komputera (np. `192.168.0.236`). `http://` i port `11434`
  program dopisze sam.
- Na **tamtym komputerze** Ollama musi przyjmować połączenia z sieci. Jeśli też ma LamaDeck:
  *Ustawienia → zmienne środowiskowe Ollamy → przełącznik `OLLAMA_HOST`*, potem **Zapisz**.
- Przy każdym hoście widać wersję Ollamy, czas odpowiedzi, pamięć zajętą przez modele i listę
  modeli (zielona kość pamięci = wczytany, szary dysk = tylko na dysku).
- **Pamięć RAM** tego komputera pokazuje, ile naprawdę zajmuje Ollama. Na komputerach z **APU**
  (grafika wbudowana w procesor) część modelu leży w zwykłym RAM-ie współdzielonym z kartą — widać
  to jako „Ollama X GB + APU Y GB”, szczegóły w dymku.
- **Uruchom ponownie** i **Dziennik** działają tylko dla tego komputera. Tego komputera nie da się
  usunąć z listy; pozostałe hosty mają przycisk usuwania.

## Modele

![Modele](img/pl/modele.png)

**Szukanie i pobieranie modelu:**

1. Wpisz nazwę (np. `qwen3`) i naciśnij **Szukaj**. LamaDeck szuka naraz w oficjalnej bibliotece
   Ollamy i na Hugging Face (pliki GGUF).
2. Kliknij wynik — po prawej zobaczysz wszystkie warianty z **prawdziwym rozmiarem pliku**
   i długością kontekstu.
3. Kliknij wariant. Pod spodem widać szacowaną potrzebną pamięć.
4. Wybierz komputer w **Na host** i naciśnij **Pobierz**. Pasek postępu pokazuje rozmiar
   i prędkość; **Anuluj** przerywa, a kolejne pobieranie zacznie od miejsca, w którym przerwało.

Jeśli znasz dokładną nazwę (`llama3.2:3b`, `hf.co/autor/repo:Q4_K_M`), wpisz ją i naciśnij Enter —
pobieranie zacznie się od razu. Wklejony link do ollama.com albo huggingface.co otwiera warianty
tego modelu.

**Pola obok wyszukiwarki:**

- **Tylko modele MoE** — tylko modele typu mixture of experts. Przy każdym słowie liczą tylko część
  modelu, więc działają dużo szybciej na APU i komputerach bez mocnej karty graficznej.
- **Modele społeczności** — także modele, które na ollama.com opublikowali inni ludzie
  (`autor/model`). Domyślnie są ukryte, bo Ollama ich nie sprawdza.

**Zainstalowane modele** to kafelki ze wszystkich hostów, z filtrami (Czat, Kod, Embedding, Wizja).
Każdy kafelek ma **Załaduj** / **Zwolnij** (do pamięci i z niej), **Kopiuj na host** (pobiera ten
sam model na inny komputer) i przycisk usuwania.

## Czat

![Czat z wyszukiwaniem w internecie](img/pl/czat.png)

Czat z dowolnym modelem na dowolnym hoście, prosto z Ollamy — z plikami, internetem i narzędziami.
Router nie jest do niego potrzebny.

**Podstawy:**

- Model wybierasz w karcie u góry po lewej (nad listą rozmów). Tagi pod nim mówią, co potrafi: *zdjęcia*, *myślenie*, *narzędzia*,
  i czy jest już *w pamięci*.
- **Enter** wysyła, **Shift+Enter** to nowa linia. Gdy model pisze, **Wyślij** zmienia się
  w **Zatrzymaj**.
- **Dopisek w trakcie odpowiedzi:** gdy model myśli albo pisze, a Ty wpiszesz nową wiadomość,
  przycisk zmienia się w **Przerwij i wyślij**. Odpowiedź staje od razu, a Twoja wiadomość idzie
  zaraz potem — wygodne, gdy model za długo myśli albo idzie w złą stronę. To, co zdążył napisać,
  zostaje w rozmowie jako przerwane; jeśli tylko myślał, pusta odpowiedź znika. Tak samo działa
  czat w przeglądarce.
- Pod każdą odpowiedzią: tokeny na sekundę, liczba tokenów i czas. Ta karta pokazuje szczegóły
  i **Kontekst** — ile pamięci rozmowy modelu jest już zajęte. Od 80% pojawia się ostrzeżenie;
  wtedy zacznij **Nową rozmowę**.
- **Myślenie modelu** włącza albo wyłącza rozumowanie w modelach, które myślą przed odpowiedzią
  (qwen3, gemma4…) — wyłączone daje krótką odpowiedź w ułamku sekundy. **Pokazuj rozumowanie**
  pokazuje je w rozmowie.
- Ikony przy odpowiedzi: **kopiuj** odpowiedź, **wygeneruj ponownie** (modelem wybranym teraz —
  wygodne do porównywania modeli) i **popraw** ostatnie pytanie. Ikona nad blokiem kodu kopiuje sam
  kod.

**Załączniki** — przycisk ze spinaczem, przeciągnięcie pliku na okno albo **Ctrl+V** ze zrzutem
ekranu:

- zdjęcia (dla modeli z tagiem *zdjęcia*),
- dokumenty: PDF, Word, Excel, PowerPoint, LibreOffice, EPUB,
- pliki tekstowe: kod, `.txt`, `.md`, `.csv`…
- Pliki powyżej 100 KB (do 20 MB) są przeszukiwane fragmentami zamiast wklejane w całości. Potrzebny
  jest do tego model embeddingów — *Ustawienia → Czat → Model do wyszukiwania w dużych plikach*;
  jeśli żadnego nie masz, przycisk **Pobierz** w tym miejscu pobierze zalecany.

**Linki:** wklej link do pytania, a LamaDeck sam pobierze stronę i dołączy jej tekst.

**Wyszukiwanie w internecie** (odpowiedź podaje źródła [1], [2]…):

1. *Ustawienia → Czat → Wyszukiwanie w internecie → Źródło wyników* — wybierz **SearXNG na tym
   komputerze** i naciśnij **Zainstaluj** (kilka minut, bez hasła). Albo wybierz własny serwer
   SearXNG, albo **Ollamę** z kluczem API z darmowego konta na ollama.com.
2. **Sprawdź wyszukiwanie** pokaże, czy działa.
3. W czacie kliknij przycisk z **globusem** obok spinacza — podświetli się na niebiesko. Od teraz
   każde pytanie jest szukane w internecie, dopóki nie klikniesz go ponownie.

Model pisze 1–3 zapytania, LamaDeck czyta do 5 stron, wybiera fragmenty pasujące do pytania,
a odpowiedź ma pod spodem listę klikalnych źródeł. W dymku widać, co program właśnie robi.

Przycisk z folderem obok globusa włącza **katalog roboczy** — patrz następny rozdział. Przycisk
z **wtyczką** (widać go, gdy w Ustawieniach jest włączony serwer MCP) daje modelowi narzędzia innych
programów — patrz [Serwery MCP](#serwery-mcp). **Otwórz w przeglądarce** u góry ekranu otwiera
bieżącą rozmowę w [czacie w przeglądarce](#czat-w-przeglądarce).

**Rozmowy** zapisują się same po każdej odpowiedzi (tylko na tym komputerze). Lista po lewej je
otwiera i przeszukuje tytuły oraz treść. Prawy klik na rozmowie: **Zmień nazwę** (też dwuklik
albo F2), **Eksportuj do Markdown** albo **Usuń rozmowę**.

## Katalog roboczy

![Model pracuje na plikach w katalogu](img/pl/katalog.png)

Model może pracować wprost na plikach wybranego katalogu — czytać je, przeszukiwać, tworzyć
i zmieniać. Potrzebny jest model z tagiem *narzędzia* (qwen3, gemma4…); przy innych LamaDeck
podpowie, żeby wybrać taki, który to umie.

**Jak z tego korzystać:**

1. W czacie kliknij przycisk z **folderem** obok globusa i wybierz katalog (np. projekt). Pasek nad
   polem wiadomości go pokazuje, razem z tym, czy zapis wymaga Twojej zgody; ✕ na nim zamyka
   katalog.
2. Pytaj zwyczajnie: „co robi ten projekt?”, „dodaj przycisk do index.html”, „napisz grę Tetris
   w jednym pliku HTML”. Gdy prosisz o **napisanie, utworzenie albo zmianę** czegoś, model sam
   zapisuje wynik do pliku w katalogu — nie musisz mówić „zapisz”. W czacie tylko napisze, jakie
   pliki zapisał.
3. Każdy krok widać w odpowiedzi: „› przejrzał katalog roboczy”, „› przeczytał plik: index.html”,
   „› zmienił plik: index.html”. Pod odpowiedzią **Zapisane pliki** wypisują, co model zapisał.
4. Kliknij zapisany plik, a obok rozmowy otworzy się **podgląd** (lewa kolumna chowa się na ten czas,
   ✕ ją przywraca; granicę między rozmową a podglądem możesz przeciągnąć). Trzy widoki: **Kod**
   (z numerami linii), **Zmiany** (co model zmienił w tej sesji) i **Strona** (strona WWW albo gra
   pokazana tak jak w przeglądarce). Podgląd odświeża się sam, gdy model znów zapisze plik. Przycisk
   ze strzałką otwiera plik w domyślnym programie.

   ![Podgląd pliku](img/pl/podglad.png)

   **Strona** potrzebuje modułu QtWebEngine (jest w `.deb` i w AppImage; `install.sh` go instaluje
   albo proponuje). Bez niego **Strona** otwiera plik w przeglądarce.

**Każdy zapis wymaga Twojej zgody.** Zanim cokolwiek zostanie zapisane, okienko pokazuje dokładnie,
co się zmieni (dodane linie na zielono, usunięte na czerwono):

![Zatwierdzanie zmiany](img/pl/zapis.png)

- **Zapisz** — tylko ta zmiana.
- **Zezwalaj w tej sesji** — kolejne zapisy w tym katalogu bez pytania, do zamknięcia LamaDeck.
- **Zezwalaj zawsze dla tego katalogu** — zapamiętane dla tego projektu, także po ponownym
  uruchomieniu.
- **Odrzuć** — plik zostaje bez zmian, a model dostaje informację, żeby jej nie powtarzał.

**Jak często pytać — dla wszystkich katalogów i dla projektu:**

- *Ustawienia → Czat → Zapis w katalogu roboczym* ustawia zachowanie dla każdego nowego katalogu:
  **Pytaj za każdym razem** (domyślnie), **Pytaj raz na sesję** (pierwsza zgoda przepuszcza kolejne
  zapisy do zamknięcia LamaDeck) albo **Zezwalaj zawsze**.
- Konkretny projekt może mieć własny wybór: kliknij **Zapis: … ▾** na pasku katalogu i wybierz
  jedną z tych samych opcji albo **Jak w Ustawieniach**. Wybór projektu wygrywa z domyślnym — możesz
  więc np. wszędzie zezwalać, a w jednym ważnym projekcie dalej pytać.

**Warto wiedzieć:**

- Model nie wyjdzie poza wybrany katalog (także przez `..` ani link symboliczny), nie usuwa plików
  i nie uruchamia poleceń. Na jedno pytanie ma najwyżej 25 kroków. Katalogi ukryte oraz takie jak
  `.git`, `node_modules` czy `venv` są pomijane.
- Zapis długiego pliku (całej gry, długiej strony) na wolniejszym sprzęcie trwa nawet kilka minut:
  model musi wygenerować cały plik, zanim cokolwiek się pojawi. Dymek mówi, że model wciąż pracuje,
  i liczy sekundy; potem pojawia się okienko zgody.
- Przy pracy na plikach wyłącz globus, chyba że naprawdę chcesz szukać w internecie — wyniki
  wyszukiwania zajmują dużą część kontekstu modelu.
- Katalog zapisuje się razem z rozmową i wraca, gdy ją otworzysz.

## Czat w przeglądarce

Ten sam czat co w oknie — te same modele i te same zapisane rozmowy — pod adresem w przeglądarce.
Zaczynasz rozmowę przy komputerze, a kończysz na telefonie.

![Czat w przeglądarce](img/pl/www.png)

**Jak włączyć** — *Ustawienia → Czat w przeglądarce*:

![Czat w przeglądarce w Ustawieniach](img/pl/ustawienia-www.png)

1. Włącz **Czat w przeglądarce**. Działa pod adresem `http://localhost:11500`, tylko na tym
   komputerze. **Otwórz w przeglądarce** u góry ekranu Czat (i *Czat w przeglądarce* w menu ikony
   w zasobniku) otwiera go z rozmową, którą masz otwartą.
2. Dla telefonu albo innego komputera w domu: ustaw **Hasło** (co najmniej 8 znaków), potem włącz
   **Dostęp z sieci domowej**. Karta pokaże adres z IP tego komputera i kod QR — zeskanuj go
   aparatem telefonu i zaloguj się.

**Co działa w przeglądarce** — wszystko z ekranu [Czat](#czat): odpowiedź pisana na bieżąco,
statystyki i kontekst, myślenie wł./wył., wyszukiwanie w internecie ze źródłami, linki w pytaniu,
załączniki (spinacz, przeciągnięcie pliku, wklejony zrzut ekranu), kopiowanie, „ponów” i „popraw”,
zmiana nazwy, eksport do Markdown i usuwanie. Do tego [Katalog roboczy](#katalog-roboczy): przycisk
z folderem, okienko zgody przed każdym zapisem, **Zapisane pliki** pod odpowiedzią i podgląd obok
rozmowy (Kod, Zmiany, Strona). Na telefonie lista rozmów jest pod przyciskiem ☰:

![Na telefonie](img/pl/www-telefon.png)

**Warto wiedzieć:**

- Czat działa, dopóki działa LamaDeck — także schowany w zasobniku (z *Uruchamiaj program po
  zalogowaniu* jest zawsze pod ręką).
- W jednej rozmowie odpowiedź nie pisze się w dwóch miejscach naraz. Gdy pisze się w oknie,
  przeglądarka może tę rozmowę tylko czytać, i odwrotnie. Po zakończeniu oba miejsca pokazują całą
  rozmowę.
- W przeglądarce wybierzesz tylko katalog roboczy wybrany wcześniej w programie (ostatnie i te
  z zapisanych rozmów) — z telefonu nikt nie wskaże dowolnego miejsca na dysku. *Zezwalaj w tej
  sesji* dane w oknie działa też w przeglądarce, i odwrotnie.
- Bezpieczeństwo: domyślnie wyłączony; bez sieci domowej słucha tylko na tym komputerze. W sieci
  domowej każde urządzenie potrzebuje hasła, a jego zmiana wylogowuje wszystkie urządzenia.
  Połączenie to zwykłe HTTP (bez szyfrowania), więc włączaj to tylko w zaufanej sieci domowej.
  Strona z katalogu roboczego działa w piaskownicy i nie dostanie się do czatu.
- Ustawienia, modele i usługi zmieniasz tylko w programie.

## Serwery MCP

Czat może korzystać z narzędzi innych programów przez **MCP** (Model Context Protocol). Na przykład
ArchFlow rysuje diagramy: poproś *„Narysuj w ArchFlow diagram mojego homelaba”*, a model sam zbuduje
diagram i poda do niego link. Działa w oknie programu i w czacie w przeglądarce.

**Jak dodać serwer** — *Ustawienia → Czat → Serwery MCP*:

![Okno serwera MCP](img/pl/serwer-mcp.png)

- **Dodaj ArchFlow** wypełnia pola za Ciebie. W ArchFlow w Dockerze włącz MCP (ustaw `MCP_TOKEN`
  w pliku `.env` kontenera i uruchom go ponownie), a w LamaDeck wpisz adres
  `http://<serwer>:9500/mcp` i ten sam token. Bez Dockera wybierz **Polecenie**:
  `npx -y archflow-mcp@latest` (wymaga Node.js) ze zmienną `ARCHFLOW_URL` albo `ARCHFLOW_DIR`
  (folder na diagramy).
- **Dodaj serwer** — dowolny inny serwer MCP: pod **adresem HTTP** (z tokenem albo bez) albo jako
  **polecenie** uruchamiane na tym komputerze, ze zmiennymi środowiskowymi (`KLUCZ=WARTOŚĆ`,
  jedna na linię).
- Adres może zaczynać się od `http://` albo `https://`. W sieci domowej zwykle wystarczy `http://`,
  do serwera w internecie użyj `https://`. Certyfikat z zaufanego urzędu (np. Let's Encrypt)
  działa od razu. Jeśli serwer ma własny certyfikat, wskaż jego plik w polu **Certyfikat (CA)**.
- **Sprawdź połączenie** pokazuje liczbę narzędzi serwera albo czytelny błąd. Przełącznikiem przy
  serwerze wyłączysz go bez usuwania.

![Model rysuje diagram w ArchFlow](img/pl/mcp.png)

**W czacie** włącz przycisk z wtyczką obok globusa. Model potrzebuje tagu *narzędzia* (np. qwen3,
gemma4). Każde użycie narzędzia widać w odpowiedzi, np. „› użył narzędzia: build_diagram (ArchFlow)”.

Przykładowy wynik takiej rozmowy w ArchFlow:

![Diagram narysowany przez model w ArchFlow](img/pl/archflow.png)

![Pytanie o zgodę na narzędzie](img/pl/mcp-zgoda.png)

**Zgody** — *Pytaj o zgodę na narzędzia MCP*: **Tylko przed usuwaniem** (domyślnie) albo **Przed
każdym, które coś zmienia**. Narzędzia tylko do odczytu działają zawsze bez pytania. Okienko pokazuje
serwer, narzędzie i dokładnie to, co model chce przekazać.

**Warto wiedzieć:**

- Opisy narzędzi zajmują kilka tysięcy tokenów. Program ostrzeże, gdy okno kontekstu jest mniejsze
  niż 32k — zwiększ wtedy `OLLAMA_CONTEXT_LENGTH` w Ustawieniach. Najlepiej radzą sobie większe
  modele (np. qwen3:30b-a3b, gemma4:26b); modele 7–8B często się gubią.
- Serwer-polecenie startuje przy pierwszym użyciu i działa do zamknięcia programu.
- Token zapisuje się w ustawieniach programu otwartym tekstem.
- Gdy serwer jest niedostępny, odpowiedź idzie dalej bez jego narzędzi, a nad polem pytania pojawia
  się uwaga.

## Router LiteLLM

![Router LiteLLM](img/pl/router.png)

Router daje wszystkim programom jeden adres, `http://localhost:4000/v1` (zgodny z API OpenAI), za
którym są modele ze wszystkich Twoich hostów.

- **Uruchom** go startuje. Zmiany tras działają po **Uruchom ponownie router** — przypomina o tym
  pasek.
- **Dodaj alias** — stała nazwa, np. `code` albo `chat`, dla wybranego modelu. Programy używają
  aliasu, więc model za nim zmienisz bez zmieniania czegokolwiek w nich.
- **Gdy model jest na kilku hostach** — na zmianę, najmniej zajęty albo najszybszy.
- **Wszystkie modele** — które modele router udostępnia pod własnymi nazwami.
- **Połącz program** → **Config dla Continue...** — gotowe ustawienia dla **Continue.dev**
  (`config.yaml` do skopiowania, aliasy na początku). Z tego samego adresu mogą korzystać Twoje
  własne skrypty.
- **Klucz API** — domyślnie wyłączony (modeli może używać każdy w Twojej sieci); włączony trafia
  od razu do ustawień Continue.

## Dziennik

![Dziennik](img/pl/dziennik.png)

Komunikaty Ollamy, LiteLLM, SearXNG i samego LamaDeck w jednym miejscu. Przyciski na
górze filtrują po usłudze. Błędy mają **proste wyjaśnienie**, co znaczą, a gdy to pasuje — link do
hosta. **Zapisz do pliku** zachowuje dziennik, **Wyczyść widok** tylko go chowa.

Do dziennika usługi Ollama potrzebne jest pozwolenie: **Wczytaj teraz** czyta go jednorazowo (pyta
o hasło), **Zezwól na stałe** dopisuje Twoje konto do grupy `systemd-journal` (działa po ponownym
zalogowaniu).

## Ustawienia

![Ustawienia](img/pl/ustawienia.png)

- **Język interfejsu** — siedem języków, zmiana od razu.
- **Autostart** — Ollama razem z systemem, router po zalogowaniu.
- **Ikona w zasobniku systemowym** i **Uruchamiaj program po zalogowaniu** — patrz
  [Zasobnik systemowy](#zasobnik-systemowy).
- **Wersje i aktualizacje** — **Sprawdź aktualizacje** dla Ollamy, LiteLLM i SearXNG. Nic nie
  aktualizuje się samo.
- **Czat** — model do wyszukiwania w dużych plikach, domyślne uprawnienie zapisu w katalogu
  roboczym (patrz [Katalog roboczy](#katalog-roboczy)) i źródło wyszukiwania w internecie (patrz
  [Czat](#czat)):

![Ustawienia czatu](img/pl/ustawienia-czat.png)

- **Serwery MCP** (w karcie Czat) — narzędzia innych programów dla modelu (patrz
  [Serwery MCP](#serwery-mcp)).
- **Czat w przeglądarce** — włączenie, port, dostęp z sieci domowej z hasłem, adres i kod QR
  (patrz [Czat w przeglądarce](#czat-w-przeglądarce)).
- **Zmienne środowiskowe Ollamy** (niżej na tym samym ekranie) — każda z krótkim opisem.
  **Zastosuj zalecane wartości** wypełnia formularz punktem startowym (kontekst 16k tokenów,
  30 minut w pamięci, dwa modele naraz, Vulkan dla grafiki AMD) — tylko wypełnia, więc najpierw go
  przejrzyj. **Zapisz** zapisuje wszystko naraz i raz uruchamia Ollamę ponownie (pyta o hasło).

### Open WebUI ze starszej wersji

Starsze wersje LamaDeck potrafiły zainstalować Open WebUI. Od 1.4.0 nie jest on już częścią
programu — jego rolę przejęły wbudowany [Czat](#czat) i [czat w przeglądarce](#czat-w-przeglądarce).
Jeśli Open WebUI wciąż jest na Twoim komputerze, LamaDeck przy pierwszym starcie pokaże jedno okno
z informacją (**Przejdź do Ustawień** albo **Później**), a w karcie **Wersje i aktualizacje** pojawi
się wiersz *Open WebUI · nie jest już częścią programu* z przyciskiem **Odinstaluj...**. Wiersz widać
tylko, dopóki Open WebUI jest zainstalowany.

**Odinstaluj...** najpierw prosi o potwierdzenie. Open WebUI trzyma swoje dane (konta, rozmowy,
wgrane pliki) we własnym katalogu programu, więc znikają razem z nim. Dlatego, gdy jakieś dane są,
okno **Dane Open WebUI** pyta, co z nimi zrobić:

- **Zrób kopię i odinstaluj** — wybierasz, gdzie zapisać plik `.zip` z danymi, potem program się
  odinstalowuje,
- **Usuń bez kopii** — pyta jeszcze raz, potem usuwa wszystko,
- **Anuluj** — nic się nie zmienia.

Potem LamaDeck zatrzymuje Open WebUI, usuwa jego usługę użytkownika (`open-webui.service`)
i odinstalowuje program (`uv tool uninstall open-webui`). Nic nie znika bez Twojej odpowiedzi.

## Zasobnik systemowy

![Okienko w zasobniku](img/pl/zasobnik.png)

Włącz *Ustawienia → Ikona w zasobniku systemowym*. Wtedy:

- lewy klik na ikonie — to małe okienko: przełączniki usług, CPU / VRAM / RAM, modele w pamięci,
  **Otwórz czat** i **Otwórz panel zarządzania**,
- środkowy klik — główne okno, prawy — menu z **Zakończ** (i **Czat w przeglądarce**, gdy jest
  włączony),
- zamknięcie okna tylko chowa je do zasobnika; program kończysz przez **Zakończ** w menu ikony,
- **Uruchamiaj program po zalogowaniu** startuje LamaDeck od razu schowany w zasobniku,
- po aktualizacji po prostu uruchom LamaDeck jeszcze raz: nowa wersja prosi działającą starą o
  zamknięcie i zajmuje jej miejsce (od 1.3.1; wersję 1.3.0 i starsze zamknij raz przez **Zakończ**).

## Gdzie są Twoje dane

| Co | Gdzie |
|---|---|
| Ustawienia | `~/.config/LamaDeck/LamaDeck.conf` |
| Rozmowy z czatu (wspólne dla okna i przeglądarki) | `~/.local/share/LamaDeck/czaty/` |
| SearXNG | `~/.local/share/LamaDeck/searxng/`, ustawienia w `~/.config/LamaDeck/searxng/` |
| Ustawienia routera | `~/.config/LamaDeck/litellm_config.yaml` |

Usunięcie ani aktualizacja LamaDeck ich nie ruszają. Nic nie wychodzi z Twojego komputera poza
wyszukiwaniem w internecie, które włączasz sam.

## Problemy

- **Host jest „offline”** — sprawdź, czy komputer jest włączony i czy Ollama na nim przyjmuje
  połączenia z sieci (`OLLAMA_HOST`, patrz [Hosty Ollama](#hosty-ollama)). Dziennik wyjaśni błąd.
- **Model zapomina początek rozmowy** — kontekst jest pełny (pasek w czacie robi się czerwony).
  Zacznij nową rozmowę albo zwiększ `OLLAMA_CONTEXT_LENGTH` w Ustawieniach.
- **Duży plik albo wyszukiwanie długo czeka** — obok modelu czatu wczytuje się model embeddingów.
  Przy `OLLAMA_MAX_LOADED_MODELS=2` (jedna z zalecanych wartości) oba zostają w pamięci.
- **Wyszukiwanie nie daje wyników** — naciśnij *Sprawdź wyszukiwanie* w Ustawieniach; SearXNG mógł
  zostać zatrzymany. Niektóre wyszukiwarki czasem pytają o captchę — SearXNG korzysta wtedy
  z pozostałych.

- **Telefon nie otwiera czatu w przeglądarce** — telefon musi być w tej samej sieci, a *Dostęp
  z sieci domowej* włączony. Zapora na komputerze (np. `ufw`) może blokować port — zezwól na
  `11500/tcp`. Gdy karta pokazuje *Nie wystartował*, port zajmuje inny program — zmień **Port**.

- **Po aktualizacji dalej uruchamia się stara wersja** — działająca kopia jest starsza niż 1.3.1
  i nie wie, że ma ustąpić: zamknij ją raz (ikona w zasobniku → **Zakończ**) i uruchom LamaDeck
  ponownie. Jeśli kiedyś instalowałeś go przez `install.sh`, a teraz używasz `.deb`, usuń starą
  kopię poleceniem `./install.sh --uninstall` — jej wpis w menu może dalej uruchamiać starą wersję.
  Przy apt najpierw `sudo apt update`, żeby apt w ogóle zobaczył nową wersję.

- **Serwer MCP zgłasza „certyfikat nie jest zaufany”** — serwer ma własny (wystawiony samodzielnie)
  certyfikat. Wskaż jego plik w polu **Certyfikat (CA)** przy tym serwerze (*Ustawienia → Czat →
  Serwery MCP → Zmień*). Tylko publiczny certyfikat, nigdy klucz prywatny.

- **Model pokazuje kod w czacie zamiast go zapisać** — sprawdź, czy widać pasek katalogu (katalog
  jest wybrany) i czy model ma tag *narzędzia*. Mniejsze modele czasem ignorują polecenie; wtedy
  wystarczy napisać „zapisz to”.

Znalazłeś błąd? [Zgłoś go na GitHubie](https://github.com/cyryllo/LamaDeck/issues).
