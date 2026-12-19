# mc-remote-python-sandbox (Python Sandbox + Pyxel App)

**🌐 Languages:** [日本語 (SSOT)](../README.md) | **English**

> [!NOTE]
> **🌐 Language Policy**
> This repository maintains its canonical root [README.md](../README.md) in Japanese as the Single Source of Truth (SSOT) for system design, while localized README editions (`README_L10N/README.<locale>.md`) are rolling out anchored on reviewed English. Multi-language contributions in Issues and Pull Requests are always welcome — see our [Language Policy](https://github.com/Naohiro2g/mc-remote-knowledge/blob/main/LANGUAGE_POLICY.md) for details.

A **Bonsai-sized (default 100×100×100)** **Python Sandbox** and **Pyxel App** that runs standalone on your PC—no Minecraft installation required.

With a single command, you can launch both a 100×100×100 Sandbox server (default `127.0.0.1:25525`) and a 3D viewer window powered by Pyxel, then build right away from a Python Client ([`minecraft-remote-api`](https://github.com/Naohiro2g/minecraft-remote-api)) in another terminal or from the Scratch LAN Package.

[<img src="../images/100x100x100.png" width="360" alt="100x100x100">](../images/100x100x100.png)

Early prototype (originally 32×32×32):
[<img src="../images/pyramid.png" width="360" alt="pyramid">](../images/pyramid.png)

---

## 1. Setup (from a clean Windows 11 / macOS / Linux machine)

### Step 1: Install `uv` (automatically installs Python too)

Even if Python or Git is not installed beforehand, `uv` automatically sets up Python 3.13 and all required dependencies.

**Windows 11 (PowerShell)**:

```powershell
irm https://astral.sh/uv/install.ps1 | iex
```

**macOS / Linux (Terminal)**:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

After installation, close and reopen your terminal once.

### Step 2: Choose a folder location and download the repository

Following the standard `mc-remote` folder layout (under `$HOME/mc-remote/`), place the repository according to how you plan to use it. (If you use AI agents, we recommend not renaming or moving the folder after setting up your environment—while nothing is irrecoverably broken, links to past session memories and environment paths will break and need repair.)

- **To run the Sandbox tool as-is**: `mc-remote/tools/mc-remote-python-sandbox/`
- **To customize code or learning materials with an editor or AI agent**: place it directly under `mc-remote/projects/python/` from the start (e.g., `mc-remote/projects/python/mc-remote-python-sandbox/`)

#### Method A: With Git (`git clone`)

macOS / Linux / Windows 11 (Git Bash via Git for Windows, standard usage):

```bash
mkdir -p ~/mc-remote/tools
cd ~/mc-remote/tools
git clone https://github.com/Naohiro2g/mc-remote-python-sandbox.git
cd mc-remote-python-sandbox
```

Windows 11 (PowerShell, standard usage):

```powershell
mkdir -Force "$HOME\mc-remote\tools"
cd "$HOME\mc-remote\tools"
git clone https://github.com/Naohiro2g/mc-remote-python-sandbox.git
cd mc-remote-python-sandbox
```

#### Method B: Without Git (Download ZIP from your browser)

1. On the [GitHub repository page](https://github.com/Naohiro2g/mc-remote-python-sandbox), click the green **Code** button in the top right, then click **Download ZIP**.
2. Extract the downloaded ZIP into one of the target paths above, ensure the folder is named `mc-remote-python-sandbox`, and `cd` into that folder in PowerShell / Terminal.

---

## 2. Launch Python Sandbox + Pyxel App

```bash
uv sync
uv run mc-remote-python-sandbox
```

`Python Sandbox: listening on 127.0.0.1:25525` will be displayed and the Pyxel App window will open (you can also launch it with `uv run python -m mini_sandbox`).

### Pyxel App Controls

| Key / Mouse | Action |
| --- | --- |
| `←` `→` `↑` `↓` / Left-drag | Rotate camera / pitch |
| Mouse wheel / `Z` · `X` | Zoom in / Zoom out |
| `R` | Reset to North-facing default view |
| `1` / `2` / `3` / `4` | View from North / East / South / West |
| `F` | Cycle window size (200×200 ⇔ 400×400 ⇔ 800×800) |
| `Q` | Quit |

### Startup Options

| Option | Default | Description |
| --- | --- | --- |
| `--host HOST` | `127.0.0.1` | Bind address to listen on (use `0.0.0.0` to accept connections from other devices on the same LAN) |
| `--port PORT` | `25525` | TCP port to listen on (e.g., `--port 25526`, `--port 25585`) |
| `--spin DEG` | `0.0` | Horizontal camera rotation angle in degrees per frame at 30 FPS for demos/exhibits (e.g., `--spin 0.125`) |
| `--frame-capture SECONDS` | `0.0` | Saves frames as PNG at roughly 5 FPS to `FRAMES/` at the workspace root and exits after the specified seconds (`0` disables; clears existing files in `FRAMES/` on startup; e.g., `--frame-capture 10`) |
| `-h`, `--help` | — | Show help message and exit |

---

## 3. Run Python Examples from Another Terminal

Keep the Sandbox window open, open **another terminal**, and set up the connection config file inside the `examples/` folder before running examples. The target server is switched via `param_mc_remote.py` (gitignored), which defaults to `127.0.0.1:25525`.

**macOS / Linux / Windows 11 (Git Bash via Git for Windows)**:

```bash
cd examples
cp param_mc_remote.template.py param_mc_remote.py
uv run python hello.py     # First connection: generates mc_constants.py / .pyi from catalog
uv run python build.py     # Golden pyramid (builds layer by layer in TRACE mode)
```

**Windows 11 (PowerShell)**:

```powershell
cd examples
Copy-Item param_mc_remote.template.py param_mc_remote.py
uv run python hello.py     # First connection: generates mc_constants.py / .pyi from catalog
uv run python build.py     # Golden pyramid (builds layer by layer in TRACE mode)
```

More advanced examples such as clocks can be run in the same way under `examples/clocks/`:

```bash
cd examples/clocks
cp param_mc_remote.template.py param_mc_remote.py   # Use Copy-Item in PowerShell
uv run python hello.py                               # First connection: generates mc_constants.py / .pyi from catalog
uv run python digitalclock.py                        # Digital date & clock
uv run python analogclock.py                         # Analog clock
```

[<img src="../images/clock.png" width="360">](../images/clock.png)

An example for rendering 3D models (`.obj`) is also included in `examples/minecraft-renderObj/` ([Details](../examples/minecraft-renderObj/README.md)):

```bash
cd examples/minecraft-renderObj
cp param_mc_remote.template.py param_mc_remote.py   # Use Copy-Item in PowerShell
uv run python hello.py                               # First connection: generates mc_constants.py / .pyi
uv run python minecraft-renderObjv3.py
```

- Even if you stop your Build Code partway through or hit an error, the Sandbox and window stay open so you can immediately test your next script.
- You can also pass `Minecraft.create(..., wirescope=True)` to launch WireScope at the same time and inspect the protocol traffic.

---

## 4. Connect from the Scratch LAN Package

The default server list in `mc-remote-scratch-LAN` (`v2400.2.0`) includes two entries: `Minecraft` (`127.0.0.1:25575`) and `.NET Sandbox` (`127.0.0.1:25585`). Because Python Sandbox listens on its own dedicated port **`127.0.0.1:25525`**, registering it once makes it easy to run alongside `.NET Sandbox LAN` (`25585`) or Paper (`25575`).

1. Start Python Sandbox with `uv run mc-remote-python-sandbox`.
2. In the Scratch LAN connection settings screen, click **`[+ Add Connection]`** (`[＋ 接続先を追加]` in `v2400.2.0`) and add/save the following entry:
   - Display name: `Python Sandbox`
   - Host: `127.0.0.1`
   - Port: **`25525`**
3. Select the new entry to connect (**no Pairing approval required**—it connects immediately, and placed blocks and chat messages appear in real time in the Pyxel App).

*Note: If you want to switch without changing your `.NET Sandbox LAN` (`127.0.0.1:25585`) settings in Scratch, launch Python Sandbox with `uv run mc-remote-python-sandbox --port 25585`.*

---

## 5. Architecture & Specifications (protocol `24.1.0` / version `2400.3.0`)

### 3-Layer Architecture

| Path | Layer Role (3 Layers) | Contents |
| --- | --- | --- |
| `mini_sandbox/blocks.py` | Sandbox | 39 common core blocks (states & defaults aligned with Minecraft 1.21.11) and render colors |
| `mini_sandbox/world.py` | Sandbox | 100×100×100 world data (shared memory, per-8×8×8 chunk versioning) |
| `mini_sandbox/server.py` | Sandbox | Newline-delimited JSON-RPC TCP server (default `127.0.0.1:25525`, protocol `24.1.0`) |
| `mini_sandbox/view.py` | App (Pyxel App) | 3D rendering via Pyxel Cube (remeshes only updated chunks) |
| `examples/` | Client Examples | Sample Build Code for the Python Client (`minecraft-remote-api>=2400.2.0`) |

### World Size, Coordinates & Supported API

- **World Bounds (100×100×100)**:
  - X & Z: `150` to `249` (`-50` to `+49` around default Build Origin `(200, 0, 200)`)
  - Y: `56` to `155` (sea level `y_sea = 62`, ground surface `y_ground = 63`, `y_steve_min = 56`, `y_steve_max = 156`)
  - Out-of-range coordinates return `out_of_bounds` just like the full server (with `bounds` and `violating`; `setBlocks` places 0 blocks if any part is out of bounds).
- **Supported JSON-RPC Methods**:
  - `hello` (`protocol: "24.1.0"`, `world_constants: {"y_sea": 62}`, all 8 keys of `dimension_constants["minecraft:overworld"]`, `server: {"name": "mc-remote-python-sandbox", "version": "2400.3.0"}`)
  - `catalog.get` (39-block common catalog)
  - `chat.post`, `world.setBlock`, `world.setBlocks`, `world.getBlock`, `world.getBlocks` (up to 10 per axis, max 1,000 blocks)
  - `build.setOrigin`, `build.setDimension` (`minecraft:overworld` only), `connection.flush`
  - No Pairing or token authentication is required; `hello` without a token is accepted as-is. Unsupported methods return `method_not_found`.
- **Unsupported Features & Notes**:
  - Persistent world saving, `events.poll`, `player.*`, `entity.*`, `world.getHeight`, `world.spawnParticle`, etc. are not supported.
  - Because Pyxel runs as a GUI App, Linux/WSL environments require display support (X11/Wayland or WSLg).
  - For learning environments using the `mc-remote Public Sandboxes` (Minecraft Sandbox / .NET Sandbox), see [mc-remote.com](https://mc-remote.com/) and [`minecraft-remote-api`](https://github.com/Naohiro2g/minecraft-remote-api).
- **Licenses**:
  - Repository code: [MIT License](../LICENSE)
  - Bundled fonts (`assets/fonts/PixelMplus10-Regular.ttf` / `PixelMplus12-Regular.ttf`): [M+ FONTS LICENSE](../assets/fonts/LICENSE_PixelMplus.txt)
  - Bundled 3D model example (`examples/minecraft-renderObj/`): [MIT License](../examples/minecraft-renderObj/LICENSE) (based on [stuffaboutcode.com](http://www.stuffaboutcode.com/2013/04/minecraft-pi-edition-3d-models-version-2.html))

---

## 6. Feedback

Please report bugs or share feedback using the issue template below:

- <https://github.com/Naohiro2g/mc-remote-knowledge/issues/new?template=feedback.yml>
