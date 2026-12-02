
# 🚀 FetchX

**A minimal, dependency-free system information tool for Linux.**

---

## 📖 What is fetchx?

**fetchx** is a fast, no-nonsense system information fetcher for people who value clarity over clutter.

Most fetch tools started simple—and then accumulated themes, config files, plugins, and startup lag. `fetchx` deliberately moves in the opposite direction. 

It shows a clean, high-contrast snapshot of your system the moment your terminal opens, then gets out of the way. Written in **pure Python**, using **only the standard library**. If Python exists on your system, `fetchx` runs—no `pip`, no dependencies, no setup ceremony.

---

## 🖼️ Preview

```text
   ███████╗███████╗████████╗ ██████╗██╗  ██╗██╗  ██╗
   ██╔════╝██╔════╝╚══██╔══╝██╔════╝██║  ██║╚██╗██╔╝
   █████╗  █████╗     ██║   ██║     ███████║ ╚███╔╝
   ██╔══╝  ██╔══╝     ██║   ██║     ██╔══██║ ██╔██╗
   ██║     ███████╗   ██║   ╚██████╗██║  ██║██╔╝ ██╗
   ╚═╝     ╚══════╝   ╚═╝    ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝

   ╭─ ❖ neo@thinkpad ────────────────────── up 1h 37m ─╮
   │ OS        │ Omarchy x86_64                        │
   │ KERNEL    │ Linux 7.2.15-4-omarchy                │
   │ HOST      │ ThinkPad T480                         │
   │ PACKAGES  │ 1083 (pacman)                         │
   │ DE / WM   │ Hyprland (Wayland)                    │
   │ SHELL     │ bash                                  │
   │ TERMINAL  │ ghostty                               │
   ├───────────────────────────────────────────────────┤
   │ CPU       │ Intel Core i5-8350U (8) @ 3.60 GHz    │
   │ GPU       │ Intel UHD Graphics 620                │
   │ DISPLAY   │ 1920x1080                             │
   │ MEMORY    │ 4.31 GiB / 7.62 GiB  ━━━━──── 56%     │
   │ DISK      │ 50.7 GiB / 95.6 GiB  ━━━━──── 53%     │
   │ BATTERY   │ 100% (Full)          ━━━━━━━━         │
   ╰─ ◆ ◆ ◆ ◆ ◆ ◆ ◆ ◆ ───────────────────────────────╯
```

---

## 🛠️ Usage & Commands

| Command | Description |
| --- | --- |
| `fetchx` | **Default**: Displays system snapshot with signature logo. |
| `fetchx --full` | **Full Mode**: Extended details (Arch, Init, Drivers, Network). |
| `fetchx --network` | **Network Mode**: IP, MAC, Gateway, and DNS details. |
| `fetchx --compact` | **Compact Mode**: Single-line output for status bars. |
| `fetchx --json` | **JSON Output**: Machine-readable format for scripts. |
| `fetchx --no-logo` | **Text Only**: Hide the ASCII logo. |
| `fetchx --no-color` | **Plain Output**: Disable ANSI colors (also respects `NO_COLOR`). |
| `fetchx --help` | **Help**: Displays all available flags and usage. |
| `fetchx --version` | **Version**: Shows current installed version. |

---

## 💡 Design Philosophy

* **Zero configuration** — No dotfiles, no hidden state.
* **Zero dependencies** — Python 3 standard library only.
* **Zero lag** — Optimized for instant execution.
* **WSL-aware** — Detects and adapts to Windows Subsystem for Linux.

---

## 📥 Installation

### Quick Install (Recommended)

```bash
curl -fsSL https://raw.githubusercontent.com/v9mirza/fetchx/main/install.sh | bash

```

### Manual Setup

```bash
git clone https://github.com/v9mirza/fetchx.git
cd fetchx
chmod +x fetchx
mkdir -p ~/.local/bin
cp fetchx ~/.local/bin/

```

*Note: Ensure `~/.local/bin` is in your `$PATH`.*

---

## ⚙️ Optional: Auto-run on Terminal Launch

To have `fetchx` greet you every time you open a terminal, add this to your `~/.bashrc` or `~/.zshrc`:

```bash
if [[ $SHLVL -eq 1 ]] && command -v fetchx >/dev/null; then
  fetchx
fi

```

---

## 🗺️ Roadmap

* [x] JSON Output (`--json`) for scripting and dashboards.
* [x] Hardware Metrics (Disk Usage, Battery).
* [x] Performance Optimization (Fast package counting).
* [x] Compact Mode (`--compact`).
* [x] Side-by-side layout for modern terminals.
* [ ] Native Packages via `.deb` and AUR.

---

**Released under the MIT License.**
```

