"""起動：uv run mc-remote-python-sandbox [--port 25525]

1つのコマンドで、Python箱庭（世界データと、127.0.0.1 で待ち受けるサーバー）と、
Pyxelアプリ（窓）を立てる。
建築コードは、別のプロセスの Python クライアント（mc_remote）から、そのままつなぐ。

箱庭は子プロセスで動かし、世界データは共有メモリで窓へ渡す。Pyxel のループと同じプロセスの thread で受けると、
要求1つの往復が約1フレーム半（40〜50ms）待たされたため（Pyxel がフレームの待ちの間も GIL, Global Interpreter Lock を持ったままと見られる）。
"""

import argparse
import multiprocessing as mp
import sys
from multiprocessing import shared_memory

from . import server
from .world import SHM_SIZE, World


def _unlink_shm(shm):
    try:
        shm.unlink()
    except FileNotFoundError:
        pass


def main():
    ap = argparse.ArgumentParser(prog="mc-remote-python-sandbox")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=25525)
    ap.add_argument("--spin", type=float, default=0.0, help="展示用に、毎フレーム回す角度")
    ap.add_argument("--frame-capture", type=float, metavar="SECONDS", default=0.0,
                    help="画面を FRAMES/ に保存して指定秒数後に終了する")
    args = ap.parse_args()

    shm = shared_memory.SharedMemory(create=True, size=SHM_SIZE)
    ctx = mp.get_context("spawn")
    chat_r, chat_w = ctx.Pipe(duplex=False)
    ready_r, ready_w = ctx.Pipe(duplex=False)
    lifeline_r, lifeline_w = ctx.Pipe(duplex=False)
    sandbox = ctx.Process(
        target=server.serve,
        args=(shm.name, chat_w, ready_w, args.host, args.port, lifeline_r),
        name="sandbox",
        daemon=True,
    )
    try:
        sandbox.start()
    except Exception:
        chat_r.close()
        chat_w.close()
        ready_r.close()
        ready_w.close()
        lifeline_r.close()
        lifeline_w.close()
        shm.close()
        _unlink_shm(shm)
        raise
    chat_w.close()
    ready_w.close()
    lifeline_r.close()  # 親の終了（Pyxel の Rust 側 exit を含む）で子に EOF を届けるため、親では閉じる

    try:
        if ready_r.poll(20):
            status = ready_r.recv()
        else:
            status = "error: startup timed out"
    except EOFError:
        status = "error: sandbox exited before ready"
    finally:
        ready_r.close()
    if status != "ok":
        chat_r.close()
        lifeline_w.close()
        sandbox.join(timeout=2.0)
        if sandbox.is_alive():
            sandbox.terminate()
        shm.close()
        _unlink_shm(shm)
        sys.exit(f"Python Sandbox: {status}")

    # 子プロセスが共有メモリを開いた後は先に名前を外しておく（Pyxel は atexit を通らず終了するため）
    _unlink_shm(shm)
    print(f"Python Sandbox: listening on {args.host}:{args.port}", flush=True)

    from .view import App  # Pyxel は main thread で動かす

    world = World(shm.buf)
    try:
        App(world, f"{args.host}:{args.port}", chat_r, args.spin, args.frame_capture)
    finally:
        chat_r.close()
        lifeline_w.close()
        world.close()
        shm.close()


if __name__ == "__main__":
    main()
