# 本文件由 tools/gen_proto_stubs.py 生成，请勿手改。
# 运行时实现：protoc 生成的 proto/basic_pb2.py（basic.proto）
# 协议数据变化后重跑：uv run python tools/gen_proto_stubs.py

from typing import Any

from google.protobuf.message import Message

DESCRIPTOR: Any

class BaseMessage(Message):
    method_name: str
    data: bytes

