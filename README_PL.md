# LamaDeck

Panel sterowania lokalnym stosem AI — aplikacja desktopowa (PyQt6) pod KDE. Zaczynała jako
prosty manager usługi [Ollamy](https://ollama.com), a wyrosła w jedno miejsce dla całego
stosu: zarządzanie modelami na wielu hostach naraz, agregator modeli (LiteLLM) wystawiający
jeden endpoint zgodny z API OpenAI dla narzędzi typu Continue/VS Code
i wbudowany czat, który umie szukać w internecie, podawać źródła
i pracować na Twoich plikach — także w przeglądarce, również na telefonie.
Bez terminala, bez Dockera, bez chmury —
wszystko działa lokalnie, w Twoim LAN.

> **Do wersji 0.9 LamaDeck nazywał się „Ollama Manager”.** To niezależny projekt, niezwiązany
> z Ollamą. Aktualizacja ze starej nazwy zachowuje ustawienia i rozmowy — program sam je
> przenosi przy pierwszym uruchomieniu.

> **Status: 1.5 — stabilna.** Używam jej na co dzień na własnym sprzęcie. Nowość w 1.5: **konsola
> dla modelu** — w katalogu roboczym czatu uruchamia polecenia (testy, budowanie, `git status`)
> i poprawia kod na podstawie wyniku, w piaskownicy i dopiero po Twojej zgodzie na każde polecenie.
> Ikony czatu zamieniły się w przełączniki w panelu „Dostęp w tej rozmowie” — patrz [Plan](#plan).
> [Zgłoszenia błędów i uwagi](../../issues) są mile widziane. Strona projektu: https://cyryllo.github.io/LamaDeck/pl/

**Pierwszy raz? [Instrukcja](docs/PRZEWODNIK.md) pokazuje każdy ekran na zrzutach — co robi każda
funkcja i jak ją włączyć** (także na [stronie projektu](https://cyryllo.github.io/LamaDeck/pl/guide/)).

![LamaDeck — panel główny](screenshots/lamadeck-dashboard_pl.png)

## Wymagania

- Python 3 + **PyQt6**, **requests**
- **systemd** + **polkit** (`pkexec`) — standard na KDE/Debian; `install.sh` proponuje instalację
  `pkexec` przez `apt`, jeśli go brakuje (potrzebne do każdej akcji wymagającej uprawnień admina)
- **curl** — używany przez własne przyciski instalacyjne appki (Ollama, oraz uv dla LiteLLM/SearXNG);
  `install.sh` proponuje jego instalację przez `apt`, jeśli go brakuje
- Ollama (jeśli jej nie masz, aplikacja sama ją zainstaluje jednym przyciskiem)
- Opcjonalnie: **uv** (do instalacji LiteLLM i SearXNG — aplikacja doinstaluje je sama w razie potrzeby)
- Opcjonalnie: **bubblewrap** (`bwrap`) dla **Konsoli** w czacie — piaskownica, w której działają
  polecenia modelu; bez niego konsola jest po prostu wyłączona. Debian/Ubuntu: `bubblewrap` (pakiet
  `.deb` dociąga go sam, `install.sh` go zaproponuje, AppImage korzysta z systemowego)
- Opcjonalnie: moduł **QtPdf** do załączników PDF w czacie — jest w PyQt6 z pip; w Debianie to
  `python3-pyqt6.qtpdf` (`install.sh` zaproponuje instalację, pakiet `.deb` dociąga go sam)
- Opcjonalnie: moduł **QtWebEngine** (ok. 100 MB) do widoku "Strona" w podglądzie plików w czacie —
  strony WWW i gry pokazane w programie. pip: `PyQt6-WebEngine`; Debian/Ubuntu:
  `python3-pyqt6.qtwebengine` (`install.sh` go instaluje albo proponuje, `.deb` i AppImage go mają).
  Bez niego "Strona" otwiera plik w przeglądarce

## Instalacja i uruchomienie

**Debian / Ubuntu: z repozytorium APT (zalecane)** — [deb.cyryllo.pl](https://deb.cyryllo.pl),
wspólne dla wszystkich moich programów. Dodajesz je raz, potem LamaDeck aktualizuje się razem
z resztą systemu:

```
curl -fsSLo /tmp/cyryllo-archive-keyring.deb https://deb.cyryllo.pl/cyryllo-archive-keyring.deb
sudo apt install /tmp/cyryllo-archive-keyring.deb
sudo apt update && sudo apt install lamadeck
```

Działają też pliki ze [strony wydań](../../releases) — pobierz `cyryllo-archive-keyring.deb`
i `lamadeck_*_all.deb` i zainstaluj oba
(`sudo apt install ./cyryllo-archive-keyring.deb ./lamadeck_*_all.deb`); pierwszy dodaje
repozytorium, więc aktualizacje przychodzą tą samą drogą.

> **LamaDeck z dawnego repozytorium (cyryllo.github.io/LamaDeck/apt)?** Nic nie musisz robić:
> `sudo apt update && sudo apt upgrade` sam przeniesie Cię na deb.cyryllo.pl (od 1.3.3).
> Użyj `apt upgrade`, nie `apt-get upgrade` — to drugie wstrzymuje LamaDeck.

**Każda dystrybucja: AppImage** — jeden plik ze wszystkim w środku (Fedora, Arch, openSUSE,
Ubuntu…). Pobierz `LamaDeck-<wersja>-x86_64.AppImage` ze [strony wydań](../../releases), potem:

```
chmod +x LamaDeck-*-x86_64.AppImage
./LamaDeck-*-x86_64.AppImage
```

Przy pierwszym uruchomieniu proponuje dodanie do menu aplikacji (jest też przełącznik
w Ustawieniach); wpis w menu i autostart same się poprawiają po przeniesieniu pliku. Wymaga
glibc 2.34 lub nowszej (Ubuntu 22.04, Debian 12, Fedora 35 i nowsze).

**Z kodu źródłowego** — najpierw sklonuj repozytorium i wejdź do jego katalogu — poniższe skrypty
instalacyjne trzeba uruchamiać stamtąd (szukają `lamadeck.py` obok siebie):

```
git clone https://github.com/cyryllo/LamaDeck.git
cd LamaDeck
```

**Jako aplikacja z menu, bez roota (zalecane)** — instaluje zależności przez pip,
kopiuje apkę do `~/.local/share/lamadeck` i dodaje wpis w menu (sekcja
Narzędzia). Wykrywa istniejącą instalację i proponuje aktualizację/reinstalację:

```
./install.sh
```

Odinstalowanie: `./install.sh --uninstall` (komunikaty skryptu są po angielsku).

**Samodzielne zbudowanie pakietów** — `.deb` (zależności z `apt`) albo AppImage:

```
./build-deb.sh && sudo apt install ./lamadeck_*_all.deb
./build-appimage.sh
```

**Ręcznie, do dewelopowania** — bez kopiowania i wpisu w menu:

```
pip install "PyQt6<6.12" "PyQt6-Qt6<6.12" "PyQt6-WebEngine<6.12" "PyQt6-WebEngine-Qt6<6.12" requests
python3 lamadeck.py
```

## Funkcje

Okno ma pasek boczny z siedmioma ekranami, w ciemnym wyglądzie Breeze (czcionki Inter
i JetBrains Mono są dołączone do programu, więc wygląda tak samo na każdym komputerze).

**Panel główny**
- Jeden przełącznik dla wszystkich usług (Ollama, router LiteLLM) oraz „Uruchom
  ponownie” i „Zatrzymaj wszystko”
- Karta każdej usługi ze stanem i własnym przełącznikiem — albo przyciskiem „Zainstaluj”, gdy jej
  brakuje (Ollama oficjalnym skryptem, router przez `uv`, bez Dockera i bez roota)
- Karta Ollamy: które hosty są online, które modele są w pamięci, obciążenie GPU na żywo
- Karta routera: trasy (alias → model @ hosty) w jednym rzucie oka
- Zasoby komputera: wskaźniki CPU, VRAM i RAM, wykresy sieci i procesora

**Hosty Ollama**
- Wszystkie hosty Ollamy (ten komputer i dowolne w LAN, np. BC-250): online/offline, wersja
  Ollamy, czas odpowiedzi, VRAM i RAM zajęte przez modele (dla tego komputera także całkowita
  pamięć) i modele na każdym hoście — na dysku albo w pamięci
- Na komputerach z **APU** RAM obejmuje też część modelu w pamięci systemowej współdzielonej
  z kartą graficzną (GTT) — widać to jako „Ollama X GB + APU Y GB”
- Dodawanie hosta przez sam adres (`http://` i port 11434 program dopisze sam), usuwanie hosta
  z LAN jednym kliknięciem (ten komputer zostaje zawsze); lista jest wspólna dla routera i ekranu
  Modele
- Dla tego komputera: ponowne uruchomienie usługi Ollama i przejście do jej dziennika
- Gdy host nie odpowiada, program podpowiada, co sprawdzić (`OLLAMA_HOST=0.0.0.0`)

**Router LiteLLM**
- Jeden adres zgodny z API OpenAI (`http://localhost:4000/v1`) dla wszystkich programów, łączący
  modele ze wszystkich hostów
- Schemat tras na żywo: programy → LiteLLM → aliasy → hosty
- **Aliasy** — stałe nazwy, np. `czat` albo `kod`, dla modelu na wybranych hostach; programy
  używają aliasu, więc model za nim zmienisz bez przestawiania programów
- Co robić, gdy model jest na kilku hostach: na zmianę, najmniej zajęty albo najszybszy
- Wybór, które modele router udostępnia pod własnymi nazwami (pole wyboru przy modelu i hoście)
- Opcjonalny **klucz API** — domyślnie wyłączony (każdy w Twojej sieci może używać modeli)
- Gotowe ustawienia dla **Continue.dev** (`config.yaml` do skopiowania); każdy inny program
  znający API OpenAI łączy się pod ten sam adres
- Zmiany czekają na „Uruchom ponownie router” — bez niespodziewanego przestoju

**Modele**
- **Jedna wyszukiwarka dla dwóch źródeł** — oficjalna biblioteka Ollamy i Hugging Face (tylko
  GGUF); wyniki rozwijają się pod polem z każdym wariantem i jego **prawdziwym rozmiarem
  pliku** oraz szacunkiem pamięci. Dokładna nazwa (`llama3.2:3b`, `hf.co/...:Q4_K_M`) + Enter =
  pobieranie od razu; wybierasz host docelowy
- Pole **„Tylko modele MoE”** — pokazuje tylko modele typu mixture of experts (i tylko ich warianty
  MoE), które działają dużo szybciej na APU i komputerach bez mocnej karty graficznej. Rozpoznawane
  po opisie, nazwie, tagach Hugging Face i tagach wariantów Ollamy (np. `30b-a3b`)
- Pole **„Modele społeczności”** — pokazuje też modele, które na ollama.com opublikowali inni
  autorzy (`ollama.com/autor/model`, np. `jobautomation/OpenEuroLLM-Polish`); domyślnie wyłączone,
  bo Ollama ich nie sprawdza. Wklejony link do ollama.com otwiera od razu warianty modelu
- Postęp pobierania z rozmiarem i prędkością oraz przycisk „Anuluj” (wznowi się później tam, gdzie
  przerwało); powiadomienie na pulpicie, gdy długie pobieranie (albo instalacja/aktualizacja)
  skończy się w tle
- Kafelki modeli ze **wszystkich hostów** z filtrami (czat, kod, embedding, wizja): rozmiar,
  kwantyzacja, długość kontekstu i na których hostach jest model (zielony = w pamięci)
- „Załaduj” / „Zwolnij” model z pamięci, „Kopiuj na host” (pobiera ten sam model na inny host),
  usuwanie z jednego albo ze wszystkich hostów
- Hugging Face to źródło społecznościowe — program podpowiada znanych autorów kwantyzacji

**Czat**

![Czat ze statystykami szybkości](screenshots/lamadeck-chat_pl.png)

- Wbudowany czat z dowolnym modelem na dowolnym hoście, prosto z Ollamy — działa bez routera
- Odpowiedź pojawia się na bieżąco, z formatowaniem (bloki kodu, listy, tabele) i linkiem
  ikoną **kopiowania** nad każdym blokiem kodu; można ją przerwać
- Małe ikony w nagłówkach wiadomości: **kopiuj** odpowiedź, **wygeneruj ponownie** ostatnią
  odpowiedź (modelem wybranym w tej chwili — wygodne do porównywania modeli) i **popraw**
  ostatnie pytanie
- Gdy model wczytuje się do pamięci (pierwsze pytanie potrafi chwilę potrwać), dymek odpowiedzi
  mówi o tym i odlicza sekundy
- **Statystyki szybkości** każdej odpowiedzi, mierzone przez samą Ollamę: generowanie
  i przetwarzanie pytania w tokenach/s, liczba tokenów, czas wczytania modelu, czas całkowity —
  przydatne do porównywania modeli i ustawień Ollamy
- **Zajętość kontekstu**: ile okna kontekstu modelu zajmuje rozmowa (np. „4 051 / 65 536
  tokenów”), z ostrzeżeniem od 80% — zanim model po cichu zacznie zapominać jej początek
- **Myślenie modelu wł./wył.** dla modeli, które rozważają odpowiedź (qwen3, gemma4…): bez
  myślenia proste pytanie trwa ułamek sekundy zamiast kilkunastu; z myśleniem rozumowanie można
  pokazać w rozmowie
- **Załączniki: zdjęcia, dokumenty i pliki tekstowe** — przycisk 📎, przeciągnięcie pliku albo
  wklejenie zrzutu ekranu (Ctrl+V). Zdjęcia trafiają do modeli, które widzą obrazy (vision),
  pliki tekstowe (kod, .txt, .md, .csv…) są dołączane do wiadomości
- **Dokumenty**: PDF, Word (.docx), Excel (.xlsx), PowerPoint (.pptx), LibreOffice (.odt, .ods,
  .odp) i EPUB — tekst jest z nich wyciągany samym Pythonem i Qt (tabele i arkusze jako wiersze
  `a; b; c`, slajdy i strony PDF z numerami). Zeskanowane PDF-y bez warstwy tekstu i stare
  pliki `.doc`/`.xls`/`.ppt` nie są obsługiwane (czat podpowie, co zrobić)
- **Duże pliki tekstowe (100 KB – 20 MB) są przeszukiwane, a nie wklejane** — plik jest cięty
  na fragmenty i indeksowany modelem embeddingów w Ollamie (np. `nomic-embed-text`); do każdego
  pytania trafiają najlepiej pasujące fragmenty, a pod odpowiedzią widać, z których linii. Nic
  poza Ollamą nie jest potrzebne, nic nie jest zapisywane na dysku. Model embeddingów wybierasz
  w Ustawieniach (karta „Czat”); gdy żadnego nie ma, przycisk pobiera zalecany, wielojęzyczny
  `nomic-embed-text-v2-moe`
- **Dostęp w tej rozmowie**: przełączniki w lewej kolumnie — **Internet**, **Katalog roboczy**,
  **Konsola**, **Serwery MCP** — decydują, co model może poza samą rozmową. Zapisują się z rozmową;
  nowa rozmowa zaczyna ze wszystkim wyłączonym. **Nowy projekt...** od razu zakłada
  nazwaną rozmowę z katalogiem i dostępem; projekty mają na liście rozmów ikonę folderu
- **Pamięć projektu** (1.5): krótki `AGENTS.md` w katalogu roboczym — ustalenia, struktura, do zrobienia,
  historia. LamaDeck daje go modelowi przy każdej odpowiedzi, więc nowa rozmowa zaczyna tam, gdzie
  skończyła poprzednia; model sam go uzupełnia, a **Podsumuj** pisze nową wersję z rozmowy do
  zatwierdzenia
- **Wyszukiwanie w internecie ze źródłami**: włączasz je przełącznikiem **Internet** (gdy
  w Ustawieniach wybrano źródło wyników) — a model szuka **tylko wtedy, gdy pytanie tego wymaga**:
  model z tagiem *narzędzia* decyduje sam (narzędzie `web_search`), inne najpierw mówią, czy trzeba
  szukać. Wtedy pisze 1–3 zapytania, program
  wyszukuje, czyta do 5 stron, wybiera fragmenty pasujące do pytania (modelem embeddingów),
  a odpowiedź podaje je jako [1], [2]… z klikalnymi źródłami pod spodem. Działa z każdym modelem,
  bez wywoływania narzędzi. Wyniki z **SearXNG** — instalowanego jednym kliknięciem na tym
  komputerze, bez konta — z własnego serwera SearXNG albo z wyszukiwarki Ollamy (darmowe konto na
  ollama.com). Domyślnie wyłączone: zapytania wychodzą do internetu tylko, gdy je włączysz
- **Katalog roboczy**: model przegląda, czyta i przeszukuje pliki wybranego katalogu oraz je
  zmienia — każdy zapis pokazuje podgląd zmian i wymaga Twojej zgody (raz, na sesję albo zawsze dla
  tego katalogu). Model nie wyjdzie poza katalog i nie usuwa plików. Potrzebny model z tagiem
  *narzędzia* (qwen3, gemma4…). Karta **Pliki** obok rozmowy pokazuje katalog jako drzewo (pliki
  zapisane przez model w tej rozmowie mają kropkę); klik otwiera **podgląd** obok rozmowy — kod
  z numerami linii, zmiany, samą stronę, zdjęcie albo sformatowany plik Markdown (z klikalnymi
  polami wyboru) — który odświeża się sam. Widok kodu to też edytor:
  popraw coś sam i **Zapisz** (Ctrl+S)
- **Konsola** (1.5): w katalogu roboczym model uruchamia polecenia — testy, budowanie,
  `git status`, skrypt — i poprawia kod na podstawie wyniku. **Każde polecenie wymaga Twojej zgody**
  (chyba że jest na Twojej liście poleceń bez pytania — niżej; ostrzeżenie, gdy katalog nie jest
  w gicie).
  Polecenia działają w **piaskownicy bubblewrap**: zapisać można tylko w katalogu roboczym, reszta
  katalogu domowego (klucze SSH, hasła, inne projekty) i sesja pulpitu są poza zasięgiem, sieć tylko
  z przełącznikiem Internet, limit 2 minuty, **Zatrzymaj** je przerywa. Każde polecenie widać jako
  krok w odpowiedzi z linkiem **pokaż wynik** — blokiem kodu rozwijanym wprost w rozmowie. Polecenia tylko do czytania (`ls`, `git status`,
  `git diff`…) idą bez pytania, a w *Ustawieniach → Czat → Konsola* trzymasz własne listy poleceń bez
  pytania i zawsze zablokowanych — okienko zgody je uzupełnia (**Zawsze pozwalaj** / **Blokuj**)
- **Linki w pytaniu**: wklejasz link, a program sam pobiera stronę — wprost z Twojego komputera,
  bez konta — i dołącza jej tekst do pytania (link do PDF też działa; długie strony idą przez
  wyszukiwanie fragmentów). Strony, które wczytują się dopiero w JavaScripcie, program zgłasza
- **Rozmowy zapisują się automatycznie** po każdej odpowiedzi, każda jako plik JSON
  w `~/.local/share/LamaDeck/czaty/` — tylko na Twoim komputerze, bez wpływu aktualizacji
  i dezinstalacji. Lista w pasku bocznym, pod *Czat*, pozwala je otwierać, przeszukiwać (tytuły i treść), nazywać
  po swojemu, eksportować do Markdown (`.md`) i usuwać;
  zdjęcia też się zapisują, a duże pliki trzeba dołączyć ponownie, żeby dalej w nich szukać
- Otwiera się też wprost z okienka zasobnika („Otwórz czat”)

![Katalog roboczy: model dodaje przycisk do index.html](screenshots/lamadeck-folder_pl.png)

**Czat w przeglądarce** (1.2)
- Ten sam czat w przeglądarce — te same modele i te same zapisane rozmowy — pod adresem
  `http://localhost:11500`; zaczynasz przy komputerze, kończysz na telefonie. Odpowiedź pisana na
  bieżąco, wyszukiwanie w internecie, linki, załączniki (spinacz, przeciągnięcie, wklejony zrzut),
  katalog roboczy i konsola z okienkami zgody (przełączniki „Dostęp w tej rozmowie” są w panelu
  bocznym — na telefonie w menu), zapisane pliki i podgląd pliku
- *Ustawienia → Czat w przeglądarce*: włączenie, port, dostęp z sieci domowej, adres i **kod QR**
  dla telefonu. **Otwórz w przeglądarce** na ekranie Czat otwiera bieżącą rozmowę
- Domyślnie wyłączony i tylko na tym komputerze; sieć domowa wymaga hasła (zapisany tylko jego
  skrót, limit prób logowania). W przeglądarce działają tylko katalogi robocze wybrane w programie;
  strona z katalogu działa w piaskownicy. Gdy w jednym miejscu pisze się odpowiedź, drugie tylko
  czyta tę rozmowę — nic się nie nadpisuje
- Bez nowych zależności: mały serwer WWW w programie i zwykła strona HTML/JS; Markdown przez
  dołączony [marked](https://github.com/markedjs/marked), kod QR przez dołączony
  [qrcodegen](https://www.nayuki.io/page/qr-code-generator-library) (oba MIT)

![Czat w przeglądarce](screenshots/lamadeck-web_pl.png)

**Serwery MCP** (1.3)
- Czat może korzystać z narzędzi innych programów przez MCP (Model Context Protocol) — np.
  [ArchFlow](https://github.com/cyryllo/ArchFlow) rysuje diagramy: *„Narysuj w ArchFlow mój homelab”*
- *Ustawienia → Czat → Serwery MCP*: **Dodaj ArchFlow** (gotowy wpis) albo **Dodaj serwer** dla
  dowolnego innego — pod adresem `http://` albo `https://` (z tokenem) albo jako polecenie
  uruchamiane na tym komputerze (np. `npx -y …`); **Sprawdź połączenie** pokazuje liczbę narzędzi
- HTTPS: certyfikaty zaufane w systemie działają od razu (także w AppImage); dla serwera z własnym
  certyfikatem wskaż jego plik w polu **Certyfikat (CA)**
- Przełącznik **Serwery MCP** w czacie włącza narzędzia; każde użycie widać w odpowiedzi. Pyta przed
  narzędziami, które usuwają (albo przed każdym, które coś zmienia — do wyboru); narzędzia tylko do
  odczytu nigdy nie pytają. Działa w oknie i w czacie w przeglądarce
- Bez nowych zależności: klient MCP używa `requests` i biblioteki standardowej

**Dziennik**
- Komunikaty Ollamy, LiteLLM, SearXNG i samego programu w jednym miejscu, z filtrem usług
- Błędy z **prostym wyjaśnieniem**, co znaczą, i — gdy to ma sens — linkiem „Pokaż host”
- Zapis do pliku, czyszczenie widoku, automatyczne przewijanie
- Dziennik usługi Ollama wymaga uprawnień: wczytasz go raz (hasło) albo zezwolisz na stałe

**Zasobnik systemowy** (opcjonalny, domyślnie wyłączony — włączasz w Ustawieniach)

<img src="screenshots/lamadeck-tray_pl.png" alt="Okienko zasobnika" width="300">

- Ikona przy zegarze z małym panelem: zainstalowane usługi z przełącznikami, CPU / VRAM / RAM,
  modele w pamięci i przyciski otwierające wbudowany czat albo panel zarządzania
- Zamknięcie okna chowa je do zasobnika; program kończysz z menu ikony
- Opcjonalnie start programu po zalogowaniu, od razu schowanego w zasobniku
- Działa tylko jedna kopia programu — ponowne uruchomienie po prostu pokazuje okno
- Po aktualizacji po prostu uruchom go ponownie — nowa wersja zastępuje działającą starą (od 1.3.1)

**Ustawienia**
- Język interfejsu — polski, angielski, niemiecki, hiszpański, francuski, portugalski, włoski;
  zmiana od razu, zapamiętana między uruchomieniami
- Autostart usług w jednym miejscu: Ollama razem z systemem, router po zalogowaniu
- Wersje i sprawdzanie aktualizacji Ollamy, LiteLLM i SearXNG — na żądanie, a dla Ollamy i LiteLLM
  także raz dziennie w tle (pasek **Aktualizuj** na karcie Panelu głównego, także dla wersji zdalnych
  hostów: nowe modele często wymagają nowszej Ollamy)
- **Open WebUI ze starszej wersji** (do 1.3 program go instalował): przycisk „Odinstaluj...” —
  najpierw proponuje kopię zapasową danych (konta, rozmowy, pliki) w pliku ZIP, potem zatrzymuje
  go i usuwa usługę oraz sam program. Nic nie znika bez pytania
- Czat: model embeddingów do wyszukiwania w dużych plikach (albo pobranie zalecanego jednym
  przyciskiem) i źródło **wyszukiwania w internecie**: wyłączone, SearXNG na tym komputerze
  (instalacja, start, stop, autostart, aktualizacja, usuwanie — dla użytkownika, bez roota),
  SearXNG pod innym adresem albo wyszukiwarka Ollamy z kluczem API; „Sprawdź wyszukiwanie” wysyła
  jedno próbne zapytanie
- Usługi, których nie ma na komputerze, są tu ukryte — tak samo w pasku bocznym i w zasobniku
- Zmienne środowiskowe Ollamy, każda z krótkim opisem: `OLLAMA_KEEP_ALIVE`,
  `OLLAMA_CONTEXT_LENGTH` (domyślne 4096 to za mało do pracy agentowej), `OLLAMA_MAX_LOADED_MODELS`,
  `OLLAMA_NUM_PARALLEL`, `OLLAMA_FLASH_ATTENTION`, `OLLAMA_KV_CACHE_TYPE`, `OLLAMA_VULKAN`,
  `OLLAMA_IGPU_ENABLE`, `OLLAMA_HOST`, `IPAddressAllow` (ograniczenie dostępu z LAN),
  `GGML_VK_VISIBLE_DEVICES`, `OLLAMA_GPU_OVERHEAD` i dowolne własne zmienne — jedno „Zapisz”
  stosuje wszystko jednym restartem usługi

## Plan

**Zrobione:**

- [x] Zarządzanie modelami na wielu hostach, router LiteLLM,
  dziennik z prostymi wyjaśnieniami, okienko w zasobniku, siedem języków
- [x] Wbudowany czat: załączniki i dokumenty, duże pliki przeszukiwane fragmentami, linki
  w pytaniu, zapisywane rozmowy, zajętość kontekstu, myślenie wł./wył., ponowne generowanie
  i poprawianie, kopiowanie i eksport do Markdown
- [x] **1.0** — wyszukiwanie w internecie w czacie ze źródłami (SearXNG albo wyszukiwarka Ollamy);
  własne repozytorium APT, `.deb`, AppImage
- [x] **1.1** — katalog roboczy w czacie: model pracuje na Twoich plikach, każda zmiana za zgodą
- [x] **1.1.x** — domyślne uprawnienia zapisu dla projektów, zapisane pliki pod odpowiedzią, podgląd
  pliku w programie, który sam się odświeża (także strony i gry)
- [x] **1.2** — czat w przeglądarce z tymi samymi funkcjami i rozmowami co w oknie: odpowiedź na
  bieżąco, wyszukiwanie w internecie, załączniki, katalog roboczy i podgląd plików. Domyślnie tylko
  ten komputer; sieć domowa z hasłem i kodem QR

- [x] **1.3** — serwery MCP w czacie (HTTP i polecenie), na start ArchFlow: lokalny model rysuje
  diagramy; 1.3.1: MCP przez HTTPS (także z własnym certyfikatem), nowa wersja po aktualizacji
  zastępuje działającą starą; 1.3.2: czytelne linki i strzałki LaTeX w odpowiedziach, pole pytania
  na telefonie; 1.3.3: repozytorium APT przenosi się na deb.cyryllo.pl (istniejące instalacje
  przenoszą się same); 1.3.4: „Zatrzymaj” nie zamraża okna, „Przerwij i wyślij” — dopisek w trakcie
  odpowiedzi
- [x] **1.4** — Open WebUI usunięty: zastępuje go wbudowany czat; kto go ma, dostaje przycisk
  „Odinstaluj” z kopią zapasową
- [x] **1.5** — konsola dla modelu: polecenia w katalogu roboczym, w piaskownicy, każde za zgodą;
  panel „Dostęp w tej rozmowie” zamiast ikon; „Nowy projekt...”

**Dalej:** dopracowanie po codziennym używaniu. Pomysły i życzenia mile widziane
w [zgłoszeniach](../../issues).

## Uwagi

- Sterowanie usługą Ollama zawsze dotyczy lokalnej maszyny — nawet jeśli w oknie
  wybrany jest zdalny serwer (np. BC-250), start/stop/autostart działają lokalnie.

## Wsparcie projektu

Ten program jest darmowy i otwarty, i taki zostanie. Jeśli Ci się przydaje, możesz postawić mi kawę. Wpłaty pomagają opłacić serwery i domeny oraz kupić sprzęt do testów.

[![Postaw mi kawę](https://img.shields.io/badge/Postaw_mi_kaw%C4%99-buycoffee.to-F2A33A?style=for-the-badge)](https://buycoffee.to/cyryllo)

Link: https://buycoffee.to/cyryllo
