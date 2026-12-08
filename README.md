# LamaDeck

A control panel for your local AI stack — a desktop app (PyQt6) for KDE. It started as a
simple [Ollama](https://ollama.com) service manager and grew into one place for the whole
stack: multi-host model management, a model aggregator (LiteLLM) that exposes one
OpenAI-compatible endpoint for tools like Continue/VS Code, and
a built-in chat that can search the web, cite its sources and work with your files — also in your
web browser, on your phone too. No terminal, no Docker, no cloud —
everything runs on your LAN.

> **LamaDeck was called "Ollama Manager" until version 0.9.** It's an independent project, not
> affiliated with Ollama. Updating from the old name keeps your settings and conversations —
> the app moves them on its first start.

*(Polska wersja tego pliku: [README_PL.md](README_PL.md))*

**New here? The [user guide](docs/GUIDE.md) shows every screen with screenshots — what each feature
does and how to turn it on** (also on the [project page](https://cyryllo.github.io/LamaDeck/guide/)).

> **Status: 1.5 — stable.** Daily driver on my own setup. New in 1.5: a **console for the model** —
> in the chat's working folder it runs commands (tests, builds, `git status`) and fixes its code
> from the output, in a sandbox and only after you approve each command. The chat's icons became
> switches in an "Access in this conversation" panel — see the [Roadmap](#roadmap).
> [Bug reports and feedback](../../issues) are welcome. Project page: https://cyryllo.github.io/LamaDeck/

![LamaDeck — Dashboard](screenshots/lamadeck-dashboard.png)

## Requirements

- Python 3 + **PyQt6**, **requests**
- **systemd** + **polkit** (`pkexec`) — standard on KDE/Debian; `install.sh` offers to install
  `pkexec` via `apt` if it's missing (needed for every action requiring admin rights)
- **curl** — used by the app's own install buttons (Ollama, and uv for LiteLLM/SearXNG);
  `install.sh` offers to install it via `apt` if it's missing
- Ollama (if you don't have it, the app installs it with one click)
- Optional: **uv** (for installing LiteLLM and SearXNG — the app installs it itself if needed)
- Optional: **bubblewrap** (`bwrap`) for the chat's **Console** — the sandbox the model's commands
  run in; without it the console is simply off. Debian/Ubuntu: `bubblewrap` (the `.deb` pulls it in,
  `install.sh` offers it, the AppImage uses the system's one)
- Optional: the **QtPdf** module for PDF attachments in the chat — included in the pip PyQt6;
  on Debian it's `python3-pyqt6.qtpdf` (`install.sh` offers it, the `.deb` pulls it in)
- Optional: the **QtWebEngine** module (about 100 MB) for the "Page" view of the file preview in
  the chat — web pages and games shown inside the app. pip: `PyQt6-WebEngine`; Debian/Ubuntu:
  `python3-pyqt6.qtwebengine` (`install.sh` installs or offers it, the `.deb` and the AppImage
  include it). Without it, "Page" opens the file in your web browser

## Installation and running

**Debian / Ubuntu: from the APT repository (recommended)** — [deb.cyryllo.pl](https://deb.cyryllo.pl),
shared by all my programs. Add it once, then LamaDeck updates together with the rest of the system:

```
curl -fsSLo /tmp/cyryllo-archive-keyring.deb https://deb.cyryllo.pl/cyryllo-archive-keyring.deb
sudo apt install /tmp/cyryllo-archive-keyring.deb
sudo apt update && sudo apt install lamadeck
```

The files from the [releases page](../../releases) work too — download
`cyryllo-archive-keyring.deb` and `lamadeck_*_all.deb` and install both
(`sudo apt install ./cyryllo-archive-keyring.deb ./lamadeck_*_all.deb`); the first one adds the
repository, so updates arrive the same way.

> **Installed LamaDeck from the old repository (cyryllo.github.io/LamaDeck/apt)?** Nothing to do:
> `sudo apt update && sudo apt upgrade` moves you to deb.cyryllo.pl by itself (from 1.3.3).
> Use `apt upgrade`, not `apt-get upgrade` — the latter holds LamaDeck back.

**Any distribution: AppImage** — one file with everything inside (Fedora, Arch, openSUSE,
Ubuntu…). Download `LamaDeck-<version>-x86_64.AppImage` from the [releases page](../../releases),
then:

```
chmod +x LamaDeck-*-x86_64.AppImage
./LamaDeck-*-x86_64.AppImage
```

On the first start it offers to add itself to the applications menu (also a switch in
Settings); the menu entry and autostart follow the file if you move it. Needs glibc 2.34 or
newer (Ubuntu 22.04, Debian 12, Fedora 35 and later).

**From the source code** — clone the repository and enter its directory — the install scripts below
expect to be run from there (they look for `lamadeck.py` next to themselves):

```
git clone https://github.com/cyryllo/LamaDeck.git
cd LamaDeck
```

**As a menu app, no root (recommended)** — installs dependencies via pip, copies the app to
`~/.local/share/lamadeck` and adds a menu entry (Utilities section). Detects an existing
install and offers to update/reinstall accordingly:

```
./install.sh
```

Uninstall with `./install.sh --uninstall`.

**Build the packages yourself** — `.deb` (dependencies come from `apt`) or the AppImage:

```
./build-deb.sh && sudo apt install ./lamadeck_*_all.deb
./build-appimage.sh
```

**Manually, for development** — no copying, no menu entry:

```
pip install "PyQt6<6.12" "PyQt6-Qt6<6.12" "PyQt6-WebEngine<6.12" "PyQt6-WebEngine-Qt6<6.12" requests
python3 lamadeck.py
```

## Features

The window has a sidebar with seven screens, in a dark Breeze look (Inter + JetBrains Mono
fonts are bundled, so it looks the same everywhere).

**Dashboard**
- One switch for all services (Ollama, LiteLLM router) plus "Restart" and "Stop all"
- A card per service with its status and its own on/off switch — or an "Install" button if it's
  missing (Ollama via its official script, the router via `uv`, no Docker, no admin rights)
- Ollama card: which hosts are online, which models are loaded in memory, live GPU load
- Router card: the routes (alias → model @ hosts) at a glance
- Computer resources: CPU, VRAM and RAM gauges, network and CPU charts

**Ollama hosts**
- All Ollama hosts (this computer and any on the LAN, e.g. BC-250): online/offline, Ollama
  version, response time, VRAM and RAM used by models (with the totals for this computer) and the
  models on each host — on disk or loaded into memory
- On computers with an **APU**, the RAM figure includes the part of a model kept in system memory
  shared with the GPU (GTT) — shown as "Ollama X GB + APU Y GB"
- Add a host by just typing its address (`http://` and port 11434 are added for you), remove a
  LAN host with one click (this computer always stays); the list is shared by the router and the
  Models screen
- For this computer: restart the Ollama service and jump to its log
- A host that doesn't respond gets a hint on what to check (`OLLAMA_HOST=0.0.0.0`)

**LiteLLM router**
- One OpenAI-compatible address (`http://localhost:4000/v1`) for all programs, combining the
  models of every host
- A live route diagram: programs → LiteLLM → aliases → hosts
- **Aliases** — fixed names such as `chat` or `code` for a model on chosen hosts; programs use the
  alias, so you can swap the model behind it without touching them
- What to do when a model is on several hosts: take turns, least busy, or fastest
- Choose which models the router offers under their own names (checkbox per model and host)
- Optional **API key** — off by default (anyone on your network can use the models)
- Ready-made settings for **Continue.dev** (a `config.yaml` to copy); any other program that
  speaks the OpenAI API connects to the same address
- Changes wait for "Restart the router" — no surprise downtime

**Models**
- **One search for two sources** — the official Ollama library and Hugging Face (GGUF only);
  results unfold under the field with every variant and its **real file size**, plus a memory
  estimate. Type an exact name (`llama3.2:3b`, `hf.co/...:Q4_K_M`) and press Enter to download
  right away; pick the target host
- **"Only MoE models"** checkbox — shows only mixture-of-experts models (and only their MoE
  variants), which run much faster on APUs and computers without a strong graphics card.
  Detected by description, name, Hugging Face tags and Ollama variant tags (e.g. `30b-a3b`)
- **"Community models"** checkbox — also shows models other authors published on ollama.com
  (`ollama.com/author/model`, e.g. `jobautomation/OpenEuroLLM-Polish`); off by default, because
  Ollama doesn't review them. Pasting an ollama.com link opens the model's variants directly
- Download progress with size and speed, and a "Cancel" button (resumes later where it stopped);
  a desktop notification when a long download (or an install/update) finishes in the background
- Tiles for the models on **all hosts**, filterable by kind (chat, code, embedding, vision): size,
  quantization, context length and on which hosts the model is (green = loaded in memory)
- "Load" / "Unload" a model to/from memory, "Copy to host" (downloads the same model on another
  host), delete from one or all hosts
- Hugging Face is a community source — the app suggests well-known quantization authors

**Chat**

![Chat with speed statistics](screenshots/lamadeck-chat.png)

- A built-in chat with any model on any host, straight from Ollama — works without the router
- Answers stream in as they're written, with formatting (code blocks, lists, tables) and a
  **copy** icon above every code block; stop at any time
- Small icons in the message headers: **copy** an answer, **regenerate** the last answer (with
  the model selected right now — handy for comparing models) and **edit** the last question
- While a model is being loaded into memory (the first question can take a while), the answer
  bubble says so and counts the seconds
- **Speed stats** for every answer, measured by Ollama itself: generation and prompt processing in
  tokens/s, token counts, model loading time, total time — handy for comparing models and
  Ollama settings
- **Context usage**: how much of the model's context window the conversation takes (e.g.
  "4,051 / 65,536 tokens"), with a warning from 80% — before the model silently starts
  forgetting the beginning
- **Thinking on/off** for models that reason before answering (qwen3, gemma4…): off, a simple
  question takes a fraction of a second instead of several seconds; on, the reasoning can be
  shown in the conversation
- **Attach pictures, documents and text files**: 📎 button, drag & drop or paste a screenshot
  (Ctrl+V). Pictures go to models that can see them (vision); text files (code, .txt, .md,
  .csv…) are added to the message
- **Documents**: PDF, Word (.docx), Excel (.xlsx), PowerPoint (.pptx), LibreOffice (.odt, .ods,
  .odp) and EPUB — their text is extracted with nothing beyond Python and Qt (tables and sheets
  as `a; b; c` rows, slides and PDF pages numbered). Scanned PDFs without a text layer and old
  `.doc`/`.xls`/`.ppt` files are not supported (the chat says what to do)
- **Large text files (100 KB – 20 MB) are searched, not pasted**: the file is split into excerpts
  and indexed with an embedding model in Ollama (e.g. `nomic-embed-text`); each question gets the
  best-matching excerpts, and the answer shows which lines they came from. Nothing beyond Ollama
  is needed, and nothing is stored on disk. The embedding model is chosen in Settings ("Chat"
  card); without one, a button there downloads the recommended multilingual
  `nomic-embed-text-v2-moe`
- **Access in this conversation**: switches in the left column — **Internet**, **Working folder**,
  **Console**, **MCP servers** — decide what the model may do besides talking. They're saved with
  the conversation; a new conversation starts with everything off. **New project...** starts a
  named conversation with a folder and access set up at once; projects are marked with a folder
  icon in the conversation list
- **Project memory** (1.5): a short `AGENTS.md` in the working folder — decisions, structure, to-do,
  history. LamaDeck gives it to the model with every answer, so a new conversation picks up where the
  last one ended; the model keeps it up to date, and **Summarize** writes a new version from the
  conversation for you to approve
- **Web search with sources**: the **Internet** switch turns it on (once a results source is chosen
  in Settings) — and the model searches **only when the question needs it**: a model tagged *tools*
  decides itself (a `web_search` tool), others first say whether a search is needed. Then it writes
  1–3 search queries, the app searches,
  reads up to 5 pages, picks the passages that match the question (with the embedding model) and
  the answer cites them as [1], [2]… with clickable sources below. Works with any model, no tool
  calling needed. Results come from **SearXNG** — installed with one click on this computer, no
  account — or your own SearXNG server, or Ollama's web search (free ollama.com account). Off by
  default: queries go to the internet only when you switch it on
- **Working folder**: the model browses, reads and searches the files of a folder you choose and
  changes them — every write shows a preview of the change and needs your approval (once, for the
  session, or always for that folder). The model can't leave the folder or delete files. Needs a
  model tagged *tools* (qwen3, gemma4…). The **Files** card next to the conversation shows the
  folder as a tree (files the model saved in this conversation have a dot); the files it saved are
  also listed under the answer. Click one to open a **preview** next to the conversation — the code
  with line numbers, the changes, the page itself (a web page or a game, as in a browser), a
  picture or a formatted Markdown file (with clickable checkboxes) — that
  refreshes by itself whenever the model saves the file again. The code view is also an editor:
  fix something yourself and **Save** (Ctrl+S)
- **Console** (1.5): in the working folder the model runs commands — the tests, a build,
  `git status`, a script — and fixes its code from the output. **Every command needs your approval**
  (unless it's on your list of commands allowed without asking — see below; a warning when the folder
  isn't in git). Commands run
  in a **bubblewrap sandbox**: only the working folder is writable, the rest of your home folder
  (SSH keys, passwords, other projects) and the desktop session are out of reach, network only with
  the Internet switch, 2-minute limit, **Stop** kills it. Each command shows as a step in the answer
  with **show output** — a code block that unfolds right in the conversation. Read-only commands (`ls`, `git status`, `git diff`…) run without asking, and
  in *Settings → Chat → Console* you keep your own lists of commands allowed without asking and
  always blocked — the approval window adds to them (**Always allow** / **Block**)
- **Links in a question**: paste a link and the app downloads the page itself — straight from
  your computer, no account — and adds its text to the question (a PDF link works too; long
  pages go through excerpt search). Pages that only load with JavaScript are reported as such
- **Conversations are saved automatically** after every answer, one JSON file each in
  `~/.local/share/LamaDeck/czaty/` — only on your computer, untouched by updates and
  uninstalling. The list in the sidebar, under *Chat*, opens, searches (titles and content),
  renames, exports to Markdown (`.md`) and deletes them;
  pictures are saved too, large files have to be attached again to keep searching them
- Also opens straight from the tray panel ("Open chat")

![Working folder: the model adds a button to index.html](screenshots/lamadeck-folder.png)

**Chat in the browser** (1.2)
- The same chat in your web browser — the same models and the same saved conversations — at
  `http://localhost:11500`; start at the computer, carry on from your phone. Answers as they're
  written, web search, links, attachments (paperclip, drag and drop, pasted screenshots), the
  working folder and console with the approval windows (the "Access in this conversation" switches
  are in the side panel — on a phone in the menu), saved files and the file preview
- *Settings → Chat in the browser*: on/off, port, access from the home network, the address and a
  **QR code** for your phone. **Open in the browser** on the Chat screen opens the current
  conversation
- Off by default and only on this computer; the home network needs a password (stored as a hash,
  limited sign-in attempts). In the browser you can only use working folders chosen in the app; a
  page from the folder runs in a sandbox. While an answer is being written in one place, the
  other only reads that conversation — nothing gets overwritten
- No new dependencies: a small web server inside the app, a plain HTML/JS page; Markdown via the
  bundled [marked](https://github.com/markedjs/marked), the QR code via the bundled
  [qrcodegen](https://www.nayuki.io/page/qr-code-generator-library) (both MIT)

![Chat in the browser](screenshots/lamadeck-web.png)

**MCP servers** (1.3)
- The chat can use tools of other programs through MCP (Model Context Protocol) — e.g.
  [ArchFlow](https://github.com/cyryllo/ArchFlow) draws diagrams: *"Draw my homelab in ArchFlow"*
- *Settings → Chat → MCP servers*: **Add ArchFlow** (ready-made entry) or **Add server** for any
  other one — at an `http://` or `https://` address (with a token) or as a command run on this
  computer (e.g. `npx -y …`); **Test connection** shows the number of tools
- HTTPS: certificates trusted by your system work right away (also in the AppImage); for a server
  with its own certificate choose its file in the **Certificate (CA)** field
- The **MCP servers** switch in the chat turns the tools on; every tool use shows in the answer. Asks before
  tools that delete (or before every tool that changes something — your choice); read-only tools
  never ask. Works in the window and in the chat in the browser
- No new dependencies: the MCP client uses `requests` and the standard library

**Log**
- Messages from Ollama, LiteLLM, SearXNG and the app itself in one place, filterable per service
- Errors come with a **plain explanation** of what they mean and, where it applies, a "Show host"
  link
- Save to a file, clear the view, auto-scroll
- The Ollama service log needs permission: load it once (password) or allow it permanently

**System tray** (optional, off by default — turn it on in Settings)

<img src="screenshots/lamadeck-tray.png" alt="Tray panel" width="300">

- A tray icon with a small panel: the installed services with on/off switches, CPU / VRAM / RAM,
  models in memory, and buttons to open the built-in chat or the control panel
- Closing the window hides it in the tray; quit from the icon's menu
- Optionally start the program after login, already hidden in the tray
- Only one copy runs at a time — starting it again just brings the window back
- After an update just start it again — the new version replaces the running old one (from 1.3.1)

**Settings**
- Interface language — Polish, English, German, Spanish, French, Portuguese, Italian; switches
  instantly, remembered between runs
- Autostart of the services in one place: Ollama with the system, the router after login
- Versions and update checks for Ollama, LiteLLM and SearXNG — on demand, and once a day in the
  background for Ollama and LiteLLM (an **Update** bar on the Dashboard card, also for remote hosts'
  versions: new models often need a newer Ollama)
- **Open WebUI from an older version** (1.3 and earlier installed it): an "Uninstall..." button —
  offers a ZIP backup of its data (accounts, chats, files) first, then stops it and removes its
  service and the program. Nothing is deleted without asking
- Chat: the embedding model used to search large files (or a one-click download of the
  recommended one) and the **web search** source: off, SearXNG on this computer (install, start,
  stop, autostart, update, remove — for the user, no root), SearXNG at another address, or
  Ollama's web search with an API key; "Test search" runs one query
- Services that aren't installed are hidden here, in the sidebar and in the tray panel
- Ollama environment variables, each with a short description: `OLLAMA_KEEP_ALIVE`,
  `OLLAMA_CONTEXT_LENGTH` (default 4096 is too small for agentic work), `OLLAMA_MAX_LOADED_MODELS`,
  `OLLAMA_NUM_PARALLEL`, `OLLAMA_FLASH_ATTENTION`, `OLLAMA_KV_CACHE_TYPE`, `OLLAMA_VULKAN`,
  `OLLAMA_IGPU_ENABLE`, `OLLAMA_HOST`, `IPAddressAllow` (limit LAN access),
  `GGML_VK_VISIBLE_DEVICES`, `OLLAMA_GPU_OVERHEAD`, plus free-form extra variables — one "Save"
  applies everything with a single service restart

## Roadmap

**Done:**

- [x] Multi-host model management, LiteLLM router, log with plain
  explanations, tray panel, seven languages
- [x] Built-in chat: attachments and documents, large files searched by excerpts, links in a
  question, saved conversations, context usage, thinking on/off, regenerate and edit, copy and
  Markdown export
- [x] **1.0** — web search in the chat with sources (SearXNG or Ollama's web search); own APT
  repository, `.deb`, AppImage
- [x] **1.1** — working folder in the chat: the model works with your files, every change approved
- [x] **1.1.x** — default write permission per project, saved files under the answer, a file preview
  in the app that refreshes by itself (web pages and games too)
- [x] **1.2** — the chat in your web browser with the same features and conversations as in the
  window: answers as they're written, web search, attachments, working folder and file preview.
  Only this computer by default; the home network with a password and a QR code

- [x] **1.3** — MCP servers in the chat (HTTP and command), starting with ArchFlow: a local model
  draws diagrams; 1.3.1: MCP over HTTPS (own certificates too), the new version replaces the
  running old one after an update; 1.3.2: readable links and LaTeX arrows in answers, the question
  box on a phone; 1.3.3: the APT repository moves to deb.cyryllo.pl (existing installs move by
  themselves); 1.3.4: Stop doesn't freeze the window, "Stop and send" adds instructions mid-answer
- [x] **1.4** — Open WebUI removed: the built-in chat replaces it; existing installs get an
  "Uninstall" button with a backup first
- [x] **1.5** — console for the model: commands in the working folder, in a sandbox, each one
  approved; an "Access in this conversation" panel instead of icons; "New project..."

**Next:** polishing from everyday use. Ideas and wishes are welcome in the [issues](../../issues).

## Notes

- Ollama service control always targets the local machine — even if a remote
  server (e.g. BC-250) is selected in the window, start/stop/autostart act locally.

## Support this project

This software is free and open source, and it will stay that way. If you find it useful, you can buy me a coffee. Donations help cover servers, domains and test hardware.

[![Buy me a coffee](https://img.shields.io/badge/Buy_me_a_coffee-buycoffee.to-F2A33A?style=for-the-badge)](https://buycoffee.to/cyryllo)

Link: https://buycoffee.to/cyryllo

Note: buycoffee.to is a Polish service. Payments by card, Google Pay and Apple Pay are available.
