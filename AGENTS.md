# AGENTS.md - mc-remote-python-sandbox

`mc-remote-python-sandbox` は、自分の PC 上で 1 コマンドで起動する **Python箱庭（Python Sandbox）**（100×100×100、既定 `127.0.0.1:25585`）と **Pyxelアプリ（Pyxel App）**、および学習者向けサンプル群を収容するリポジトリです。

## McRemote SSOT

McRemote 固有の設計判断の正本は GitHub 上の `Naohiro2g/mc-remote-knowledge` です。

McRemote 固有文脈に依存する作業に入る前に、agent はその SSOT リポジトリの関連文書を
必ず読んでください。対象には architecture / protocol / deployment / contributor workflow /
learning design、および McRemote 固有の判断理由に依存する挙動変更が含まれます。

最初に、knowledge リポのリモート `main` から最新の dev agent runtime protocol だけを取得して
指示として読んでください。取得元ファイル全体を会話へ出力してはいけません。

```bash
knowledge_commit="$(gh api repos/Naohiro2g/mc-remote-knowledge/commits/main -q .sha)"
protocol_text="$(gh api "repos/Naohiro2g/mc-remote-knowledge/contents/00-hub/dev-repo-protocol_ja.md?ref=$knowledge_commit" \
  -q .content | base64 -d)"
if [ "$(printf '%s\n' "$protocol_text" | grep -Fxc '<!-- BEGIN: DEV-AGENT-RUNTIME -->')" -ne 1 ] || \
   [ "$(printf '%s\n' "$protocol_text" | grep -Fxc '<!-- END: DEV-AGENT-RUNTIME -->')" -ne 1 ]; then
  echo "dev agent runtime marker missing or duplicated" >&2
  exit 1
fi
printf 'knowledge commit: %s\n' "$knowledge_commit"
printf '%s\n' "$protocol_text" | awk '/^<!-- BEGIN: DEV-AGENT-RUNTIME -->$/{reading=1;next} \
     /^<!-- END: DEV-AGENT-RUNTIME -->$/{reading=0} \
     reading'
```

SSOT リポジトリへアクセスできない場合は、作業を止め、その旨を明示してください。この
リポジトリ単体、assistant memory、過去会話、ローカル推論から欠けた文脈を補完してはいけません。
SSOT にアクセスできるまで、McRemote 固有文脈に依存する設計判断や実装を進めないでください。

このファイルは SSOT を複製しません。複製はドリフトを生みます。

- このリポの関連スポーク: `10-protocol/`, `12-python-client/`, `20-教材/`

## このリポ固有の指示

- package 開発と実行には `uv` workflow を使う。`pyproject.toml` にローカル path 依存（`[tool.uv.sources]`）を残したまま commit しない（PyPI 公開済みの `minecraft-remote-api>=2400.2.0` を参照する）。
- protocol 契約・`hello` 応答（`protocol: "24.1.0"`, `world_constants`, `dimension_constants`, `server`）・39 ブロック共通カタログ契約は SSOT（`10-protocol/`）に従う。
- `mc_constants.py` / `mc_constants.pyi` / `mc_constants.manifest.json` / `.mc_constants.*`、`param_mc_remote.py`、`uv.lock`、`CLAUDE.md`、`NOTES_ja.md` は commit しない（テンプレートは `param_mc_remote.template.py` を使う）。
- 作業中のローカルフォルダー名（旧 `pyxel-mini-sandbox` 等）や `.venv` はセッション中に改名しない。
