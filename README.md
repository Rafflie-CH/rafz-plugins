<div align="center">

<img src="https://files.catbox.moe/leo634.jpg" alt="Rafz Plugins Logo" width="120" height="120" style="border-radius:50%" />

# Rafz Plugins

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=0088CC&center=true&vCenter=true&width=600&lines=Plugin+repository+for+ExteraGram+%2F+AyuGram;Limit+Checker+%7C+Tools+%7C+More+coming+soon)](https://github.com/Rafflie-CH/rafz-plugins)

![GitHub repo size](https://img.shields.io/github/repo-size/Rafflie-CH/rafz-plugins?style=flat-square)
![GitHub last commit](https://img.shields.io/github/last-commit/Rafflie-CH/rafz-plugins?style=flat-square)
![Plugins](https://img.shields.io/badge/plugins-1-blue?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)

**Personal plugin repository for ExteraGram / AyuGram.**  
One repo, many plugins. Drop in, install, and go.

</div>

---

## ✨ Plugins

| Plugin | Version | Description |
|---|---|---|
| **Rafz Limit Checker** | `1.0.22` | Detect Telegram account limits (spam / abuse / freeze) + full log + AI appeal prompt to `@SpamBot` / `abuse@telegram.org`. |

> More plugins will be added over time. Stay tuned.

---

## 📦 Installation

### Via ExteraGram / AyuGram (recommended)

1. Open **Settings → Plugins → Repositories**.
2. Add this repository URL:
   ```
   https://raw.githubusercontent.com/Rafflie-CH/rafz-plugins/main/extera-plugins.json
   ```
3. Refresh the plugin list and install **Rafz Limit Checker**.
4. Enable the plugin.

### Manual install

Download the latest `.plugin` file from the [`plugins/`](plugins/) folder and install it via **Settings → Plugins → Install from file**.

> **Note:** Manual installs from a file/URL may show an "Unknown source" warning. This is normal for sideloaded plugins and does not mean the plugin is dangerous. The plugin contains no critical or dangerous operations.

---

## 🚀 Rafz Limit Checker — Quick Start

1. Send a test message to a non-contact to trigger a limit error.
2. Open the chat action menu → **Rafz Limit Checker** (or use `.rafzlc`).
3. Read the dialog: **Tutup / Salin Log / Salin Prompt AI**.
4. Paste the copied prompt into any AI to generate your appeal text.
5. Send the appeal to `@SpamBot` (or email `abuse@telegram.org` for abuse limits).

### Commands

| Command | Action |
|---|---|
| `.rafzlc` | Open full dialog |
| `.rafzlc prompt` / `.rafzlc p` | Copy AI prompt to clipboard |
| `.rafzlc detail` / `.rafzlc d` | Copy full log to clipboard |
| `.rafzlc update` / `.rafzlc u` | Check for plugin updates |

---

## 🔧 Features

- 📋 Full account log (identity, device, session, extra fields).
- 🧠 AI prompt generator with account evidence (no invented facts).
- 🧊 Auto-detect frozen / deactivated accounts → unfreeze appeal text.
- 📧 Limit-abuse appeal: subject + body for email to `abuse@telegram.org`.
- 🔁 2 backup appeal texts, each in English and Russian.
- 🔄 Built-in update checker with loading dialog.
- 🆕 Fresh log on every check (no stale accumulation).

---

## ❓ FAQ

**Q: Why "Unknown source" warning?**  
A: Plugins installed manually from a file or Git URL are not signed by the official store. This is expected and harmless. Use the repository method above to avoid the warning where supported.

**Q: Log keeps growing?**  
A: Each "cek limit" click now resets the capture buffers, so you always get a fresh log.

**Q: Which account is captured?**  
A: The plugin filters captured data by the active account when you run a check, so logs from one account won't leak into another.

---

## 📜 License

MIT — do whatever you want, just keep the credit.

<div align="center">

Made with ❤️ by [@rafzbotz](https://github.com/Rafflie-CH)

</div>