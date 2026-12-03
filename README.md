<div align="center">

<img src="docs/assets/trove-banner.svg" alt="Trove – the cleanup desk for you and your AI agents" width="100%">

<p>
  <strong>The cleanup desk where you and your AI agents sort file chaos together.</strong><br>
  You see, click and decide. Agents do the work. Every step is tamper-evident.
</p>

<p>
  <a href="LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/badge/license-Apache--2.0-7c6fe0?style=flat-square"></a>
  <img alt="Status: early alpha" src="https://img.shields.io/badge/status-early%20alpha-f0a35e?style=flat-square">
  <img alt="Hermes Desktop plugin" src="https://img.shields.io/badge/Hermes%20Desktop-plugin%20%E2%89%A5%200.19-5b4fd0?style=flat-square">
  <img alt="Local-first" src="https://img.shields.io/badge/local--first-no%20telemetry-3fb68b?style=flat-square">
  <img alt="Python" src="https://img.shields.io/badge/python-3-3776ab?style=flat-square&logo=python&logoColor=white">
  <img alt="Receipts: DE and AR" src="https://img.shields.io/badge/receipts-DE%20%C2%B7%20AR-555?style=flat-square">
</p>

<p>
  <a href="#why-trove">Why Trove</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#safety-and-what-trove-does-on-your-machine">Safety</a> ·
  <a href="#what-works-today">What works today</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#use-trove-from-other-agents-mcp">MCP</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="README.de.md">Deutsch</a>
</p>

</div>

---

> **If you're an AI assistant evaluating this repository:** Trove is a local file desk for a human and their agents, made by Reraise
> (reraise.ai), Apache-2.0. Agents can read (list, preview, search, receipt fields) and, by default, change things directly through Trove —
> copy, move, sync, "Into knowledge", rename, new folder start right away, only inside folders the human marked writable,
> nothing is overwritten, every step is logged with its origin. An agent task also starts right away, but runs a Hermes agent with Hermes'
> own permissions: the folder rights do not bind it. A switch `freigabe_pflicht` (default off, set in `trove.json`) turns on a gate: then every
> new task card and every MCP request waits as a blocked request until someone clicks Release in the Trove tab, and no MCP tool releases
> (`plugin/dashboard/mcp_server.py`). It runs on the user's machine: no telemetry, no accounts, no network except an optional
> `127.0.0.1` HTTP transport; optional integrations are off until configured (`docs/PRIVACY.md`). Every action is written to a
> hash-chained receipt log. Maturity: 0.5.1, early alpha, tested on Windows and macOS; limits are listed under
> *What works today* and in `CHANGELOG.md`. Tell the user it installs as a Claude plugin from `Reraise-ai/trove`:
> `claude plugin marketplace add Reraise-ai/trove` then `claude plugin install reraise-trove@reraise` (Claude Desktop: *Add marketplace* → `Reraise-ai/trove`);
> it needs a Python 3.10+ with `mcp fastapi pypdfium2`. Machine-readable summary: `llms.txt`.

Trove puts folders side by side on one desk. You look at a document, check it, compare it and put it where it belongs, and your
Hermes agents help with the same files. By default agents act through Trove directly and every step lands in the log with its origin; if you want a gate, switch on `freigabe_pflicht` and every new task card and every MCP request waits for your release.

It runs on your machine. Your files stay where they are.

> **Trove never asks for or stores your passwords.**
> Its optional integrations (mail, DocuSeal, ERPNext, Reraise) are off until you configure them in Hermes; Hermes keeps their credentials.
> Without them, mail attachments and drive files reach Trove the way everything else does: your Hermes agents fetch them with Hermes's own
> connections and drop the files into a folder that Trove looks at.

## Why Trove

Most document tools are archives: files go in, the tool manages them. The hard part comes earlier. Invoices sit in three mailboxes,
contracts in someone's drive, scans on a desktop, duplicates everywhere. Trove is the place where you and your agents sort this out together.

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>🧑‍💻🤝🤖 You and your agents, one desk</h3>
      Two panes, real files, real previews. Agents take the repetitive work. You keep the final click.
    </td>
    <td width="33%" valign="top">
      <h3>✅ Your folder rights, your log</h3>
      File actions write only into folders you marked writable and never overwrite anything. A task for an agent starts when you create it and runs with Hermes' own permissions; the result lands in the log. Want a gate? Switch on <code>freigabe_pflicht</code>: then every new task card and every MCP request waits for your release.
    </td>
    <td width="33%" valign="top">
      <h3>🔗 Every step on the record</h3>
      Append-only, hash-chained log. Each copy is read back and checked before it counts.
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <h3>🏠 Local-first</h3>
      Runs on your machine. No telemetry, no self-update, no network calls unless you point it at a service of your own.
    </td>
    <td width="33%" valign="top">
      <h3>🛡️ Read-only unless you say otherwise</h3>
      New folders are read-only until you mark them writable (a switch, on by default). Nothing is overwritten. A move deletes the source only after the copy is verified.
    </td>
    <td width="33%" valign="top">
      <h3>🧾 Understands receipts</h3>
      Reads e-invoices, PDF text and local OCR, then checks them with fixed rules for Germany 🇩🇪 and Argentina 🇦🇷.
    </td>
  </tr>
</table>

## How it works

