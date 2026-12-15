# mc-remote-python-sandbox（Python箱庭 ＋ Pyxelアプリ）

> [!NOTE]
> **🌐 言語方針について / Language Policy**  
> 本リポジトリは、一次情報（SSOT）の鮮度と正確性を保つため、日本語を正本として記述しています。多言語参加やIssue/PRの利用方針については [主要言語についての方針転換 / Language Policy](https://github.com/Naohiro2g/mc-remote-knowledge/blob/main/LANGUAGE_POLICY.md) をご覧ください。  
> *This repository is maintained in Japanese as its primary Single Source of Truth (SSOT). Multi-language contributions are welcome. Please see our [Language Policy](https://github.com/Naohiro2g/mc-remote-knowledge/blob/main/LANGUAGE_POLICY.md).*

Minecraft 本体がなくても自分の PC だけで動く、**盆栽（Bonsai）サイズ・既定 100×100×100** の **Python箱庭（Python Sandbox）** と **Pyxelアプリ（Pyxel App）** です。

1つのコマンドで、100×100×100 の箱庭サーバー（既定 `127.0.0.1:25585`）と Pyxel による 3D ビューワー窓を立ち上げ、別ターミナルの Python クライアント（[`minecraft-remote-api`](https://github.com/Naohiro2g/minecraft-remote-api)）や Scratch LAN からそのまま建築できます。

[<img src="./images/pyramid.png" width="360">](./images/pyramid.png)

---

## 1. 準備（Windows 11 / macOS / Linux の初期状態から）

### Step 1: `uv` を入れる（Python 本体も自動で入ります）

事前に Python や Git を入れていなくても、`uv` が必要な Python 3.13 と依存パッケージを自動で用意します。

**Windows 11（PowerShell）**:

```powershell
irm https://astral.sh/uv/install.ps1 | iex
```

**macOS / Linux（ターミナル）**:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

インストール後、ターミナルを一度開き直してください。

### Step 2: 置き場所を決めて取得する

McRemote の標準フォルダー構成（`$HOME/mc-remote/` 配下）に合わせて、目的に合った場所へ配置してください（`.venv` との紐付けを保つため、一度環境を作ったら後からフォルダー名や場所を移動しないことをおすすめします）。

- **そのまま箱庭ツールとして動かす場合**: `mc-remote/tools/mc-remote-python-sandbox/`
- **エディタや AI エージェントでコードや教材を改造する場合**: 最初から `mc-remote/projects/python/` 側（例: `mc-remote/projects/python/mc-remote-python-sandbox/`）

#### 方法 A: Git がある場合（`git clone`）

Windows 11（PowerShell 例・無改造利用）:

```powershell
mkdir -Force "$HOME\mc-remote\tools"
cd "$HOME\mc-remote\tools"
git clone https://github.com/Naohiro2g/mc-remote-python-sandbox.git
cd mc-remote-python-sandbox
```

macOS / Linux（無改造利用）:

```bash
mkdir -p ~/mc-remote/tools
cd ~/mc-remote/tools
git clone https://github.com/Naohiro2g/mc-remote-python-sandbox.git
cd mc-remote-python-sandbox
```

#### 方法 B: Git が無い場合（ブラウザから ZIP ダウンロード）

1. [GitHub リポジトリページ](https://github.com/Naohiro2g/mc-remote-python-sandbox) 右上の緑色 **Code** → **Download ZIP** を押します。
2. ダウンロードした ZIP を上記の配置先へ展開し、フォルダー名を `mc-remote-python-sandbox` にして、PowerShell / ターミナルでそのフォルダーへ `cd` します。

---

## 2. Python箱庭 ＋ Pyxelアプリを起動する

```bash
uv sync
uv run mc-remote-python-sandbox
```

`Python Sandbox: listening on 127.0.0.1:25585` と表示され、Pyxelアプリのウィンドウが開きます（`uv run python -m mini_sandbox` でも起動します）。

### Pyxelアプリの操作キー

| キー / マウス | 操作 |
| --- | --- |
| `←` `→` `↑` `↓` / `W` `A` `S` `D` / 左ドラッグ | カメラ回転・仰角 |
| マウスホイール / `Z`・`X` | ズームイン / ズームアウト |
| `R` | 北向き・初期視点にリセット |
| `1` / `2` / `3` / `4` | 北 / 東 / 南 / 西から見る |
| `F` | ウィンドウサイズ切替（200×200 ⇔ 400×400） |
| `Q` | 終了 |

- 起動時に `--spin 0.25` を付けると展示用にカメラがゆっくり回り続けます。
- 別ポートで待ち受ける場合は `--port 25595` のように指定できます（例: `.NET箱庭 LAN` と同時に動かす場合）。

---

## 3. 別ターミナルから Python 作例を実行する

箱庭ウィンドウを開いたまま **別のターミナル** を開き、`learner/` フォルダで接続先ファイルを用意して実行します。接続先は `param_mc_remote.py`（Git 管理外）で切り替える仕組みになっており、既定では `127.0.0.1:25585` を指します。

**Windows 11（PowerShell）**:

```powershell
cd learner
Copy-Item param_mc_remote.template.py param_mc_remote.py
uv run python hello.py     # 初回接続：catalog から mc_constants.py / .pyi が生成される
uv run python build.py     # 金のピラミッド（TRACE モードで1段ずつ建築）
```

**macOS / Linux**:

```bash
cd learner
cp param_mc_remote.template.py param_mc_remote.py
uv run python hello.py     # 初回接続：catalog から mc_constants.py / .pyi が生成される
uv run python build.py     # 金のピラミッド（TRACE モードで1段ずつ建築）
```

時計などの発展作例も、同様に `learner/clocks/` で実行できます:

```bash
cd learner/clocks
cp param_mc_remote.template.py param_mc_remote.py   # PowerShell なら Copy-Item
uv run python digitalclock.py                        # デジタル日付・時計
uv run python analogclock.py                         # アナログ時計
```

[<img src="./images/clock.png" width="360">](./images/clock.png)

- 建築コードを途中で止めたりエラーが出ても、箱庭とウィンドウは開いたまま次のコードをすぐ試せます。
- `Minecraft.create(..., wirescope=True)` で WireScope を同時に開いて通信を観察することもできます。

---

## 4. Scratch LAN パッケージから接続する

`mc-remote-scratch-LAN`（`2400.2.0` 以降）の「接続する」メニューに最初から入っている **`127.0.0.1:25585`（.NET箱庭サーバー／ローカル既定）** と同じアドレス・ポートで待ち受けています。

1. `uv run mc-remote-python-sandbox` で Python箱庭を起動します。
2. Scratch LAN から `127.0.0.1:25585` を選んで接続します。
3. **ペアリング承認は不要**でそのまま接続が完了し、ブロック設置やチャット送信が Pyxelアプリへリアルタイムに反映されます。

※ `.NET箱庭 LAN`（同じく既定 `25585`）と同時に使う場合は、`uv run mc-remote-python-sandbox --port 25595` のように別ポートで起動し、Scratch 側の接続先ポートを切り替えてください。

---

## 5. 構成と仕様（protocol `24.1.0` / 版 `2400.3.0`）

### 3層の構成

| パス | 役割（3層） | 中身 |
| --- | --- | --- |
| `mini_sandbox/blocks.py` | 箱庭 | 39種類の共通基本ブロック（states・既定は Minecraft 1.21.11 準拠）と描画色 |
| `mini_sandbox/world.py` | 箱庭 | 100×100×100 世界データ（共有メモリ、8×8×8 チャンクごとに版管理） |
| `mini_sandbox/server.py` | 箱庭 | 改行区切り JSON-RPC TCP サーバー（既定 `127.0.0.1:25585`、protocol `24.1.0`） |
| `mini_sandbox/view.py` | アプリ（Pyxelアプリ） | Pyxel Cube による 3D 描画（更新チャンクのみ再メッシュ） |
| `learner/` | クライアント作例 | Python クライアント（`minecraft-remote-api>=2400.2.0`）の練習コード群 |

### 世界サイズ・座標・API 範囲

- **世界の範囲（100×100×100）**:
  - X・Z: `150` 〜 `249`（既定原点 `(200, 0, 200)` を中心に `-50` 〜 `+49`）
  - Y: `56` 〜 `155`（水面高さ `y_sea = 62`、地表面 `y_ground = 63`、`y_steve_min = 56`、`y_steve_max = 156`）
  - 範囲外は本物と同じ `out_of_bounds`（`bounds` と `violating` 付き、`setBlocks` は範囲外を含むと 1 ブロックも置かない）を返します。
- **応答する JSON-RPC メソッド**:
  - `hello`（`protocol: "24.1.0"`、`world_constants: {"y_sea": 62}`、`dimension_constants["minecraft:overworld"]` の 8 キー、`server: {"name": "mc-remote-python-sandbox", "version": "2400.3.0"}`）
  - `catalog.get`（39 ブロック共通カタログ）
  - `chat.post`、`world.setBlock`、`world.setBlocks`、`world.getBlock`、`world.getBlocks`（各軸 10・最大 1,000 ブロック）
  - `build.setOrigin`、`build.setDimension`（`minecraft:overworld` のみ）、`connection.flush`
  - 認証（pairing / token）は要求せず、token なしの `hello` をそのまま通します。未対応メソッドは `method_not_found` を返します。
- **未対応・制約**:
  - ワールドの永続保存、`events.poll`、`player.*`、`entity.*`、`world.getHeight`、`world.spawnParticle` などは未対応です。
  - Pyxel を GUI アプリとして動かすため、Linux/WSL では画面表示できる環境（X11/Wayland または WSLg）が必要です。
  - 公開の Minecraft / .NET 箱庭を使う学習環境については [mc-remote.com](https://mc-remote.com/) と [`minecraft-remote-api`](https://github.com/Naohiro2g/minecraft-remote-api) を参照してください。

---

## 6. フィードバック

不具合や気づいた点は、以下のフィードバック窓口へお寄せください。

- https://github.com/Naohiro2g/mc-remote-knowledge/issues/new?template=feedback.yml
