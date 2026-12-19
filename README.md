# mc-remote-python-sandbox（Python箱庭 ＋ Pyxelアプリ）

**🌐 Languages:** **日本語 (SSOT)** | [English](./README_L10N/README.en.md)

> [!NOTE]
> **🌐 言語方針について / Language Policy**
> 本プロジェクトは設計の一次情報（SSOT）と各リポジトリ直下の正本 `README.md` を日本語で維持する一方、公開ホームページ・アプリ・クライアント・各リポジトリの翻訳版 README（`README_L10N/README.<locale>.md`）は英語を基準に多言語展開を順次進めています。方針の詳細や Issue/PR での多言語参加については [言語方針 / Language Policy](https://github.com/Naohiro2g/mc-remote-knowledge/blob/main/LANGUAGE_POLICY.md) をご覧ください。
> *Japanese remains the Single Source of Truth (SSOT) for system design and the canonical root `README.md`, while public surfaces, Apps, Clients, and localized READMEs (`README_L10N/README.<locale>.md`) are rolling out multi-language editions anchored on reviewed English. Multi-language contributions are welcome — see our [Language Policy](https://github.com/Naohiro2g/mc-remote-knowledge/blob/main/LANGUAGE_POLICY.md).*

Minecraft 本体がなくても自分の PC だけで動く、**盆栽（Bonsai）サイズ・既定 100×100×100** の **Python箱庭（Python Sandbox）** と **Pyxelアプリ（Pyxel App）** です。

1つのコマンドで、100×100×100 の箱庭サーバー（既定 `127.0.0.1:25525`）と Pyxel による 3D ビューワー窓を立ち上げ、別ターミナルの Python クライアント（[`minecraft-remote-api`](https://github.com/Naohiro2g/minecraft-remote-api)）や Scratch LAN からそのまま建築できます。

[<img src="./images/100x100x100.png" width="360" alt="100x100x100">](./images/100x100x100.png)

試作段階。最初は32x32x32だった。
[<img src="./images/pyramid.png" width="360" alt="pyramid">](./images/pyramid.png)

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

McRemote の標準フォルダー構成（`$HOME/mc-remote/` 配下）に合わせて、目的に合った場所へ配置してください。（AIエージェントを使用する場合は、一度環境を作ったら後からフォルダー名や場所を移動しないことをオススメします。取り返しのつかない大変なことになるわけではありませんが、過去セッションのメモリーなどのリンクが切れるため、修復が必要になります。）

- **そのまま箱庭ツールとして動かす場合**: `mc-remote/tools/mc-remote-python-sandbox/`
- **エディタや AI エージェントでコードや教材を改造する場合**: 最初から `mc-remote/projects/python/` 側（例: `mc-remote/projects/python/mc-remote-python-sandbox/`）

#### 方法 A: Git がある場合（`git clone`）

macOS / Linux / Windows 11（Git for Windows の Git Bash）（無改造利用）:

```bash
mkdir -p ~/mc-remote/tools
cd ~/mc-remote/tools
git clone https://github.com/Naohiro2g/mc-remote-python-sandbox.git
cd mc-remote-python-sandbox
```

Windows 11（PowerShell を使う場合・無改造利用）:

```powershell
mkdir -Force "$HOME\mc-remote\tools"
cd "$HOME\mc-remote\tools"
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

`Python Sandbox: listening on 127.0.0.1:25525` と表示され、Pyxelアプリのウィンドウが開きます（`uv run python -m mini_sandbox` でも起動します）。

### Pyxelアプリの操作キー

| キー / マウス | 操作 |
| --- | --- |
| `←` `→` `↑` `↓` / 左ドラッグ | カメラ回転・仰角 |
| マウスホイール / `Z`・`X` | ズームイン / ズームアウト |
| `R` | 北向き・初期視点にリセット |
| `1` / `2` / `3` / `4` | 北 / 東 / 南 / 西から見る |
| `F` | ウィンドウサイズ切替（200×200 ⇔ 400×400 ⇔ 800×800） |
| `Q` | 終了 |

### 起動オプション

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `--host HOST` | `127.0.0.1` | 待ち受けるバインドアドレス（同一 LAN の他端末から接続を受け付ける場合は `0.0.0.0` を指定） |
| `--port PORT` | `25525` | 待ち受ける TCP ポート番号（例: `--port 25526`、`--port 25585`） |
| `--spin DEG` | `0.0` | 展示用に、毎フレーム（30 FPS）カメラを水平回転させる角度（度、例: `--spin 0.125`） |
| `--frame-capture SECONDS` | `0.0` | 画面を約 5 FPS でワークエリアルートの `FRAMES/` に PNG 保存し、指定秒数後に終了（`0` で無効、開始時に `FRAMES/` 内の既存ファイルは消去、例: `--frame-capture 10`） |
| `-h`, `--help` | — | ヘルプを表示して終了 |

---

## 3. 別ターミナルから Python 作例を実行する

箱庭ウィンドウを開いたまま **別のターミナル** を開き、`examples/` フォルダで接続先ファイルを用意して実行します。接続先は `param_mc_remote.py`（Git 管理外）で切り替える仕組みになっており、既定では `127.0.0.1:25525` を指します。

**macOS / Linux / Windows 11（Git for Windows の Git Bash）**:

```bash
cd examples
cp param_mc_remote.template.py param_mc_remote.py
uv run python hello.py     # 初回接続：catalog から mc_constants.py / .pyi が生成される
uv run python build.py     # 金のピラミッド（TRACE モードで1段ずつ建築）
```

**Windows 11（PowerShell を使う場合）**:

```powershell
cd examples
Copy-Item param_mc_remote.template.py param_mc_remote.py
uv run python hello.py     # 初回接続：catalog から mc_constants.py / .pyi が生成される
uv run python build.py     # 金のピラミッド（TRACE モードで1段ずつ建築）
```

時計などの発展作例も、同様に `examples/clocks/` で実行できます:

```bash
cd examples/clocks
cp param_mc_remote.template.py param_mc_remote.py   # PowerShell なら Copy-Item
uv run python hello.py                               # 初回接続：catalog から mc_constants.py / .pyi が生成される
uv run python digitalclock.py                        # デジタル日付・時計
uv run python analogclock.py                         # アナログ時計
```

[<img src="./images/clock.png" width="360">](./images/clock.png)

3D モデル（`.obj`）を描画する作例も `examples/minecraft-renderObj/` に同梱しています（[詳細](./examples/minecraft-renderObj/README.md)）：

```bash
cd examples/minecraft-renderObj
cp param_mc_remote.template.py param_mc_remote.py   # PowerShell なら Copy-Item
uv run python hello.py                               # 初回接続：mc_constants.py / .pyi を生成
uv run python minecraft-renderObjv3.py
```

- 建築コードを途中で止めたりエラーが出ても、箱庭とウィンドウは開いたまま次のコードをすぐ試せます。
- `Minecraft.create(..., wirescope=True)` で WireScope を同時に開いて通信を観察することもできます。

---

## 4. Scratch LAN パッケージから接続する

`mc-remote-scratch-LAN`（`v2400.2.0`）の初期接続先一覧には `Minecraft`（`127.0.0.1:25575`）と `.NET箱庭`（`127.0.0.1:25585`）の2件が入っています。Python箱庭は専用ポート **`127.0.0.1:25525`** で待ち受けるため、最初に1度だけ接続先を登録すると便利です（`.NET箱庭 LAN` の `25585` や Paper の `25575` と同時起動して使い分けられます）。

1. `uv run mc-remote-python-sandbox` で Python箱庭を起動します。
2. Scratch LAN の接続先設定画面で **`[＋ 接続先を追加]`** を押し、次の内容で追加・保存します。
   - 表示名: `Python箱庭`
   - ホスト: `127.0.0.1`
   - ポート: **`25525`**
3. 追加した接続先を選んで接続します（**ペアリング承認は不要**でそのまま接続が完了し、ブロック設置やチャット送信が Pyxelアプリへリアルタイムに反映されます）。

※ Scratch の設定を .NET箱庭 LAN（`127.0.0.1:25585`）のまま切り替えて使いたい場合は、Python箱庭を `uv run mc-remote-python-sandbox --port 25585` で起動してください。

---

## 5. 構成と仕様（protocol `24.1.0` / 版 `2400.3.0`）

### 3層の構成

| パス | 役割（3層） | 中身 |
| --- | --- | --- |
| `mini_sandbox/blocks.py` | 箱庭 | 39種類の共通基本ブロック（states・既定は Minecraft 1.21.11 準拠）と描画色 |
| `mini_sandbox/world.py` | 箱庭 | 100×100×100 世界データ（共有メモリ、8×8×8 チャンクごとに版管理） |
| `mini_sandbox/server.py` | 箱庭 | 改行区切り JSON-RPC TCP サーバー（既定 `127.0.0.1:25525`、protocol `24.1.0`） |
| `mini_sandbox/view.py` | アプリ（Pyxelアプリ） | Pyxel Cube による 3D 描画（更新チャンクのみ再メッシュ） |
| `examples/` | クライアント作例 | Python クライアント（`minecraft-remote-api>=2400.2.0`）の練習コード群 |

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
- **ライセンス**:
  - 本リポジトリのコード: [MIT License](./LICENSE)
  - 同梱フォント（`assets/fonts/PixelMplus10-Regular.ttf` / `PixelMplus12-Regular.ttf`）: [M+ FONTS LICENSE](./assets/fonts/LICENSE_PixelMplus.txt)
  - 同梱 3D モデル作例（`examples/minecraft-renderObj/`）: [MIT License](./examples/minecraft-renderObj/LICENSE)（元コード: [stuffaboutcode.com](http://www.stuffaboutcode.com/2013/04/minecraft-pi-edition-3d-models-version-2.html)）

---

## 6. フィードバック

不具合や気づいた点は、以下のフィードバック窓口へお寄せください。

- <https://github.com/Naohiro2g/mc-remote-knowledge/issues/new?template=feedback.yml>
