# LamaDeck user guide

What LamaDeck can do, and how to turn each part on. Every screen is described in the order it
appears in the sidebar. *(Po polsku: [PRZEWODNIK.md](PRZEWODNIK.md))*

## Installation and first start

**Debian / Ubuntu** — add the APT repository [deb.cyryllo.pl](https://deb.cyryllo.pl) once, then
LamaDeck updates together with the system:

```
curl -fsSLo /tmp/cyryllo-archive-keyring.deb https://deb.cyryllo.pl/cyryllo-archive-keyring.deb
sudo apt install /tmp/cyryllo-archive-keyring.deb
sudo apt update && sudo apt install lamadeck
```

The files from the [releases page](https://github.com/cyryllo/LamaDeck/releases) work too:
`sudo apt install ./cyryllo-archive-keyring.deb ./lamadeck_*_all.deb` (the first one adds the same
repository). If you installed LamaDeck from the old repository (cyryllo.github.io), a regular
`sudo apt update && sudo apt upgrade` moves you to the new one by itself.

**Any other distribution** — download `LamaDeck-<version>-x86_64.AppImage` from the releases page,
then `chmod +x LamaDeck-*-x86_64.AppImage` and run it. On the first start it asks whether to add
itself to the applications menu.

You'll find LamaDeck in the menu under **Utilities**. Everything else — Ollama, the router,
SearXNG — is installed from inside the app, with one button each.

> You don't need a terminal for anything below. When an action needs administrator rights
> (installing Ollama, changing its settings), the usual KDE password dialog appears.

## Dashboard

![Dashboard](img/en/panel.png)

The first screen shows the whole stack on this computer:

- **Ollama** — the switch starts and stops the Ollama service. The card lists the hosts that are
  online, the models loaded in memory and the GPU load.
- **LiteLLM Router** — one address for all your programs (see [LiteLLM Router](#litellm-router)).
- **Computer resources** (the wide card below) — CPU, VRAM and RAM, network traffic and processor
  load, updated every two seconds.

**Installing the services:** a card of something that isn't installed yet shows an **Install**
button instead of the switch. Ollama is installed with its official script (asks for your
password); the router installs for your user only, without a password and without Docker. The installation runs in the background, and you get a desktop notification when it
finishes.

At the top, **All services** starts or stops Ollama and the router in the right order, **Restart**
restarts them, and **Stop all** stops them.

## Ollama hosts

![Ollama hosts](img/en/hosty.png)

LamaDeck can manage Ollama on several computers at once — this one and others on your home network.

- **Add host** — type the other computer's address (e.g. `192.168.0.236`). `http://` and port
  `11434` are added for you.
- On the **other computer**, Ollama has to accept connections from the network. If it also runs
  LamaDeck: *Settings → Ollama environment variables → `OLLAMA_HOST`* switch on, then **Save**.
- For each host you see the Ollama version, response time, memory used by models and the list of
  models (green memory icon = loaded, grey disk = only on disk).
- **Memory (RAM)** for this computer shows what Ollama really uses. On computers with an **APU**
  (graphics built into the processor) part of a model sits in ordinary RAM shared with the GPU —
  shown as "Ollama X GB + APU Y GB", with details in the tooltip.
- **Restart** and **Log** work for this computer only. This computer can't be removed from the
  list; other hosts have a delete button.

## Models

![Models](img/en/modele.png)

**Finding and downloading a model:**

1. Type a name (e.g. `qwen3`) and press **Search**. LamaDeck searches the official Ollama library
   and Hugging Face (GGUF files) at the same time.
2. Click a result — on the right you see every variant with its **real file size** and context
   length.
3. Click a variant. Below you see the estimated memory it needs.
4. Choose the target computer in **To host** and press **Download**. The progress bar shows size
   and speed; **Cancel** stops it, and the next download continues where it stopped.

If you know the exact name (`llama3.2:3b`, `hf.co/user/repo:Q4_K_M`), type it and press Enter — the
download starts right away. A pasted link to ollama.com or huggingface.co opens the variants of
that model.

**Filters next to the search field:**

- **Only MoE models** — mixture-of-experts models only. They compute just a part of the model per
  word, so they run much faster on APUs and computers without a strong graphics card.
- **Community models** — also models other people published on ollama.com (`author/model`).
  They're hidden by default, because Ollama doesn't review them.

**Installed models** are shown as tiles from all hosts, filterable by kind (Chat, Code,
Embedding, Vision). Each tile has **Load** / **Unload** (to or from memory), **Copy to host**
(downloads the same model on another computer) and the delete button.

## Chat

![Chat with web search](img/en/czat.png)

A chat with any model on any host, straight from Ollama — with files, the web and tools. It
doesn't need the router.

**Basics:**

- Choose the model in the panel at the top left (above the list of conversations). Tags under it say what it can do: *pictures*, *thinking*,
  *tools*, and whether it's already *in memory*.
- **Enter** sends, **Shift+Enter** starts a new line. While the model writes, **Send** turns into
  **Stop**.
- **Adding to the request mid-answer:** when you type a new message while the model is thinking
  or writing, the button turns into **Stop and send**. The answer stops at once and your message
  goes right after it — handy when the model thinks for too long or heads the wrong way. What it
  already wrote stays in the conversation as interrupted; if it was only thinking, the empty answer
  is removed. The chat in the browser works the same way.
- Under every answer: tokens per second, the number of tokens and the time. That panel shows
  the details and **Context** — how much of the model's memory for the conversation is used.
  From 80% you get a warning; then start a **New conversation**.
- **Model thinking** turns reasoning on or off for models that think before answering (qwen3,
  gemma4…) — off, short answers come in a fraction of a second. **Show reasoning** shows it in
  the conversation.
- Icons next to an answer: **copy** the answer, **regenerate** it (with the model chosen now —
  handy for comparing models), and **edit** the last question. The icon above a code block copies
  just that code.

**Attachments** — the paperclip button, dragging a file onto the window, or **Ctrl+V** with a
screenshot:

- pictures (for models tagged *pictures*),
- documents: PDF, Word, Excel, PowerPoint, LibreOffice, EPUB,
- text files: code, `.txt`, `.md`, `.csv`…
- Files over 100 KB (up to 20 MB) are searched by excerpts instead of being pasted whole. This
  needs an embedding model — *Settings → Chat → Model for searching large files*; if you have
  none, the **Download** button there gets the recommended one.

**Links:** paste a link into the question and LamaDeck downloads the page itself and adds its text.

**Web search** (the answer cites its sources [1], [2]…):

1. *Settings → Chat → Web search → Results source* — choose **SearXNG on this computer** and press
   **Install** (a few minutes, no password). Or choose your own SearXNG server, or **Ollama**
   with an API key from your free ollama.com account.
2. **Test search** checks that it works.
3. In the chat, click the **globe** button next to the paperclip — it lights up blue. Every
   question is now searched on the internet until you click it again.

The model writes 1–3 search queries, LamaDeck reads up to 5 pages, picks the passages that match
your question, and the answer lists the clickable sources below. In the bubble you can see what
it's doing at the moment.

The folder button next to the globe turns on the **working folder** — see the next section. The
**plug** button (visible when an MCP server is on in Settings) gives the model tools of other
programs — see [MCP servers](#mcp-servers). **Open in the browser** at the top of the screen opens
the current conversation in the [chat in the browser](#chat-in-the-browser).

**Conversations** are saved automatically after every answer (only on this computer). The list on
the left opens them and searches titles and content. Right-click a conversation to **Rename**
(also double-click or F2), **Export to Markdown** or **Delete**.

## Working folder

![The model working on files in a folder](img/en/katalog.png)

The model can work directly with the files of a folder you choose — read them, search them, create
and change them. It needs a model tagged *tools* (qwen3, gemma4…); with other models LamaDeck tells
you to pick one that can.

**How to use it:**

1. In the chat, click the **folder** button next to the globe and choose a folder (e.g. a project).
   A bar above the message field shows it, together with whether writes need your approval; the ✕
   there closes the folder.
2. Ask in plain words: "what does this project do?", "add a button to index.html", "write a Tetris
   game in one HTML file". Whenever you ask it to **write, create or change** something, the model
   saves it to a file in the folder by itself — you don't have to say "save it". In the chat it only
   tells you which files it saved.
3. Each step shows in the answer: "› looked through the working folder", "› read the file: index.html",
   "› changed the file: index.html". Below the answer, **Saved files** lists what the model wrote.
4. Click a saved file to open a **preview next to the conversation** (the left column hides for the
   time being, ✕ brings it back; drag the border to change the width). Three views: **Code** (with
   line numbers), **Changes** (what the model changed in this session) and **Page** (a web page or a
   game shown as in a browser). The preview refreshes by itself whenever the model saves the file
   again. The arrow button opens the file in its default app.

   ![File preview](img/en/podglad.png)

   **Page** needs the QtWebEngine module (in the `.deb` and the AppImage; `install.sh` installs or
   offers it). Without it, **Page** opens the file in your web browser instead.

**Every write needs your approval.** Before anything is saved, a window shows exactly what changes
(added lines green, removed red):

![Approving a change](img/en/zapis.png)

- **Save** — only this change.
- **Allow for this session** — further writes in this folder without asking, until you close
  LamaDeck.
- **Always allow for this folder** — remembered for this project, also after a restart.
- **Reject** — the file stays as it was, and the model is told not to repeat the change.

**How much to ask — for all folders and per project:**

- *Settings → Chat → Writing in the working folder* sets the default for every new folder:
  **Ask every time** (the default), **Ask once per session** (the first approval lets further
  writes through until you close LamaDeck) or **Always allow**.
- A particular project can have its own choice: click **Writing: … ▾** on the folder bar and pick
  one of the same options, or **As in Settings**. The project's choice wins over the default — so
  you can, say, always allow everywhere but keep asking in one important project.

**Good to know:**

- The model can't leave the chosen folder (not even through `..` or a symbolic link), can't delete
  files and can't run commands. It takes at most 25 steps per question. Hidden folders and folders
  like `.git`, `node_modules` or `venv` are skipped.
- Writing a long file (a whole game, a long page) can take a few minutes on slower hardware: the
  model has to produce the whole file before anything appears. The bubble says the model is still
  working and counts the seconds; the approval window follows.
- Turn the globe off while working on files, unless you really want a web search — search results
  take a large part of the model's context.
- The folder is saved with the conversation and comes back when you open it.

## Chat in the browser

The same chat as in the window — the same models and the same saved conversations — at an address
in your web browser. Start a conversation at the computer and carry on from your phone.

![Chat in the browser](img/en/www.png)

**Turning it on** — *Settings → Chat in the browser*:

![Chat in the browser in Settings](img/en/ustawienia-www.png)

1. Switch **Chat in the browser** on. It works at `http://localhost:11500`, on this computer only.
   **Open in the browser** at the top of the Chat screen (and *Chat in the browser* in the tray
   menu) opens it with the conversation you have open.
2. For your phone or another computer at home: set a **Password** (at least 8 characters), then
   switch **Access from the home network** on. The card shows the address with this computer's IP
   and a QR code — scan it with the phone's camera and sign in.

**What you can do in the browser** — everything from the [Chat](#chat) screen: answers as they're
written, statistics and context, thinking on/off, web search with sources, links in a question,
attachments (paperclip, drag and drop, paste a screenshot), copy, regenerate and edit, rename,
export to Markdown and delete. Also the [Working folder](#working-folder): the folder button, the
approval window before every write, **Saved files** under the answer and the preview next to the
conversation (Code, Changes, Page). On a phone the conversation list is behind the ☰ button:

![On a phone](img/en/www-telefon.png)

**Good to know:**

- The chat works as long as LamaDeck runs — also hidden in the tray (with *Start the program after
  login* it's always there).
- One conversation can't be answered in two places at once. While an answer is being written in the
  window, the browser can only read that conversation, and the other way round. Afterwards both
  show the whole conversation.
- In the browser you can only pick a working folder that was chosen in the app before (recent ones
  and those of saved conversations) — nobody can point at an arbitrary folder from a phone.
  *Allow for this session* given in the window also works in the browser, and the other way round.
- Security: off by default; without the home network it only listens on this computer. On the home
  network every device needs the password, and changing it signs out all devices. The connection
  is plain HTTP (not encrypted), so turn it on only in a trusted home network. A page from the
  working folder runs in a sandbox and can't reach the chat.
- Settings, models and services are managed in the app only.

## MCP servers

The chat can use tools of other programs through **MCP** (Model Context Protocol). For example
ArchFlow draws diagrams: ask *"Draw a diagram of my homelab in ArchFlow"* and the model builds the
diagram itself and gives you its link. It works in the app window and in the chat in the browser.

**Adding a server** — *Settings → Chat → MCP servers*:

![MCP server window](img/en/serwer-mcp.png)

- **Add ArchFlow** fills in the fields for you. In ArchFlow running in Docker, turn MCP on (set
  `MCP_TOKEN` in the container's `.env` file and restart it), then enter the address
  `http://<server>:9500/mcp` and the same token in LamaDeck. Without Docker choose **Command**:
  `npx -y archflow-mcp@latest` (needs Node.js) with `ARCHFLOW_URL` or `ARCHFLOW_DIR` (a folder for
  the diagrams).
- **Add server** — any other MCP server: at an **HTTP address** (with or without a token) or as a
  **command** run on this computer, with environment variables (`KEY=VALUE`, one per line).
- The address can start with `http://` or `https://`. On a home network `http://` is usually
  enough; for a server on the internet use `https://`. A certificate from a trusted authority
  (e.g. Let's Encrypt) works right away. If the server has its own certificate, choose its file
  in the **Certificate (CA)** field.
- **Test connection** shows how many tools the server has, or a plain error. The switch next to a
  server turns it off without removing it.

![The model draws a diagram in ArchFlow](img/en/mcp.png)

**In the chat** turn on the plug button next to the globe. The model needs the *tools* tag (e.g.
qwen3, gemma4). Every tool use shows in the answer, e.g. "› used the tool: build_diagram (ArchFlow)".

An example result of such a conversation in ArchFlow:

![A diagram drawn by the model in ArchFlow](img/en/archflow.png)

![Asking before a tool](img/en/mcp-zgoda.png)

**Approvals** — *Ask before using MCP tools*: **Only before deleting** (the default) or **Before every
tool that changes something**. Read-only tools always work without asking. The window shows the
server, the tool and exactly what the model wants to pass.

**Good to know:**

- Tool descriptions take a few thousand tokens. LamaDeck warns you when the context window is
  smaller than 32k — raise `OLLAMA_CONTEXT_LENGTH` in Settings. Bigger models cope best (e.g.
  qwen3:30b-a3b, gemma4:26b); 7–8B models often get lost.
- A command server starts on first use and runs until you close LamaDeck.
- The token is stored in the app's settings as plain text.
- When a server is unreachable, the answer goes on without its tools and a note appears above the
  question box.

## LiteLLM Router

![LiteLLM Router](img/en/router.png)

The router gives all your programs one address, `http://localhost:4000/v1` (OpenAI-compatible),
behind which are the models of all your hosts.

- **Start** runs it. Changes to routes take effect after **Restart the router** — a bar reminds
  you.
- **Add alias** — a fixed name such as `code` or `chat` for a chosen model. Programs use the
  alias, so you can swap the model behind it without changing anything in them.
- **When a model is on several hosts** — take turns, least busy, or fastest.
- **All models** — which models the router offers under their own names.
- **Connect a program** → **Config for Continue...** — ready settings for **Continue.dev** (a
  `config.yaml` to copy, with your aliases first). Your own scripts can use the same address.
- **API key** — off by default (anyone on your network can use the models); on, the key is added
  to the Continue settings.

## Log

![Log](img/en/dziennik.png)

Messages from Ollama, LiteLLM, SearXNG and LamaDeck itself in one place. The buttons at
the top filter by service. Errors come with a **plain explanation** of what they mean and, where
it applies, a link to the host. **Save to file** keeps the log; **Clear view** only hides it.

Reading the Ollama service log needs permission: **Load now** reads it once (asks for your
password), **Allow permanently** adds your account to the `systemd-journal` group (works after you
log in again).

## Settings

![Settings](img/en/ustawienia.png)

- **Interface language** — seven languages, the change is immediate.
- **Autostart** — Ollama with the system, the router after login.
- **System tray icon** and **Start the program after login** — see [System tray](#system-tray).
- **Versions and updates** — **Check for updates** for Ollama, LiteLLM and SearXNG. Nothing updates
  by itself.
- **Chat** — the model for searching large files, the default write permission in the working
  folder (see [Working folder](#working-folder)) and the web search source (see [Chat](#chat)):

![Chat settings](img/en/ustawienia-czat.png)

- **MCP servers** (in the Chat card) — tools of other programs for the model (see
  [MCP servers](#mcp-servers)).
- **Chat in the browser** — on/off, port, access from the home network with a password, the address
  and a QR code (see [Chat in the browser](#chat-in-the-browser)).
- **Ollama environment variables** (lower on the same screen) — each with a short description.
  **Apply recommended values** fills in a starting set (16k-token context, 30 minutes in memory,
  two models at once, Vulkan for AMD graphics) — it only fills the form, so look it over first.
  **Save** writes everything at once and restarts Ollama once (asks for your password).

### Open WebUI from an older version

Older versions of LamaDeck could install Open WebUI. From 1.4.0 it's no longer part of the program —
the built-in [Chat](#chat) and the [chat in the browser](#chat-in-the-browser) do its job. If Open
WebUI is still on your computer, LamaDeck shows one information window at the first start (**Go to
Settings** or **Later**), and the **Versions and updates** card gets the row *Open WebUI · no longer
part of the program* with an **Uninstall...** button. The row appears only while Open WebUI is
installed.

**Uninstall...** first asks for confirmation. Open WebUI keeps its data (accounts, chats, uploaded
files) inside its own program folder, so the data go away together with it. That's why, when there
are any, the **Open WebUI data** window asks what to do:

- **Back up and uninstall** — you choose where to save a `.zip` with the data, then it uninstalls,
- **Delete without a backup** — asks once more, then deletes everything,
- **Cancel** — nothing changes.

Then LamaDeck stops Open WebUI, removes its user service (`open-webui.service`) and uninstalls the
program (`uv tool uninstall open-webui`). Nothing is removed without your answer.

## System tray

![Tray panel](img/en/zasobnik.png)

Turn on *Settings → System tray icon*. Then:

- left click on the icon — this small panel: service switches, CPU / VRAM / RAM, models in memory,
  **Open chat** and **Open the control panel**,
- middle click — the main window, right click — the menu with **Quit** (and **Chat in the browser**
  when it's on),
- closing the window only hides it in the tray; quit with **Quit** in the icon's menu,
- **Start the program after login** starts LamaDeck already hidden in the tray,
- after an update just start LamaDeck again: the new version asks the running old one to close and
  takes its place (from 1.3.1 on; close 1.3.0 or older once with **Quit**).

## Where your data is

| What | Where |
|---|---|
| Settings | `~/.config/LamaDeck/LamaDeck.conf` |
| Chat conversations (the window and the browser share them) | `~/.local/share/LamaDeck/czaty/` |
| SearXNG | `~/.local/share/LamaDeck/searxng/`, settings in `~/.config/LamaDeck/searxng/` |
| Router settings | `~/.config/LamaDeck/litellm_config.yaml` |

Removing or updating LamaDeck doesn't touch any of these. Nothing leaves your computer, except web
searches you turn on yourself.

## Problems

- **A host is "offline"** — check that the computer is on and that Ollama there accepts network
  connections (`OLLAMA_HOST`, see [Ollama hosts](#ollama-hosts)). The log explains the error.
- **The model forgets the beginning of the conversation** — the context is full (the bar in the
  chat turns red). Start a new conversation or raise `OLLAMA_CONTEXT_LENGTH` in Settings.
- **A big file or web search waits a long time** — the embedding model is loading next to the
  chat model. With `OLLAMA_MAX_LOADED_MODELS=2` (one of the recommended values) both stay in memory.
- **A web search gives no results** — press *Test search* in Settings; SearXNG may be stopped.
  Some search engines occasionally ask for a captcha; SearXNG then uses the others.

- **The phone can't open the chat in the browser** — the phone must be on the same network and
  *Access from the home network* must be on. A firewall on the computer (e.g. `ufw`) may block the
  port — allow `11500/tcp`. If the card says *Did not start*, another program uses the port —
  change **Port**.

- **After an update the old version still starts** — the running copy is older than 1.3.1 and
  doesn't know it should hand over: close it once (tray icon → **Quit**) and start LamaDeck again.
  If you once installed it with `install.sh` and now use the `.deb`, remove the old copy with
  `./install.sh --uninstall` — its menu entry may still start the old version. With apt, run
  `sudo apt update` first, so apt knows about the new version.

- **An MCP server says "certificate is not trusted"** — the server uses its own (self-signed)
  certificate. Choose its file in the server's **Certificate (CA)** field (*Settings → Chat → MCP
  servers → Edit*). Only the public certificate, never the private key.

- **The model shows code in the chat instead of saving it** — check that the folder bar is visible
  (the folder is chosen) and that the model is tagged *tools*. Smaller models sometimes ignore the
  instruction; then just say "save it".

Found a bug? [Report it on GitHub](https://github.com/cyryllo/LamaDeck/issues).
