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

**Ekran:** gdy ekran Czat jest otwarty, zapisane rozmowy są w głównym pasku bocznym, pod pozycją
**Czat** (patrz [Rozmowy](#rozmowy) niżej). Obok jest kolumna czatu: u góry karta modelu, pod nią
karta **Pliki** z katalogiem roboczym (patrz [Katalog roboczy](#katalog-roboczy)). Resztę okna
zajmuje sama rozmowa.

**Podstawy:**

- Model wybierasz w karcie u góry kolumny czatu. Linia pod nim podaje jego rozmiar i host, a tagi
  mówią, co potrafi: *zdjęcia*, *myślenie*, *narzędzia*, i czy jest już *w pamięci*.
- **Enter** wysyła, **Shift+Enter** to nowa linia. Gdy model pisze, **Wyślij** zmienia się
  w **Zatrzymaj**.
- **Dopisek w trakcie odpowiedzi:** gdy model myśli albo pisze, a Ty wpiszesz nową wiadomość,
  przycisk zmienia się w **Przerwij i wyślij**. Odpowiedź staje od razu, a Twoja wiadomość idzie
  zaraz potem — wygodne, gdy model za długo myśli albo idzie w złą stronę. To, co zdążył napisać,
  zostaje w rozmowie jako przerwane; jeśli tylko myślał, pusta odpowiedź znika. Tak samo działa
  czat w przeglądarce.
- Każda odpowiedź podaje tokeny na sekundę, liczbę tokenów i czas. W karcie modelu jest jedna linia
  **Ostatnia odpowiedź: 15.1 tok/s · 20.6 s** — po najechaniu na nią zobaczysz generowanie,
  przetwarzanie pytania, tokeny i czas całkowity. Pasek **Kontekst** nad nią pokazuje, ile pamięci
  rozmowy modelu jest już zajęte. Od 80% pojawia się ostrzeżenie; wtedy zacznij **Nową rozmowę**.
- **Myślenie modelu** włącza albo wyłącza rozumowanie w modelach, które myślą przed odpowiedzią
  (qwen3, gemma4…) — wyłączone daje krótką odpowiedź w ułamku sekundy. **Pokazuj rozumowanie**
  pokazuje je w rozmowie.
- Ikony przy odpowiedzi: **kopiuj** odpowiedź, **wygeneruj ponownie** (modelem wybranym teraz —
  wygodne do porównywania modeli) i **popraw** ostatnie pytanie. Ikona nad blokiem kodu kopiuje sam
  kod.
- Pod polem pytania są tylko spinacz (załączniki) i **Wyślij**.

**Dostęp w tej rozmowie** — w karcie modelu, pod wyborem modelu i przełącznikami *Myślenie modelu*
/ *Pokazuj rozumowanie*, są przełączniki tego, co model może poza samą rozmową (włączony
przełącznik jest bursztynowy):

- **Internet** — wyszukiwanie w internecie w odpowiedziach (patrz niżej) i dostęp do sieci dla
  poleceń w konsoli. Jeden przełącznik do obu.
- **Katalog roboczy** — model pracuje na plikach wybranego katalogu (patrz
  [Katalog roboczy](#katalog-roboczy)). Włączenie otwiera wybór folderu; potem karta **Pliki**
  niżej pokazuje ścieżkę katalogu, przycisk z folderem (inny katalog), **Zapis: … ▾** i pliki
  katalogu.
- **Konsola** — model uruchamia polecenia w katalogu roboczym (patrz [Konsola](#konsola)). Działa
  tylko z katalogiem roboczym i gdy działa piaskownica; inaczej jest wyszarzona, a dymek mówi
  dlaczego.
- **Serwery MCP** — narzędzia innych programów (patrz [Serwery MCP](#serwery-mcp)). Wyszarzone,
  dopóki nie włączysz serwera w Ustawieniach.
- **Pamięć projektu** — model pamięta projekt między rozmowami (patrz
  [Pamięć projektu](#pamięć-projektu-agentsmd)). Działa z katalogiem roboczym, domyślnie włączona.

Przełączniki zapisują się razem z rozmową: gdy otworzysz starszą rozmowę, wracają jej katalog
i przełączniki. **Nowa rozmowa** zaczyna ze wszystkim wyłączonym. Po najechaniu na przełącznik
zobaczysz, co robi. Gdy okno jest niskie, karta modelu się przewija.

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
3. W czacie włącz **Internet** w *Dostęp w tej rozmowie*. Od teraz model może szukać w internecie
   w tej rozmowie, dopóki go nie wyłączysz.

**Szuka tylko wtedy, gdy pytanie tego wymaga.** Model z tagiem *narzędzia* (qwen3, gemma4…) sam
decyduje i szuka tylko tego, czego pewnie nie wie — wiadomości, wersji, cen, dokumentacji; każde
wyszukiwanie widać jako krok „› szukał w internecie: …”. Inne modele najpierw układają zapytania
i mówią, kiedy szukać nie trzeba (powitanie, pytanie o kod) — wtedy nic nie idzie do wyszukiwarki.
Gdy szuka: model pisze 1–3 zapytania, LamaDeck czyta do 5 stron, wybiera fragmenty pasujące do pytania,
a odpowiedź ma pod spodem listę klikalnych źródeł. W dymku widać, co program właśnie robi.

**Otwórz w przeglądarce** u góry ekranu otwiera bieżącą rozmowę w
[czacie w przeglądarce](#czat-w-przeglądarce). **Nowy projekt...** obok **Nowa rozmowa** zaczyna
rozmowę od razu przygotowaną do pracy nad projektem (patrz [Katalog roboczy](#katalog-roboczy)).

### Rozmowy

Rozmowy zapisują się same po każdej odpowiedzi (tylko na tym komputerze). Gdy ekran Czat jest
otwarty, główny pasek boczny pokazuje je pod pozycją **Czat**: pole **Szukaj w rozmowach...**
(przeszukuje tytuły i treść) i listę — w każdej pozycji tytuł, a pod nim data i model. Kliknięcie
otwiera rozmowę. Prawy klik na rozmowie: **Zmień nazwę** (też dwuklik albo F2), **Eksportuj do
Markdown** albo **Usuń rozmowę** (też klawisz Delete). Po najechaniu na listę zobaczysz, gdzie
rozmowy są zapisane. Na pozostałych ekranach pasek boczny wygląda zwyczajnie.

## Katalog roboczy

![Model pracuje na plikach w katalogu](img/pl/katalog.png)

Model może pracować wprost na plikach wybranego katalogu — czytać je, przeszukiwać, tworzyć
i zmieniać. Potrzebny jest model z tagiem *narzędzia* (qwen3, gemma4…); przy innych LamaDeck
podpowie, żeby wybrać taki, który to umie.

**Jak z tego korzystać:**

1. W czacie włącz **Katalog roboczy** w *Dostęp w tej rozmowie* i wybierz katalog (np. projekt)
   — albo naciśnij **Wybierz katalog...** w karcie **Pliki**. Karta pokaże wtedy katalog (patrz
   [Karta Pliki](#karta-pliki) niżej). Wyłączenie przełącznika zamyka katalog.
2. Pytaj zwyczajnie: „co robi ten projekt?”, „dodaj przycisk do index.html”, „napisz grę Tetris
   w jednym pliku HTML”. Gdy prosisz o **napisanie, utworzenie albo zmianę** czegoś, model sam
   zapisuje wynik do pliku w katalogu — nie musisz mówić „zapisz”. W czacie tylko napisze, jakie
   pliki zapisał.
3. Każdy krok widać w odpowiedzi: „› przejrzał katalog roboczy”, „› przeczytał plik: index.html”,
   „› zmienił plik: index.html”. Pod odpowiedzią **Zapisane pliki** wypisują, co model zapisał.
4. Kliknij zapisany plik (albo dowolny plik w karcie **Pliki**), a obok rozmowy otworzy się
   **podgląd**: rozmowa zwęża się do mniej więcej połowy miejsca (granicę między rozmową a podglądem
   możesz przeciągnąć), a ✕ zamyka podgląd. Plik otwiera się zawsze w widoku **Kod** (z numerami
   linii); **Zmiany** pokazują, co model zmienił w tej sesji, **Strona** (tylko dla `.html` i `.svg`,
   po kliknięciu) pokazuje stronę WWW albo grę tak jak w przeglądarce, a **Obraz** pokazuje zdjęcie
   (`.png`, `.jpg`, `.gif`, `.webp`, `.svg`…) zmniejszone do panelu, z wymiarami w pikselach —
   zdjęcia otwierają się od razu jako **Obraz**. Pliki Markdown (`.md`) otwierają się jako
   **Markdown** — nagłówki, listy, tabele, kod i obrazki z katalogu; linki do innych plików
   otwierają je w podglądzie, a pola wyboru list zadań (`- [ ]`) zaznaczasz i odznaczasz
   kliknięciem (potem **Zapisz**). Podgląd odświeża się sam, gdy model znów zapisze plik. Przycisk ze strzałką otwiera plik w domyślnym programie.
5. **Kod** to edytor: popraw coś sam i kliknij **Zapisz** (albo Ctrl+S). Do zapisu nagłówek mówi
   „Niezapisane zmiany”. Jeśli w trakcie Twojej edycji model zmieni plik, Twoje poprawki zostają, a
   uwaga o tym mówi — **Zapisz** nadpisze wtedy wersję modelu, **Wczytaj z dysku** porzuci Twoje
   poprawki. Zamknięcie podglądu, otwarcie innego pliku albo innej rozmowy z niezapisanymi
   zmianami najpierw pyta. Pliki ponad 2 MB i pliki, które nie są tekstem UTF-8, są tylko do
   podglądu. Plik z końcami linii Windows (CRLF) je zachowuje.

   ![Podgląd pliku](img/pl/podglad.png)

   **Strona** potrzebuje modułu QtWebEngine (jest w `.deb` i w AppImage; `install.sh` go instaluje
   albo proponuje). Bez niego **Strona** otwiera plik w przeglądarce.

### Karta Pliki

Karta **Pliki** w kolumnie czatu, pod kartą modelu, pokazuje katalog roboczy otwartej rozmowy:

- nagłówek **Pliki** ze ścieżką katalogu, przyciskiem z folderem (wybiera inny katalog) i
  przyciskiem odświeżania,
- **Zapis: … ▾** pokazuje i zmienia, czy zapis w tym katalogu wymaga Twojej zgody (patrz niżej),
- drzewo katalogu: najpierw katalogi, potem pliki, alfabetycznie. Pomijane jest to samo co dla
  modelu (`.git`, `node_modules`, `venv`, pliki ukryte…). Kliknięcie katalogu go rozwija albo
  zwija; kliknięcie pliku otwiera go w podglądzie po prawej (**Kod**, a gdy pasują także **Zmiany** / **Strona** / **Obraz**) —
  **Kod** to też edytor (**Zapisz** / Ctrl+S).
- Prawy klik na pliku albo folderze: **Zmień nazwę...** (też F2) i **Usuń...** (też klawisz Delete).
  Usuwanie najpierw pyta i przenosi do kosza systemu, więc da się to odzyskać.
- Pliki zapisane przez model w tej rozmowie mają kropkę: bursztynowa = zmieniony, zielona = nowy
  (dymek mówi który).

Drzewo odświeża się samo — po każdym kroku modelu, po zakończeniu odpowiedzi i co kilka sekund, więc
widać też pliki dodane np. poleceniem w konsoli. Bez katalogu roboczego karta pokazuje krótką
podpowiedź i przycisk **Wybierz katalog...**.

### Nowy projekt

**Nowy projekt...** (obok **Nowa rozmowa** u góry ekranu Czat) ustawia wszystko w jednym okienku:
**Nazwa projektu** (nazwa folderu, jeśli nie wpiszesz własnej), **Katalog roboczy** (**Wybierz...**),
**Zapis plików** oraz przełączniki **Internet**, **Konsola**, **Serwery MCP** i **Pamięć projektu (AGENTS.md)**.
**Rozpocznij** otwiera
nową rozmowę z tymi ustawieniami i od razu zapisuje ją pod nazwą projektu, **Anuluj** niczego nie
zmienia. Wszystko zmienisz później w *Dostęp w tej rozmowie*.

Na liście rozmów w pasku bocznym projekty (rozmowy z katalogiem roboczym) mają bursztynową ikonę
folderu, a zwykłe czaty szary dymek; dymek nad projektem pokazuje jego katalog. Czat w przeglądarce
oznacza je tak samo.

### Pamięć projektu (AGENTS.md)

Model nie pamięta wcześniejszych rozmów. Pamięć projektu to krótki plik `AGENTS.md` w katalogu
roboczym — czym jest projekt, ustalenia, struktura, co zostało do zrobienia, krótka historia:

- **LamaDeck czyta go za model** przy każdej odpowiedzi (pierwsze 12 tys. znaków; resztę dłuższego
  pliku model przeczyta sam). Nowa rozmowa w tym samym katalogu zaczyna ze wszystkim, co ustaliły
  poprzednie. Nazwy `AGENTS.md` szukają też inne narzędzia dla programistów.
- **Model sam go uzupełnia** po ważniejszej pracy — w odpowiedzi widać krok „› zaktualizował pamięć
  projektu: AGENTS.md”. Jak każdy zapis, wymaga Twojej zgody.
- **Podsumuj** (mały przycisk pod przełącznikiem, obok „AGENTS.md · 2,4 KB”) działa także wtedy, gdy
  model zapomniał: model pisze nową wersję z tej rozmowy, a okno pokazuje zmianę — **Zapisz**,
  **Popraw** (nowa wersja otwiera się w edytorze po prawej, poprawiasz ją i zapisujesz) albo **Odrzuć**.

Przełącznik **Pamięć projektu** jest w *Dostęp w tej rozmowie*; jest włączony zawsze, gdy rozmowa ma
katalog roboczy, i zapisuje się razem z rozmową. W drzewie plików `AGENTS.md` ma bursztynową ikonę.
Czat w przeglądarce ma ten sam przełącznik i **Podsumuj**.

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
- Konkretny projekt może mieć własny wybór: kliknij **Zapis: … ▾** w karcie **Pliki** i wybierz
  jedną z tych samych opcji albo **Jak w Ustawieniach**. Wybór projektu wygrywa z domyślnym — możesz
  więc np. wszędzie zezwalać, a w jednym ważnym projekcie dalej pytać.

**Warto wiedzieć:**

- Model nie wyjdzie poza wybrany katalog (także przez `..` ani link symboliczny) i nie usuwa plików.
  Polecenia uruchamia tylko z włączoną [Konsolą](#konsola). Na jedno pytanie ma najwyżej 25 kroków.
  Katalogi ukryte oraz takie jak `.git`, `node_modules` czy `venv` są pomijane.
- Zapis długiego pliku (całej gry, długiej strony) na wolniejszym sprzęcie trwa nawet kilka minut:
  model musi wygenerować cały plik, zanim cokolwiek się pojawi. Dymek mówi, że model wciąż pracuje,
  i liczy sekundy; potem pojawia się okienko zgody.
- Przy pracy na plikach zostaw **Internet** wyłączony, chyba że naprawdę chcesz szukać w internecie
  albo polecenie potrzebuje sieci — wyniki wyszukiwania zajmują dużą część kontekstu modelu.
- Katalog i przełączniki zapisują się razem z rozmową i wracają, gdy ją otworzysz.

## Konsola

Z włączoną konsolą model może uruchamiać polecenia w katalogu roboczym: testy, budowanie,
`git status` / `git diff`, skrypty projektu. Czyta wynik i pracuje dalej — np. poprawia kod
i jeszcze raz puszcza testy. Potrzebny jest model z tagiem *narzędzia* (tak jak do katalogu
roboczego).

**Jak z tego korzystać:**

1. W *Dostęp w tej rozmowie* włącz **Katalog roboczy** (wybierz katalog), a potem **Konsola**.
   Albo ustaw jedno i drugie naraz przez **Nowy projekt...**.
2. Pytaj zwyczajnie: „uruchom testy i popraw to, co nie przechodzi”, „zbuduj projekt”, „co się
   zmieniło od ostatniego commita?”.
3. Przed każdym poleceniem okienko pyta o Twoją zgodę.
4. Każde polecenie widać w odpowiedzi jako krok, np. „› uruchomił: npm test (3,1 s)”, „› uruchomił:
   npm test - kod wyjścia 1 (2,4 s)” albo „› odrzuciłeś polecenie: …”. **▸ pokaż wynik** obok rozwija blok kodu
   wprost w rozmowie — `$ polecenie` i to, co wypisało, z ikoną kopiowania; **▾ zwiń wynik** go
   zwija.

**Każde polecenie wymaga Twojej zgody** — okienko **Model chce uruchomić polecenie**:

![Zgoda na polecenie](img/pl/konsola-zgoda.png)

- u góry krótkie uzasadnienie modelu, pod nim dokładne polecenie,
- niżej gdzie i jak się uruchomi: „w katalogu: ~/projekt · bez dostępu do internetu · limit 2 min”
  (albo *z dostępem do internetu*),
- gdy katalog nie jest w repozytorium git, ostrzeżenie: *zmian w plikach nie cofniesz*,
- **Uruchom polecenie** je uruchamia, **Odrzuć** nie (model dostaje informację, że odmówiłeś),
- **Zawsze pozwalaj: npm test** uruchamia je i od teraz pozwala bez pytania na polecenia
  zaczynające się od `npm test`; **Blokuj: npm test** odrzuca je i od teraz odmawia im bez pytania.

Enter nie uruchomi polecenia; trzeba kliknąć przycisk.

**Polecenia bez pytania i zablokowane** — *Ustawienia → Czat → Konsola* mają dwie listy, jedna
reguła w linii; reguła pasuje do początku polecenia (`npm test` pasuje też do
`npm test -- --watch`):

- **Bez pytania** — na start tylko polecenia, które czytają: `ls`, `pwd`, `cat`, `head`, `tail`,
  `wc`, `grep`, `git status`, `git diff`, `git log`, `git show` (**Przywróć domyślne** je przywraca).
  Działają tylko dla prostych poleceń: przy `;`, `|`, `&`, `>`, `<` albo `$(...)` LamaDeck zawsze
  pyta — po takich znakach dalej może być wszystko. W odpowiedzi takie polecenie widać jako
  „› uruchomił bez pytania: …”.
- **Zawsze zablokowane** — np. `git push`, `sudo`: model dostaje odmowę bez pytania Cię („›
  zablokowane w Ustawieniach: …”), także gdy polecenie jest schowane w dłuższym łańcuchu. To
  wygoda, nie zabezpieczenie — zabezpieczeniem jest piaskownica.

Przyciski **Zawsze pozwalaj** / **Blokuj** w okienku zgody dopisują reguły do tych list.

**Piaskownica** — polecenia działają w [bubblewrap](https://github.com/containers/bubblewrap):

- zapisywać mogą tylko w katalogu roboczym; reszta systemu jest tylko do odczytu,
- reszta katalogu domowego jest ukryta (klucze SSH, hasła z przeglądarki, inne projekty); programy
  zainstalowane dla Twojego użytkownika (`~/.local/bin`, uv, nvm, cargo, go, bun, deno) są widoczne
  tylko do odczytu, więc Twoje narzędzia działają,
- `/run`, `/tmp`, `/media` i `/mnt` są puste — bez dostępu do sesji pulpitu (DBus), ssh-agenta
  i innych dysków,
- sieć tylko z włączonym przełącznikiem **Internet** (np. do `npm install` albo `pip install`),
- jedno polecenie trwa najwyżej 2 minuty — nie nadaje się do serwerów deweloperskich ani
  obserwatorów zmian (`npm run dev`, `--watch`), które same się nie kończą,
- **Zatrzymaj** kończy polecenie razem ze wszystkimi jego procesami.

**Warto wiedzieć:**

- Model dostaje do ok. 20 000 znaków wyniku (początek i koniec, bo tam zwykle są błędy); rozmowa
  zapisuje do 100 000 znaków, a **pokaż wynik** wyświetla ok. 30 000 z nich (też początek i koniec).
- Polecenia i ich wyniki zapisują się razem z rozmową i trafiają do eksportu do Markdown (długi
  wynik jest tam skrócony).
- Konsola potrzebuje pakietu `bubblewrap`. `.deb` go instaluje, `install.sh` go proponuje,
  a AppImage korzysta z `bwrap` z systemu. Bez niego przełącznik **Konsola** jest wyszarzony —
  zainstaluj pakiet (Debian/Ubuntu: `sudo apt install bubblewrap`).
- Konsola działa też w [czacie w przeglądarce](#czat-w-przeglądarce), z tym samym okienkiem zgody.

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
zmiana nazwy, eksport do Markdown i usuwanie. Do tego [Katalog roboczy](#katalog-roboczy): okienko
zgody przed każdym zapisem, **Zapisane pliki** pod odpowiedzią i podgląd obok rozmowy (Kod, Zmiany,
Strona, Obraz — Kod z edycją i **Zapisz**, Ctrl+S); oraz [Konsola](#konsola): to samo okienko **Model chce uruchomić polecenie** (**Odrzuć** /
**Uruchom polecenie**) i **pokaż wynik** przy każdym poleceniu.

**Dostęp w tej rozmowie** to ramka w panelu bocznym: przełącznik **Internet**, **Katalog roboczy**
(lista katalogów) z trybem zapisu pod spodem, **Konsola** i **Serwery MCP** — te same przełączniki
co w oknie. Pod nią sekcja **Pliki** pokazuje to samo drzewo katalogu roboczego co
[karta Pliki](#karta-pliki) w oknie; kliknięcie pliku otwiera panel podglądu. Działa też w nowej
rozmowie, gdy wybierzesz katalog. Na telefonie lista rozmów, ta ramka i pliki są pod przyciskiem ☰:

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

**W czacie** włącz **Serwery MCP** w *Dostęp w tej rozmowie* (przełącznik jest wyszarzony, dopóki
w Ustawieniach nie ma włączonego serwera). Model potrzebuje tagu *narzędzia* (np. qwen3, gemma4). Każde użycie narzędzia widać w odpowiedzi, np. „› użył narzędzia: build_diagram (ArchFlow)”.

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
  aktualizuje się samo. Raz dziennie program sprawdza też w tle Ollamę i LiteLLM: nowa wersja widać
  jako „· dostępna 0.40.22” tutaj, jako bursztynowy pasek z **Aktualizuj** na karcie Ollama / Router
  LiteLLM na Panelu głównym (nowe modele często wymagają nowszej Ollamy), przy wersji każdego hosta
  na ekranie **Hosty Ollama** (także zdalnych — te aktualizujesz na tamtym komputerze), w Dzienniku
  i jako jedno powiadomienie na pulpicie na każdą wersję.
- **Czat** — model do wyszukiwania w dużych plikach, domyślne uprawnienie zapisu w katalogu
  roboczym (patrz [Katalog roboczy](#katalog-roboczy)) i źródło wyszukiwania w internecie (patrz
  [Czat](#czat)):

![Ustawienia czatu](img/pl/ustawienia-czat.png)

- **Serwery MCP** (w karcie Czat) — narzędzia innych programów dla modelu; model używa ich po
  włączeniu przełącznika **Serwery MCP** w czacie (patrz [Serwery MCP](#serwery-mcp)).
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

- **Model pokazuje kod w czacie zamiast go zapisać** — sprawdź, czy w *Dostęp w tej rozmowie*
  włączony jest **Katalog roboczy** (pod nim widać ścieżkę katalogu) i czy model ma tag *narzędzia*.
  Mniejsze modele czasem ignorują polecenie; wtedy wystarczy napisać „zapisz to”.

- **Przełącznik Konsola jest wyszarzony** — najpierw włącz **Katalog roboczy**; polecenia działają
  tylko w nim. Jeśli dalej jest szary, dymek mówi dlaczego: zwykle brakuje `bubblewrap`
  (`sudo apt install bubblewrap`), patrz [Konsola](#konsola).

- **Polecenie zatrzymuje się po 2 minutach** — to limit jednego polecenia. Serwery deweloperskie
  i obserwatory zmian uruchamiaj sam, poza czatem.

Znalazłeś błąd? [Zgłoś go na GitHubie](https://github.com/cyryllo/LamaDeck/issues).