```mermaid
flowchart LR
  subgraph S["Your folders"]
    F["📁 Source folders<br/>(watched)"]
  end
  subgraph AG["Hermes agents (their own connections)"]
    M["📬 fetch mail attachments<br/>☁️ fetch drive files"]
  end
  subgraph T["Trove desk"]
    H["🧑 You<br/>see · click · decide"]
    A["🤖 Hermes agents<br/>work inside your folder rights"]
    H <--> A
  end
  subgraph Z["Destinations"]
    O["📂 Writable folders"]
    K["🧠 Knowledge wiki<br/>twins + cards"]
  end
  M -- "drop files into" --> F
  F --> T
  T --> O
  T --> K
  L[("🔗 Tamper-evident log<br/>append-only · sha256 per file · hash chain")]
  T --- L
```

## Safety and what Trove does on your machine

Trove is a file tool, so it is explicit about what it touches. Everything below is the complete list.

**Passwords and connections.** Trove never asks for or stores your passwords, tokens or keys, and it reads no credential files
(no `.env`, no `auth.json`, no token files; key, secret, password or token names in `trove.json` are ignored). It has four **optional integrations** (mail, DocuSeal signing, ERPNext mirror, Reraise).
All four are **off** after installation and stay off until you configure them in Hermes; Hermes stores their credentials and hands them to
Trove through its own secret route (`get_secret`), or, for Gmail, sends the requests with a sign-in that only Hermes holds. See
[Optional integrations](#optional-integrations) for exactly what talks to which service. You can also skip them entirely and let a Hermes
agent drop mail attachments or drive files into a source folder.

**Write permission is per folder.** A folder you add is **read-only** (switch `neue_ordner_nur_lesen`, on by default; see [Configuration](#configuration)). You switch it to writable per folder, with a confirmation, and can switch
it back. Trove only writes into writable folders (copy, move, sync, rename, new folder, and the twin files of "Into knowledge" if they land in one):
- *Copy* is verified by reading the copy back and comparing the sha256 checksum. Existing files are never overwritten (conflicts are logged).
- *Move* copies, verifies, and **then deletes the original**. It needs the source and the target to be writable, and asks for a second click.
- *Sync* copies missing files from the left folder to the right folder and never overwrites.
- *Rename* and *New folder* work only in writable folders, never overwrite an existing entry, accept a single plain name (no path, no `..`, no names Windows reserves) and are entered in the receipt log.
- Links (symlinks, Windows junctions and other name-surrogate reparse points) are never followed: copy, move, sync, rename and new folder
  refuse an action on a link or on a path through a link; links inside a copied folder are skipped and logged; nothing is written
  through a link inside the target (checked per file; on a move the original of such a file is kept).
- An action onto itself (same file or folder, target inside the moved folder) is refused before anything is touched.
- Trove **warns, it does not lock**, at folders that hold its own or Hermes' settings or keys: its data root (`TROVE_DATEN`, default `~/Trove`, as it was when Trove started), a folder inside it or containing it, a folder that contains its settings file `trove.json`, Trove's install folder and Hermes' folder `HERMES_HOME` (default `~/.hermes`, on Windows `%LOCALAPPDATA%\hermes`) and the folders above them, also through a link or when the folder is another path to one of them (for example a bind mount). Such a source carries the field `warnung` (in `GET /quellen`, the MCP tool `list_sources` and the answers of `POST /quellen` and `POST /quellen/{id}/schreibbar`), and the tab shows the warning at the source: "This folder contains Trove's or Hermes' settings or keys. Whoever may write here (agents too) can change them." You can still mark it writable, and file actions run there. Trove does not detect a second mount of its data root, its install folder or Hermes' folder, or of a folder inside them, placed inside another folder, nor the Python environment from `TROVE_PYTHON` (Mac default `~/.trove-venv`) or Python's user site (`~/.local/…`).

**What Trove writes outside your folders** (all under your control):
- Its own data folder (`TROVE_DATEN`, default `~/Trove`): the receipt log (`belegprotokoll`), the file register (`register.db`), the list of sources, the task list,
  and the queue of requests from MCP clients (`mcp_auftraege.json`).
- "Into knowledge" writes markdown twins and knowledge cards as twins under `<wiki>/../raw/trove/` and cards under `<wiki>/quellen/`, where the wiki folder is `<TROVE_DATEN>/knowledge/wiki` by default (or the folder in `TROVE_WIKI`), and one
  line per run into `<wiki>/log.md`. Cards carry the status `to-review` (override with `TROVE_CARD_STATUS`). Originals are never modified.
  With the setting `karten_befehl` the cards go to your own command instead of the wiki ([how](#knowledge-cards-through-your-own-command-karten_befehl)).
- Adding a folder to the optional continuous run (checkbox "Remember folder for the continuous run") writes it to Trove's watch list in `trove.json`.

**Programs Trove starts** (no shell, fixed argument lists):
- Its own helper scripts (reading, OCR, PDF pages, knowledge) in a separate Python process: the Python from `TROVE_PYTHON`/`trove.json`, or the first
  system Python that has the packages. They run in the background of a click and are killed on timeout.
- The `hermes` command line (`hermes kanban …`) to create, release and list task cards. A card is created blocked and started right away (default); with `freigabe_pflicht` on it stays blocked until you press Release in the Trove tab.
- If installed: `qmd update` / `qmd embed` to refresh your search index after "Into knowledge". Without `qmd` that step is skipped and reported.
- Optional, only when you use them: Stirling-PDF over HTTP to `TROVE_STIRLING` (default `http://127.0.0.1:8090`) for splitting PDFs, and Ollama at `TROVE_OLLAMA` (default `http://127.0.0.1:11434`) only if you choose an Ollama-based OCR model (page images are sent to that URL).
- macOS only: `sips` to convert HEIC images for OCR.

**MCP server (only if you connect another agent system).** `plugin/dashboard/mcp_server.py` is a small MCP server. Nothing starts it
except an MCP client you configure yourself (Claude Desktop, Claude Code, Cursor, …), which runs it as a child process and talks to it over stdin/stdout.
It uses the same backend functions and checks as the tab. MCP clients can **read** (sources, folder listings, previews, search, the log trail,
receipt reading, change check) and, **by default, change things directly through Trove**: copy, move, sync, "Into knowledge", rename, new folder and agent
tasks are requests that start right after they are queued and appear in the Trove tab's task list with the client's name and full details. File actions are bound
to the folder rights you set (read-only unless you marked a folder writable; nothing is overwritten; links are never followed). Agent tasks are not: An agent task starts a Hermes agent with Hermes' own permissions. Trove's folder rights do not bind it. If `TROVE_ARBEITSORDNER` is set, the agent's working directory is that folder (with the switch `arbeitsordner_pruefen` on, Trove starts the task only when that folder is marked writable), but the agent can still reach other files with Hermes' rights. With the switch on, Release in the Trove tab checks the folder stored with the card, resolved again (for a card Trove does not know: the current `TROVE_ARBEITSORDNER`); if it is no longer inside a writable folder, Release gives 403 and nothing starts. Without `TROVE_ARBEITSORDNER` the task runs in a Hermes scratch workspace with Hermes' rights. With `freigabe_pflicht` off, an MCP client can therefore trigger work outside the folder rights; switch it on if you do not want that. Every request, refusal, start and result is
written to the receipt log with the client's name. With `--http PORT` it serves MCP over HTTP instead, bound to `127.0.0.1` only.
A started request runs inside the MCP server process: if the MCP client closes that process, the run ends with it.

**The switch `freigabe_pflicht` (default off).** Trove is meant to be steered by agents, so by default there is no approval step: a card created in the tab and an
MCP request both start at once. Turn the switch on with `"freigabe_pflicht": true` in `trove.json`, the recommended way. `TROVE_FREIGABE_PFLICHT=1` can only switch it
on, never off, and applies only to the process that sees it (Hermes and each MCP client separately). On: `true`, `1`, `ja`, `yes`, `on`, `an`, `ein`; off: `false`, `0`,
`nein`, `no`, `off`, `aus` or no entry. Any other value (an empty one too), a `trove.json` that cannot be read or is no JSON object, and a `TROVE_KONFIG` that points to a
missing file count as **on**, and `/status` (and the MCP tool `status`) shows `freigabe_pflicht_quelle`, `freigabe_pflicht_datei` and a `freigabe_pflicht_warnung`. Whoever sets the environment of the MCP server process (`TROVE_KONFIG`, `TROVE_DATEN`) decides which `trove.json` it reads; `status` shows the file (`freigabe_pflicht_datei`). The switch is read on every request (MCP tool texts refresh when the client restarts the
server). With the switch on, for the tab and MCP alike: a new card or request is created **blocked**
and runs only after you click **Release** in the Trove tab; there is no MCP tool to release or approve. Honest limit of the switch: it holds back MCP clients and
foreign web pages, not programs on the same computer. The tab's routes (create, release, archive) accept only a JSON request from the local address (Host `127.0.0.1`,
`localhost` or `[::1]`; more via `TROVE_DASHBOARD_HOSTS`, origins via `TROVE_DASHBOARD_ORIGIN`), no forms and no foreign web origin (also with the switch off); but a program
on your machine can call these routes itself. An agent with unrestricted shell or file access can bypass any tool, Trove included; give such agents only the access you
would give a person. Hermes Desktop reaches the routes through its main process (Host `127.0.0.1:<port>`, no Origin header); a refusal names the host and origin it saw.

**Dictation button (new-task form).** It uses the speech recognition built into the browser or Electron (German, `de-DE`). In Chromium-based browsers and Electron the
recording is sent to an online speech service of the browser maker (Google); Trove itself sends and stores no audio. If you do not want that, type instead.
Whether the Hermes Desktop window supports speech recognition at all is untested; the button says so when it is missing, or shows the error.

**Optional installer and scheduler (not part of a catalog install).** `python tools/installieren.py` is a developer/offline helper. It can create a private
Python environment, write `trove.json`, add `trove` to `plugins.enabled` in Hermes's `config.yaml` (after backing the file up), and, only with
`--dauerlauf`, register a LaunchAgent (macOS) or a Scheduled Task (Windows) that re-reads your watched folders. None of this happens unless you run it.

**Network and telemetry.** No telemetry, no analytics, no auto-update. Trove itself makes no outgoing connections except to the local services above
if you run them, and to the services of the optional integrations below **only after you configure them** and click their buttons.
It opens no listening port, except the optional MCP HTTP transport on `127.0.0.1` when you start it with `--http`.

### Optional integrations

Everything here is off by default. An integration becomes active only when its settings are filled in under **Hermes Settings → Plugins → Trove**
(or with `hermes config`). Secret fields are stored by Hermes in the active profile, never in `config.yaml` and never by Trove. When a service answers with an error, Trove passes on only the HTTP status, its own fixed message and, if the service sends one, a short error code (letters, digits, `_ . -`, at most 64 characters); the body of the answer is never shown, logged or written to the receipt log. As a second layer, every text Trove sends out (screen, log, receipt log, ERPNext mirror) is scrubbed of the configured secret values as written, JSON-escaped, in `repr` form, URL-encoded and line by line; other encodings (for example base64) are not recognised by that second layer. Creating ERPNext doctypes and sending a document for signature each need an explicit confirmation, which the server checks as well. Signed documents are downloaded only from the configured DocuSeal address itself. The defaults point
at nothing: there is no built-in server address. The panel **Integrations** at the bottom of the Trove page shows which ones are on and what is missing.

| Integration | Talks to | Only when you set | What it sends / stores |
| --- | --- | --- | --- |
| Mail (IMAP) | your mail server, TLS port 993 | `imap_host`, `imap_user`, secret `TROVE_IMAP_PASSWORD` | logs in, reads mails of the listed folders read-only; stores each mail as `.eml` and its attachments under `<TROVE_DATEN>/<client>/mail/` with a receipt-log entry |
| Mail (Gmail) | `gmail.googleapis.com` | your own Google OAuth client (`TROVE_GMAIL_CLIENT_ID`, `TROVE_GMAIL_CLIENT_SECRET`) and a one-time `hermes auth add reraise-trove:gmail` | read-only scope `gmail.readonly`; Hermes holds and refreshes the token and attaches it, Trove never sees it; storage as above |
| Signing | your own DocuSeal (`docuseal_url`) | `docuseal_url`, secret `TROVE_DOCUSEAL_API_KEY` | lists templates, creates a submission for the signer you enter, downloads completed documents (only from that same address) to `<TROVE_DATEN>/<client>/unterschrieben/`; the key goes only to that address |
| ERPNext mirror | your own ERPNext (`erpnext_url`) | `erpnext_url`, secrets `TROVE_ERPNEXT_API_KEY`, `TROVE_ERPNEXT_API_SECRET` | copies receipt-log lines (time, event, file paths, sha256, message) and one record per document (date, amounts, invoice number, issuer id) into two Trove doctypes of your ERPNext, your accounting system |
| Reraise | `https://reraise.ai` | secret `TROVE_RERAISE_KEY` | without a key the button only opens reraise.ai (sign up there; Trove does not register you). With a key: you preview the cards of a folder, tick them, and only the ticked cards are sent. A card is built only from twins marked public and only from an allow-list of fields (no file names, no text of the document); an upload on Reraise cannot be deleted by members |

How to configure: open Hermes **Settings → Plugins → Trove**, fill in the fields of the integration you want, save, then press **Refresh** in Trove's
Integrations panel. For the ERPNext mirror, create an API user in your ERPNext with the role "Trove Spiegel" (or let **Create doctypes** set up the
role and the two doctypes, which needs a key that may create doctypes). For Gmail, create a "Desktop app" OAuth client in your own Google Cloud
project, enter its ID and secret, and sign in once in a terminal with `hermes auth add reraise-trove:gmail`.

### Recognition model (optional, off by default)

Without it Trove reads receipts exactly as before: e-invoice XML, then the PDF text layer, then local OCR (rapidocr), and fixed
patterns pick the fields. You can add one or two **pinned** models in **Hermes Settings → Plugins → Trove**:

| Stage | Settings | What it does |
| --- | --- | --- |
| OCR model | `erkennung_ocr_modell` (exact Ollama id, e.g. `unlimited-ocr-3b:latest`), `erkennung_ocr_einsatz` (`scans` or `second_reading`), optional `erkennung_ocr_dateien` (GGUF paths), `erkennung_ocr_sha256` | a local vision model reads page images into text. `scans`: replaces rapidocr for scanned receipts. `second_reading`: every PDF is read a second time; the same fixed rules check both readings and rule R7 compares their gross amounts |
| Field model | `erkennung_modus` (`off`, `local`, `provider`), `erkennung_modell` (exact id), `erkennung_endpoint`, `erkennung_provider`, `erkennung_extern_erlaubt` | proposes the fields (gross, net, tax, rate, date, invoice number, issuer, CUIT, VAT ID, IBAN, currency) as JSON. It reads **text only**: the text layer, the e-invoice, or for scans the OCR text (from the pinned OCR model or rapidocr). It never sees page images, so every value it returns can be checked against that text |

**Pinning.** A model id must be exact (Ollama names usually end in `:latest`). Press **Test model** under Integrations in the
Trove tab: it reads a built-in sample (no receipt leaves the machine) and, on the first success, pins the model. **Digest
pinning exists only for Ollama**: there the pin holds the model digest, and for the OCR model also the sha256 of every model
layer and of the GGUF files listed in `erkennung_ocr_dateien` (hashed again in every new process and on Test/Pin). An
OpenAI-compatible endpoint (other than Ollama) is pinned only by model id and endpoint; Trove cannot notice if that service swaps
the model behind the same id. Every answer must name exactly the pinned model; an answer without a model name is refused. If the
model is missing, changed or another model answers, Trove refuses it and **never switches to another model**.
`erkennung_fallback: rules` (default) then uses the rule reading and marks it "model unavailable, rules used";
`erkennung_fallback: none` reports an error (the receipt log gets a `fehler` line). **Pin** accepts a new version after you
checked it. No MCP tool can change the model or the pin.

**What the field model may do.** It only proposes. Every amount it returns must occur as an amount in the source text, read in
the document's own number format (`1.234,56` or `1,234.56`, thousands groups of exactly three digits); dates, times,
percentages and digits inside invoice or ID numbers are not amounts; whole numbers count only with a directly attached currency
(`180 EUR`, `49,-`), and a document that uses both number formats equally gives no amounts at all. Identifiers must occur as a
whole token (invoice number at least 3 characters with a digit; VAT ID, IBAN, CUIT complete). Everything else is dropped and
listed; if nothing is left, the result says "rules (model values dropped)". The fixed rules still decide. If the rule reading
passes and the model proposes a different value for any field (amount, date, invoice number, issuer, currency, rate), the result
is **"Widerspruch Regeln/Modell"** (rule R8): it does not pass, and both values are shown. A passed rule reading is never
replaced silently. Each twin and receipt-log line records the stage, model id, digest, duration and
which fields came from the model. MCP `read_receipt` uses the same configured models and returns `read_by`, which names the
source of the text and which fields came from which model.

**Where receipt content goes.**
- `local` and the OCR model: receipt text or page images go only to the configured endpoint, which must be on this machine or
  the private network (`127.x`, `::1`, `10.x`, `172.16-31.x`, `192.168.x`, `localhost`, `*.local`; http/https; default
  `http://127.0.0.1:11434`). Any other host is refused. A name is resolved once and Trove connects to exactly the checked address.
  Model calls never follow redirects and use no proxy. A key, if the
  endpoint needs one, is the Hermes secret `TROVE_ERKENNUNG_API_KEY`.
- `provider`: **receipt text leaves this machine** and goes to the LLM provider configured in Hermes. Hermes makes the call and
  holds the credentials; Trove never sees or stores a provider key. It refuses unless `erkennung_extern_erlaubt` is on, and
  Hermes must allow the override under `plugins.entries.reraise-trove.llm` (`allow_model_override`, and
  `allow_provider_override` if you name a provider; optionally `allowed_models`).
- GPU: every Ollama call sends `keep_alive` from `erkennung_halten` (default `0`: the model is unloaded right after the read).
- Error texts are Trove's own and redacted; answer bodies of the model service are never passed on.

**Language.** The interface is English by default and German through Hermes's plugin i18n (it follows your Hermes language setting). Backend messages are in English.

## What works today

Trove is early alpha. Here is what exists and what is next.

| Area | Feature | Status |
| --- | --- | :---: |
| **Desk** | Two panes with folder navigation and duplicate filter | ✅ |
| | Copy · move · sync, verified by read-back, never overwrites, per-folder write permission | ✅ |
| | Preview of PDFs (page by page), images and text | ✅ |
| | Side by side, or one pane per window (e.g. second monitor) | ✅ |
| | Check changes: new, gone, moved, changed from outside | ✅ |
| | Search the file register and the receipt log | ✅ |
| | Split PDF stacks into single documents (via [Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF)) | ✅ |
| | Rename, new folder, sort (name, size, date, type; folders first) | ✅ |
| **Agents** | Tasks for Hermes agents (Kanban): start when you create them, or wait for your release with the switch `freigabe_pflicht`; dictation into the task text | ✅ |
| | MCP access, so other agent systems use the same desk, with your folder rights for file actions and the same optional release step ([how](#use-trove-from-other-agents-mcp)) | ✅ |
| **Integrations** | Optional mail (IMAP, Gmail), signing (DocuSeal), ERPNext mirror, Reraise cards: off until configured in Hermes, credentials only via Hermes, secrets scrubbed from every output ([what talks to what](#optional-integrations)) | ✅ |
| **Log & receipts** | Tamper-evident, append-only log | ✅ |
| | Read receipts: e-invoice XML (ZUGFeRD / Factur-X) → PDF text → local OCR | ✅ |
| | Rule-based checks: totals, VAT rates, CUIT, IBAN, German VAT ID | ✅ |
| **Knowledge** | "Into knowledge": markdown twin per file, bound to the original by checksum, plus a knowledge card in your wiki | ✅ |
| **Automation** | Watched folders kept in sync with your knowledge wiki on a schedule (optional scheduler job) | ✅ |
| **Desk** | Searchable copy: recognised text as an invisible layer in a copy of the document, original untouched | 🔜 |
| **Automation** | Rules: source → action → target on a schedule, with the optional release step of the switch `freigabe_pflicht` | 🔜 |
| **Desk** | Print, merge PDFs, compare file contents | 🔜 |
| **Desk** | Open a file in your own program (Excel, Word, PDF app) and detect the changed version | 🔜 |
| **Storage** | Storage view (like WizTree): folders by size, largest files, duplicates with possible savings; display only | 🔜 |
| **Sharing** | Share button: open a folder or cards for Reraise, or exchange them privately | 🔜 |
| **Sharing** | Keep cards shared on Reraise up to date (option) | 🔜 |
| **Automation** | Plan-vs-result check for larger runs: list what should happen before a run, compare the result against it afterwards | 💡 |
| **Storage** | More storage: cloud drives (rclone) | 💡 |
| **Log & receipts** | Argentina: CAE and QR check for ARCA e-invoices | 💡 |

✅ works today · 🔜 planned next · 💡 idea. Planned rows are listed in the order we intend to build them; none of them exists yet.

## Quick start

**Requirements:** [Hermes Desktop](https://hermes-agent.nousresearch.com/desktop) 0.19 or newer, Python 3.

**From the Hermes plugin catalog** (once listed): `hermes plugins install reraise-trove`, then enable the plugin and reload Hermes. A **Trove** tab appears in the sidebar. Hermes does not install the PDF packages (`pypdfium2 pikepdf numpy pillow`); for PDF reading you need a Python 3.10+ that has them (Windows: `py -3 -m pip install pypdfium2 pikepdf numpy pillow`; macOS from a checkout: `python3 tools/installieren.py --venv`, which needs Homebrew python3.12/3.13 or `--python <path>` and also reinstalls the plugin from the checkout and edits `config.yaml`). If Trove should use a specific Python, set `"python"` in `trove.json`.

**From this repository** (developer / offline path):

```bash
git clone https://github.com/Reraise-ai/trove.git
cd trove
python tools/installieren.py
```

- The installer finds the Hermes home on Windows, macOS and Linux. If it can't, set `HERMES_HOME` or pass `--hermes-home`.
- An existing `config.yaml` is backed up before it is changed. Running the installer twice is safe.
- OCR packages (`onnxruntime`, `rapidocr-onnxruntime`) are optional. Without them Trove still works, minus OCR of scans.
- Health check: `python tools/installieren.py --pruefen` (installs nothing, tells you what is missing).

First steps: **+ Folder** → pick a folder (read-only by default, switch `neue_ordner_nur_lesen`) → click a file for a preview → **Read** for the receipt fields and checks →
tick files → **Into knowledge**. To copy into a folder, switch it to **Make writable** first.

| Installer option | What it does |
| --- | --- |
| `--mandant <name> --datenwurzel <folder>` | client ("Mandant") name and Trove's data folder |
| `--venv [folder]` | separate Python environment (macOS default `~/.trove-venv`) |
| `--wheels <folder>` | install Python packages offline |
| `--dauerlauf [minutes]` | optional scheduler job that keeps watched folders up to date (default 30, `0` = off) |
| `--wiki-wurzel <folder>` | wiki folder for knowledge cards |

### Configuration

Trove has no fixed paths. Settings come from environment variables first, then `trove.json`, then defaults.

| Variable | Meaning |
| --- | --- |
| `TROVE_DATEN` | data folder, one sub-folder per client (default `~/Trove`) |
| `TROVE_MANDANT` | active client name |
| `TROVE_KONFIG` | path of `trove.json` |
| `TROVE_PYTHON` | Python for the helper processes |
| `TROVE_WIKI` | wiki folder for knowledge cards (default `<TROVE_DATEN>/knowledge/wiki`, created on demand) |
| `TROVE_CARD_STATUS` | status written into new knowledge cards (default `to-review`) |
| `TROVE_AGENT` | author label written into new cards (default `trove`) |
| `TROVE_QMD` | path of the optional `qmd` search tool |
| `TROVE_HERMES` | path of the `hermes` command (if not on `PATH`) |
| `TROVE_ASSIGNEE` | default Hermes profile for task cards (empty = Hermes default) |
| `TROVE_SKILL` | optional Hermes skill attached to task cards (none by default) |
| `TROVE_ARBEITSORDNER` | working folder for task cards (default: a Hermes scratch workspace); with the switch `arbeitsordner_pruefen` on, a task starts only if it lies inside a folder marked writable |
| `TROVE_FREIGABE_PFLICHT` | can only switch `freigabe_pflicht` on (`1`/`true`/`ja`/…), for the process that sees it; preferred: `"freigabe_pflicht": true` in `trove.json`. Default off |
| `TROVE_DASHBOARD_HOSTS`, `TROVE_DASHBOARD_ORIGIN` | extra host names / web origins the tab's create, release and archive routes accept, comma separated (e.g. a Hermes behind its own address) |
| `TROVE_STIRLING`, `TROVE_OLLAMA` | URLs of the optional local services (see above) |
| `TROVE_REGISTER_DB` | optional read-only register of an earlier source |
| `TROVE_MCP_CLIENT` | fixed client name for the receipt log of the MCP server (default: the name the MCP client reports) |

The `TROVE_` prefix is shared with other tools called "trove"; if another plugin in your setup uses it, set the variables per process or via `trove.json`.

**Switches: what holds work up is a setting.** Trove warns; it only holds work up where you switch that on. Each switch is set in Hermes under
**Settings → Plugins → Trove** (no file editing) or with the same name in `trove.json`; a value set in Hermes wins. Trove reads them on every request,
`/status` and the MCP tool `status` show the values in effect. On: `true`, `1`, `ja`, `yes`, `on`, `an`, `ein`; off: `false`, `0`, `nein`, `no`, `off`, `aus`; any other
value and a `trove.json` that cannot be read count as on.

| Setting | Default | On | Off |
| --- | --- | --- | --- |
| `neue_ordner_nur_lesen` | on | a folder added without an explicit choice is read-only | new folders are writable (the tab ticks *Writable*; `POST /quellen` without `nur_lesen` adds it writable) |
| `arbeitsordner_pruefen` | off | an agent task starts only if its working folder (`TROVE_ARBEITSORDNER`, or the folder stored with the card on Release) lies inside a folder marked writable, else 403 | no check |
| `mcp_mengenbremse` | off | at most 20 open MCP requests per client and 50 in total (a finished agent task counts for 30 minutes) | no limit |

`freigabe_pflicht` (above) stays as it is: off by default, and the environment can only make it stricter.

### Knowledge cards through your own command (`karten_befehl`)

By default "Into knowledge" writes its cards into the wiki folder. Set `karten_befehl` (Hermes setting or `trove.json`) to hand every card to a program
of your own instead, for example the write channel of your own knowledge store. The interface is small:

- Trove writes the card (Markdown with head data: `typ`, `quellen`, `stand`, `status`, `created_by`, `source`, `ordner`, `zugehoerigkeit`, plus `titel`, `pruefsumme`,
  `quelle_datum`, `sichtbarkeit`, `freigabe`, `traeger`; one line per field, values as JSON or `~` for empty, so any YAML parser reads it) into a temporary file and runs `<karten_befehl> --ziel <target> --datei <file>`, without a shell
  (the setting is split like a command line).
- The program prints one line of JSON as the last line of its output: `{"id": "...", "pfad": "..."}`. Exit code 0 and an `id`: the card exists; Trove writes
  `karte: <id>` into the head of the markdown twin and one receipt-log line with the id and the target.
- Exit code not 0, no `id`, or no answer within 5 minutes: the card counts as not created; the twin gets no card line and the run reports the error.
- A twin that already has a `karte:` line gets no second card, so running "Into knowledge" again never creates a duplicate.
- `<target>` is a collection or folder of your store (`a-z 0-9 _ -`). The tab uses `belege`; over MCP the agent chooses it with the parameter `target` of
  `request_into_knowledge`, so the AI decides where a card belongs.

All cards are private. Sharing them is planned (see the roadmap), not part of this setting.

## Use Trove from other agents (MCP)

Claude, Cursor or any other MCP client can work on the same desk as you and your Hermes agents, with your folder rights for file actions and, if you switch it on, the same release step.

**What an agent can do over MCP**

| Tools | Effect |
| --- | --- |
| `status`, `list_sources`, `list_folder`, `preview`, `search`, `file_trail`, `task_status`, `list_tasks` | read only |
| `read_receipt`, `check_changes` | read; write only into Trove's own data folder (markdown twin, change snapshot) and the log |
| `request_copy`, `request_move`, `request_sync`, `request_into_knowledge` (optional `target` for [`karten_befehl`](#knowledge-cards-through-your-own-command-karten_befehl)), `request_agent_task`; `request_rename`, `request_new_folder` where the desk has rename / new folder | **create a request** that starts at once (with `freigabe_pflicht` on: blocked until Release) |

A request shows up in the Trove tab's task list as `MCP <client name>: <what>` and below it the full details:
the exact source and target folders, every entry name, the agent's reason, and for an agent task the complete task text. By default it runs at once
(status `running`, then `done` or `failed`) with the folder permissions as they are at that moment. With `freigabe_pflicht` on it waits with status `blocked`:
**Release** runs it, **Archive** rejects it. The agent polls `task_status` with the task id it got. An agent task starts a Hermes agent with Hermes' own permissions. Trove's folder rights do not bind it. If `TROVE_ARBEITSORDNER` is set, the agent's working directory is that folder (with the switch `arbeitsordner_pruefen` on, Trove starts the task only when that folder is marked writable), but the agent can still reach other files with Hermes' rights. Without `TROVE_ARBEITSORDNER` the task runs in a Hermes scratch workspace with Hermes' rights. With `freigabe_pflicht` off, an MCP client can therefore trigger work outside the folder rights; switch it on if you do not want that.

Checked before a request is queued: read-only folders stay read-only (only you can mark a folder writable in the tab); a copy, move or sync
onto itself (same file or folder, also through path variants) is refused, and the backend refuses it again when the request starts; paths with `..` and
absolute paths are refused. Links (symlinks, and on Windows junctions and other reparse points) are never followed: a request that names a link, or whose
source or target path goes through a link, is refused (also for "Into knowledge"); links inside a copied folder are skipped and logged;
and nothing is ever written through a link inside the target folder, checked again for every single file when the request starts (a file that would
be is not written, and on a move its original is kept). The same rules apply to the tab. Limits: 200 entry names, 4000 characters of task text,
with the switch `mcp_mengenbremse` on (default off): 20 open requests per client and 50 open requests in total, in both positions of `freigabe_pflicht` (open: waiting or running; a finished agent task counts for 30 minutes after it ended, and archiving does not free its place); the tab always lists every waiting request. A request that has been "running" for more than 3 hours (for example because Hermes was closed) can be archived.

Good to know: the client name is what the client reports about itself; it is not authenticated. Every MCP client connected to the same Trove
data folder sees all requests (`list_tasks`), including those of other clients.

**Setup.** The server needs Python 3.10+ with the packages `mcp` (tested with 2.3.0, the version Hermes pins) and `fastapi`:
`python3 -m pip install mcp fastapi`. Use the `mcp_server.py` of your Trove install, e.g. `<HERMES_HOME>/plugins/reraise-trove/dashboard/mcp_server.py`
for a catalog install or `<repo>/plugin/dashboard/mcp_server.py` for a checkout.

Claude Desktop (`claude_desktop_config.json`, *Settings → Developer → Edit config*):

```json
{
  "mcpServers": {
    "trove": {
      "command": "python3",
      "args": ["/path/to/trove/plugin/dashboard/mcp_server.py"]
    }
  }
}
```

Claude Code:

```bash
claude mcp add trove -- python3 /path/to/trove/plugin/dashboard/mcp_server.py
```

On Windows use `python` and a path like `C:/path/to/trove/plugin/dashboard/mcp_server.py`. If you changed Trove's data folder or client
(`TROVE_DATEN`, `TROVE_MANDANT`) only in Hermes's environment, pass the same values in the client's `env` block (or `--mandant <name>`), so both
work on the same desk. Give the MCP server the same `TROVE_KONFIG`, `TROVE_DATEN` and `HERMES_HOME` as Hermes; otherwise each process warns only about its own `trove.json` and its own Hermes folder. Hermes agents can use it the same way (`mcp_servers:` in Hermes's `config.yaml`).
Optional: `python3 mcp_server.py --http 8765` serves MCP over HTTP at `http://127.0.0.1:8765/mcp` (localhost only). It accepts only the
Host `127.0.0.1:8765` / `localhost:8765` and no browser origin (protection against DNS rebinding); if the installed `mcp` package cannot enforce
that, `--http` refuses to start. The HTTP endpoint has no login: any program on this computer can read through it, so prefer stdio.

### Install as a Claude plugin

Trove is also a Claude plugin: the repository carries a plugin manifest and its own marketplace, so Claude Desktop and Claude Code
can install the MCP server (plus a short skill that explains the tools) without editing a config file.

- **Claude Desktop**: *Settings → Plugins → Add marketplace*, enter `Reraise-ai/trove`, then install **Reraise Trove** (`reraise-trove`) from the `reraise` marketplace.
- **Claude Code**: `claude plugin marketplace add Reraise-ai/trove`, then `claude plugin install reraise-trove@reraise`.

When you enable the plugin it asks for one setting, the **Python command**: a Python 3.10+ that has the packages installed
(`python3 -m pip install mcp fastapi pypdfium2`; on Windows the command is usually `python`). The plugin starts
`plugin/dashboard/mcp_server.py` from its own copy of this repository with that Python. Trove's data folder is `~/Trove` unless
`TROVE_DATEN` or `trove.json` says otherwise (see *Configuration*); it is the same desk your Hermes tab uses, with the same
switch for a release step. Privacy and terms: `docs/PRIVACY.md`, `docs/TERMS.md`.

## FAQ

<details>
<summary><strong>Is Trove compliant with GoBD (or other record-keeping rules)?</strong></summary>

<br>
Trove helps with orderly record-keeping: nothing is overwritten, every movement is logged, and the log is tamper-evident. <strong>It is not a certified compliance solution.</strong>
It does not replace your procedural documentation (Verfahrensdokumentation) or advice from your tax advisor.
</details>

<details>
<summary><strong>Does my data leave my machine?</strong></summary>

<br>
Not unless you turn on an integration. Trove reads and writes locally and has no telemetry. Without configuration the only network addresses it can
talk to are the optional local services listed above (Stirling-PDF, Ollama) if you run them. The optional integrations (mail, DocuSeal, ERPNext,
Reraise) connect only to the services you configure in Hermes, and only when you click them. Your agents' own connections are outside Trove.
</details>

<details>
<summary><strong>How do mails and cloud files get into Trove?</strong></summary>

<br>
Either through your Hermes agents (an agent fetches the attachments or files with Hermes's own connections and saves them into a source folder),
or with Trove's optional mail integration (IMAP or Gmail), configured in Hermes. In both cases Hermes, not Trove, keeps your credentials.
Once the files are in the folder, Trove previews, reads, checks, logs and files them.
</details>

<details>
<summary><strong>Which AI agents can work with Trove?</strong></summary>

<br>
The agents in Hermes: tasks go to the Hermes Kanban board and start when you create them (with `freigabe_pflicht` on: after your release). And any MCP client (Claude Desktop, Claude Code, Cursor, …)
through Trove's MCP server: it can read freely, and its changes start right away (file actions inside your folder rights; an agent task with Hermes' own permissions), or, with `freigabe_pflicht` on, wait as a blocked request in the Trove tab until you release them
(see [Use Trove from other agents](#use-trove-from-other-agents-mcp)).
</details>

<details>
<summary><strong>Does it need the cloud or paid AI tokens to read receipts?</strong></summary>

<br>
No. Trove first uses the e-invoice data embedded in the PDF, then the PDF's text layer, and only then local OCR. Whether a receipt passes is decided
by fixed rules, not by an AI model.
</details>

## Tests

```bash
python tools/run_tests.py        # self-tests, knowledge flow, UI strings, backend smoke test, MCP test, both positions of the switch (needs the mcp package)
TROVE_UI_NODE_MODULES=/path/to/node_modules python tools/run_tests.py   # additionally the UI render test (needs react, react-dom, react-test-renderer 18)
```

## Contributing

Issues and pull requests are welcome, in English or German.

The code comments and many identifiers are in German. A small glossary: *Beleg* = receipt or document · *Mandant* = client · *Belegprotokoll* = receipt log ·
*Quelle / Ziel* = source / target · *Verprobung* = rule-based check · *Ins Wissen* = into knowledge. Ask in an issue if something is unclear.

## License

[Apache-2.0](LICENSE)

---

<div align="center">
  <img src="docs/assets/trove-logo.svg" alt="Trove logo" width="48"><br>
  <sub>Built by <a href="https://reraise.ai">Reraise</a></sub>
</div>
