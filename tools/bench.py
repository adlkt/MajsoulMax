"""热路径微基准：测量单条 WebSocket 消息各阶段耗时。

用法：.venv/bin/python tools/bench.py [迭代次数]
仅作性能回归参考，不做断言、不参与 pytest。
"""

import sys
import timeit
from collections.abc import Callable
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from proto import basic_pb2, liqi_pb2  # noqa: E402

import liqi_new  # noqa: E402


class _FakeMessage:
    """伪 WebSocketMessage：实测路径只读 from_client 与 content。"""

    from_client = False
    content: bytes = b""


def _make_frame() -> tuple[bytes, bytes]:
    inner = liqi_pb2.NotifyRoomPlayerUpdate()
    for i in range(4):
        p = inner.player_list.add()
        p.account_id = 10000 + i
        p.nickname = f"玩家{i}"
        p.avatar_id = 400001
        p.title = 305001
    inner_raw = inner.SerializeToString()
    block = basic_pb2.BaseMessage(
        method_name=".lq.NotifyRoomPlayerUpdate", data=inner_raw
    )
    return b"\x01" + block.SerializeToString(), inner_raw


def _bench(name: str, func: Callable[[], Any], iterations: int) -> float:
    per_call = timeit.timeit(func, number=iterations) / iterations * 1e6
    print(f"{name:<32}{per_call:>10.1f} µs/次")
    return per_call


def main() -> None:
    iterations = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    frame, inner_raw = _make_frame()
    message: Any = _FakeMessage()
    message.content = frame
    proto = liqi_new.LiqiProto(rpc_map={})

    def parse_full() -> None:
        proto.parse(message)
        proto.res_type.clear()

    def parse_frame() -> Any:
        return liqi_new.parse_frame(message)

    def handler_parse() -> Any:
        return liqi_pb2.NotifyRoomPlayerUpdate.FromString(inner_raw)

    inner_obj = liqi_pb2.NotifyRoomPlayerUpdate.FromString(inner_raw)

    def to_dict() -> Any:
        return liqi_new.to_dict(inner_obj)

    def decode_1k() -> Any:
        return liqi_new.decode(b"x" * 1024)

    print(f"迭代次数：{iterations}（示例消息 {len(frame)}B）")
    _bench("parse_frame", parse_frame, iterations)
    _bench("handler ParseFromString", handler_parse, iterations)
    _bench("MessageToDict", to_dict, iterations)
    full = _bench("liqi_proto.parse 全流程", parse_full, iterations)
    _bench("decode 1KB", decode_1k, iterations)
    print(f"单条全流程约 {full:.1f} µs，单核理论上限约 {1e6 / full:,.0f} 条/秒")


if __name__ == "__main__":
    main()
