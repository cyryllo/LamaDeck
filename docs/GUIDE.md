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

**The screen:** while the Chat screen is open, your saved conversations are listed in the main
sidebar under **Chat** (see [Conversations](#conversations) below). Next to it is the chat column:
the model card at the top and the **Files** card of the working folder below it (see
[Working folder](#working-folder)). The conversation itself takes the rest of the window.

**Basics:**

- Choose the model in the card at the top of the chat column. A line under it gives its size and host,
  and tags say what it can do: *pictures*, *thinking*, *tools*, and whether it's already *in memory*.
- **Enter** sends, **Shift+Enter** starts a new line. While the model writes, **Send** turns into
  **Stop**.
- **Adding to the request mid-answer:** when you type a new message while the model is thinking
  or writing, the button turns into **Stop and send**. The answer stops at once and your message
  goes right after it — handy when the model thinks for too long or heads the wrong way. What it
  already wrote stays in the conversation as interrupted; if it was only thinking, the empty answer
  is removed. The chat in the browser works the same way.
- Every answer shows tokens per second, the number of tokens and the time. The model card has one
  line **Last answer: 15.1 tok/s · 20.6 s** — hover over it to see generation, prompt processing,
  tokens and total time. The **Context** bar above it shows how much of the model's memory for the
  conversation is used. From 80% you get a warning; then start a **New conversation**.
- **Model thinking** turns reasoning on or off for models that think before answering (qwen3,
  gemma4…) — off, short answers come in a fraction of a second. **Show reasoning** shows it in
  the conversation.
- Icons next to an answer: **copy** the answer, **regenerate** it (with the model chosen now —
  handy for comparing models), and **edit** the last question. The icon above a code block copies
  just that code.
- Under the question box there are only the paperclip (attachments) and **Send**.

**Access in this conversation** — under the model and the *Model thinking* / *Show reasoning*
switches, the model card has switches for what the model may do beyond the conversation itself
(a switch that is on is amber):

- **Internet** — web search in answers (see below) and network access for console commands. One
  switch for both.
- **Working folder** — the model works on the files of a folder you choose (see
  [Working folder](#working-folder)). Turning it on opens a folder picker; the **Files** card below
  then shows the folder's path, the folder button (another folder), **Writing: … ▾** and the
  folder's files.
- **Console** — the model runs commands in the working folder (see [Console](#console)). It's
  available only with a working folder and when the sandbox works; otherwise it's greyed out and its
  tooltip says why.
- **MCP servers** — tools of other programs (see [MCP servers](#mcp-servers)). Greyed out until you
  turn a server on in Settings.
- **Project memory** — the model remembers the project between conversations (see
  [Project memory](#project-memory-agentsmd)). Available with a working folder; on by default.

The switches are saved with the conversation: when you open an older conversation, its folder and
switches come back. A **New conversation** starts with everything off. Hover over a switch to see
what it does. When the window is low, the model card scrolls.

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
3. In the chat, turn on **Internet** under *Access in this conversation*. From now on the model may
   search the web in this conversation until you turn it off.

**It searches only when the question needs it.** A model tagged *tools* (qwen3, gemma4…) decides by
itself and searches only for things it doesn't reliably know — news, versions, prices,
documentation; each search shows as a step "› searched the web: …". Other models first write the
search queries and say when no search is needed (a greeting, a coding question) — then nothing goes
to the search engine. When it does search: the model writes 1–3 search queries, LamaDeck reads up to 5 pages, picks the passages that match
your question, and the answer lists the clickable sources below. In the bubble you can see what
it's doing at the moment.

**Open in the browser** at the top of the screen opens the current conversation in the
[chat in the browser](#chat-in-the-browser). **New project...** next to **New conversation** starts
a conversation already set up for work on a project (see [Working folder](#working-folder)).

### Conversations

Conversations are saved automatically after every answer (only on this computer). While the Chat
screen is open, the main sidebar shows them under the **Chat** item: a **Search conversations...**
box (it searches titles and content) and the list — one line each, the title and below it the date
and the model. Click a conversation to open it. Right-click it to **Rename** (also double-click or
F2), **Export to Markdown** or **Delete** (also the Delete key). Hover over the list to see where the
conversations are saved. On the other screens the sidebar looks as usual.

## Working folder

![The model working on files in a folder](img/en/katalog.png)

The model can work directly with the files of a folder you choose — read them, search them, create
and change them. It needs a model tagged *tools* (qwen3, gemma4…); with other models LamaDeck tells
you to pick one that can.

**How to use it:**

1. In the chat, turn on **Working folder** under *Access in this conversation* and choose a folder
   (e.g. a project) — or press **Choose a folder...** in the **Files** card. The card then shows the
   folder (see [The Files card](#the-files-card) below). Turning the switch off closes the folder.
2. Ask in plain words: "what does this project do?", "add a button to index.html", "write a Tetris
   game in one HTML file". Whenever you ask it to **write, create or change** something, the model
   saves it to a file in the folder by itself — you don't have to say "save it". In the chat it only
   tells you which files it saved.
3. Each step shows in the answer: "› looked through the working folder", "› read the file: index.html",
   "› changed the file: index.html". Below the answer, **Saved files** lists what the model wrote.
4. Click a saved file (or any file in the **Files** card) to open a **preview next to the
   conversation**: the conversation narrows to about half of the space (drag the border to change the
   width) and ✕ closes the preview. A file always opens in **Code** (with line numbers); **Changes**
   shows what the model changed in this session, **Page** (only for `.html` and `.svg`, after you
   click it) shows a web page or a game as in a browser, and **Image** shows a picture (`.png`,
   `.jpg`, `.gif`, `.webp`, `.svg`…) scaled down to the panel, with its size in pixels — pictures
   open in **Image** straight away. Markdown files (`.md`) open in **Markdown** — headings, lists,
   tables, code and pictures from the folder; links to other files open them in the preview, and
   task-list checkboxes (`- [ ]`) can be ticked and unticked with a click (then **Save**). The
   preview refreshes by itself whenever the model saves the file again. The arrow button opens the file in its default app.
5. **Code** is an editor: fix something yourself and click **Save** (or press Ctrl+S). The header
   says "Unsaved changes" until you save. If the model changes the file while you're editing, your
   edits stay and a note says so — **Save** then overwrites the model's version, **Reload from disk**
   drops your edits. Closing the preview, opening another file or another conversation with unsaved
   edits asks first. Files over 2 MB and files that aren't UTF-8 text are preview only. A file with
   Windows line endings (CRLF) keeps them.

   ![File preview](img/en/podglad.png)

   **Page** needs the QtWebEngine module (in the `.deb` and the AppImage; `install.sh` installs or
   offers it). Without it, **Page** opens the file in your web browser instead.

### The Files card

The **Files** card in the chat column, under the model card, shows the working folder of the open
conversation:

- the header **Files** with the folder's path, the folder button (picks another folder) and a
  refresh button,
- **Writing: … ▾** shows and changes whether writes in this folder need your approval (see below),
- the folder's tree: folders first, then files, alphabetically. The same things are skipped as for
  the model (`.git`, `node_modules`, `venv`, hidden files…). Click a folder to expand or collapse
  it; click a file to open it in the preview on the right (**Code**, and **Changes** / **Page** / **Image** where they fit) —
  **Code** is also an editor (**Save** / Ctrl+S).
- Right-click a file or folder for **Rename...** (also F2) and **Delete...** (also Delete key). Deleting
  asks first and moves it to the system trash, so you can restore it.
- Files the model saved in this conversation have a dot: amber = changed, green = new (hover to
  see which).

The tree refreshes by itself — after each step of the model, at the end of the answer, and every few
seconds, so files created e.g. by a console command show up too. Without a working folder the card
shows a short hint and a **Choose a folder...** button.

### New project

**New project...** (next to **New conversation** at the top of the Chat screen) sets everything up
in one window: **Project name** (the folder's name unless you type your own), **Working folder**
(**Choose...**), **Writing files**, and the **Internet**, **Console**, **MCP servers** and **Project memory
(AGENTS.md)** switches.
**Start** opens a new conversation set up that way and saves it right away under the project's name;
**Cancel** changes nothing. You can change all of it later under *Access in this conversation*.

In the conversation list in the sidebar, projects (conversations with a working folder) have an
amber folder icon and plain chats a grey speech bubble; hover a project to see its folder. The chat
in the browser marks them the same way.

### Project memory (AGENTS.md)

A model doesn't remember earlier conversations. The project memory is a short `AGENTS.md` file in
the working folder — what the project is, decisions, structure, what's left to do, a short history:

- **LamaDeck reads it for the model** at every answer (the first 12 thousand characters; the model
  reads the rest of a longer file itself). A new conversation in the same folder starts with
  everything the earlier ones settled. `AGENTS.md` is the name other coding tools look for too.
- **The model keeps it up to date** after meaningful work — the step shows in the answer as
  "› updated the project memory: AGENTS.md". Like every write, it needs your approval.
- **Summarize** (the small button under the switch, next to "AGENTS.md · 2.4 KB") works even when the
  model forgot: the model writes a new version from this conversation, and a window shows the change
  — **Save**, **Edit** (the new version opens in the editor on the right, you correct it and save) or
  **Reject**.

The **Project memory** switch is in *Access in this conversation*; it's on whenever the conversation
has a working folder, and it's saved with the conversation. In the file tree `AGENTS.md` has an amber
icon. The chat in the browser has the same switch and **Summarize**.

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
- A particular project can have its own choice: click **Writing: … ▾** in the **Files** card and
  pick one of the same options, or **As in Settings**. The project's choice wins over the default — so
  you can, say, always allow everywhere but keep asking in one important project.

**Good to know:**

- The model can't leave the chosen folder (not even through `..` or a symbolic link) and can't
  delete files. It runs commands only with the [Console](#console) switch on. It takes at most 25
  steps per question. Hidden folders and folders like `.git`, `node_modules` or `venv` are skipped.
- Writing a long file (a whole game, a long page) can take a few minutes on slower hardware: the
  model has to produce the whole file before anything appears. The bubble says the model is still
  working and counts the seconds; the approval window follows.
- Keep **Internet** off while working on files, unless you really want a web search or a command
  needs the network — search results take a large part of the model's context.
- The folder and the switches are saved with the conversation and come back when you open it.

## Console

With the console on, the model can run commands in the working folder: tests, builds,
`git status` / `git diff`, the project's scripts. It reads the output and carries on — for example,
fixes the code and runs the tests again. It needs a model tagged *tools* (as the working folder
does).

**How to use it:**

1. Under *Access in this conversation* turn on **Working folder** (choose the folder), then
   **Console**. Or set both up at once with **New project...**.
2. Ask in plain words: "run the tests and fix what fails", "build the project", "what changed since
   the last commit?".
3. Before every command a window asks for your approval.
4. Each command shows as a step in the answer, e.g. "› ran: npm test (3.1 s)", "› ran: npm test -
   exit code 1 (2.4 s)" or "› you rejected the command: …". **▸ show output** next to it unfolds a code block
   right in the conversation — `$ the command` and what it printed, with a copy icon; **▾ hide
   output** folds it again.

**Every command needs your approval** — the window **The model wants to run a command**:

![Approving a command](img/en/konsola-zgoda.png)

- at the top, the model's short reason, then the exact command,
- below it, where and how it runs: "in folder: ~/project · no internet access · limit 2 min" (or
  *with internet access*),
- when the folder isn't in a git repository, a warning: *you won't be able to undo changes to
  files*,
- **Run command** runs it, **Reject** doesn't (the model is told you rejected it),
- **Always allow: npm test** runs it and from now on lets commands starting with `npm test` run
  without asking; **Block: npm test** rejects it and from now on refuses them without asking.

Enter doesn't run the command; you have to click a button.

**Commands without asking and blocked commands** — *Settings → Chat → Console* has two lists, one
rule per line; a rule matches the start of a command (`npm test` also matches
`npm test -- --watch`):

- **Without asking** — at first only commands that just read: `ls`, `pwd`, `cat`, `head`, `tail`,
  `wc`, `grep`, `git status`, `git diff`, `git log`, `git show` (**Restore defaults** brings them
  back). They apply only to simple commands: with `;`, `|`, `&`, `>`, `<` or `$(...)` LamaDeck always
  asks — after those characters anything can follow. In the answer such a command shows as
  "› ran without asking: …".
- **Always blocked** — e.g. `git push`, `sudo`: the model is refused without asking you ("› blocked
  in Settings: …"), also when the command is hidden in a longer chain. It's a convenience, not
  protection — the sandbox is the protection.

The **Always allow** / **Block** buttons in the approval window add rules to these lists.

**The sandbox** — commands run in [bubblewrap](https://github.com/containers/bubblewrap):

- they can write only in the working folder; the rest of the system is read-only,
- the rest of your home folder is hidden (SSH keys, browser passwords, other projects); programs
  installed for your user (`~/.local/bin`, uv, nvm, cargo, go, bun, deno) are visible read-only, so
  your tools still work,
- `/run`, `/tmp`, `/media` and `/mnt` are empty — no access to the desktop session (DBus), the
  ssh-agent or other disks,
- network only with the **Internet** switch on (e.g. for `npm install` or `pip install`),
- each command gets at most 2 minutes — don't use it for development servers or watchers
  (`npm run dev`, `--watch`) that never finish on their own,
- **Stop** ends the command together with all its processes.

**Good to know:**

- The model gets up to about 20,000 characters of the output (the start and the end, where errors
  usually are); the conversation keeps up to 100,000 characters and **show output** displays about
  30,000 of them (also the start and the end).
- Commands and their output are saved with the conversation and included in the Markdown export
  (a long output there is shortened).
- The console needs the `bubblewrap` package. The `.deb` installs it, `install.sh` offers it, and
  the AppImage uses the system's `bwrap`. Without it the **Console** switch is greyed out — install
  the package (Debian/Ubuntu: `sudo apt install bubblewrap`).
- The [chat in the browser](#chat-in-the-browser) has the console too, with the same approval
  window.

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
export to Markdown and delete. Also the [Working folder](#working-folder): the approval window
before every write, **Saved files** under the answer and the preview next to the conversation
(Code, Changes, Page, Image — Code with editing and **Save**, Ctrl+S); and the [Console](#console): the same **The model wants to run a command**
window (**Reject** / **Run command**) and **show output** next to each command.

**Access in this conversation** is a box in the side panel: the **Internet** switch, **Working
folder** (a list of folders) with the writing mode below it, **Console** and **MCP servers** — the
same switches as in the window. Under it, the **Files** section shows the same tree of the working
folder as the [Files card](#the-files-card) in the window; click a file to open the preview panel. It
works also in a new conversation once a folder is chosen. On a phone the conversation list, this box
and the files are behind the ☰ button:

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

**In the chat** turn on **MCP servers** under *Access in this conversation* (the switch is greyed
out until a server is on in Settings). The model needs the *tools* tag (e.g. qwen3, gemma4). Every tool use shows in the answer, e.g. "› used the tool: build_diagram (ArchFlow)".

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
  by itself. Once a day LiteLLM and Ollama are also checked in the background: a new version shows as
  "· 0.40.22 available" here, as an amber bar with **Update** on the Ollama / Router LiteLLM card of
  the Dashboard (new models often need a newer Ollama), next to each host's version on **Ollama
  hosts** (remote ones too — update those on their own computer), in the Log and as one desktop
  notification per version.
- **Chat** — the model for searching large files, the default write permission in the working
  folder (see [Working folder](#working-folder)) and the web search source (see [Chat](#chat)):

![Chat settings](img/en/ustawienia-czat.png)

- **MCP servers** (in the Chat card) — tools of other programs for the model; it uses them once you
  turn on the **MCP servers** switch in the chat (see [MCP servers](#mcp-servers)).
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

- **The model shows code in the chat instead of saving it** — check that **Working folder** is on
  under *Access in this conversation* (the folder's path shows below it) and that the model is
  tagged *tools*. Smaller models sometimes ignore the instruction; then just say "save it".

- **The Console switch is greyed out** — turn on **Working folder** first; commands run only in it.
  If it's still grey, the tooltip says why: usually `bubblewrap` is missing (`sudo apt install
  bubblewrap`), see [Console](#console).

- **A command stops after 2 minutes** — that's the limit for one command. Start development servers
  and watchers yourself, outside the chat.

Found a bug? [Report it on GitHub](https://github.com/cyryllo/LamaDeck/issues).
