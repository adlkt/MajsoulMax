"""生成 proto 目录下的类型存根（*.pyi）。

运行时实现是动态构建的：liqi_pb2.py 用 descriptor_pool + message_factory 造类，
basic_pb2.py 由 protoc 生成但字段同样是运行时注册。两种方式静态检查都看不到属性，
所以各配一份同名 .pyi：类型检查读 .pyi，运行时读 .py，互不影响。

    uv run python tools/gen_proto_stubs.py

协议数据更新（proto/liqi.desc 变化）后必须重跑，否则存根会与实际协议脱节。
只依赖 protobuf 与标准库，不联网。
"""
import keyword
import sys
from pathlib import Path
from typing import Any

from google.protobuf import descriptor_pb2, descriptor_pool

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

DESC = BASE_DIR / "proto" / "liqi.desc"
LIQI_STUB = BASE_DIR / "proto" / "liqi_pb2.pyi"
BASIC_STUB = BASE_DIR / "proto" / "basic_pb2.pyi"

# FieldDescriptor.TYPE_* → Python 标量类型
SCALARS = {
    1: "float",   # DOUBLE
    2: "float",   # FLOAT
    3: "int",     # INT64
    4: "int",     # UINT64
    5: "int",     # INT32
    6: "int",     # FIXED64
    7: "int",     # FIXED32
    8: "bool",    # BOOL
    9: "str",     # STRING
    12: "bytes",  # BYTES
    13: "int",    # UINT32
    14: "int",    # ENUM（动态构建只造消息类，枚举按 int 暴露）
    15: "int",    # SFIXED32
    16: "int",    # SFIXED64
    17: "int",    # SINT32
    18: "int",    # SINT64
}

# 容器与消息基类声明。
# 基类继承 protobuf 的 Message：google.protobuf 没有 py.typed，它在 pyright 眼里是
# Unknown，继承它既能让生成类通过 HandlerResult.data / ParseDict 这类 Message 注解的
# 位置，又不会把已声明字段的类型拖成 Unknown。需要的方法在下面显式声明。
CONTAINERS = '''\
from typing import Any, Generic, Iterable, Iterator, Self, TypeVar

from google.protobuf.message import Message

_T = TypeVar("_T")
_M = TypeVar("_M")


class _ScalarContainer(Generic[_T]):
    """repeated 标量字段（运行时是 RepeatedScalarFieldContainer）。"""

    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[_T]: ...
    def __getitem__(self, index: int) -> _T: ...
    def __setitem__(self, index: int, value: _T) -> None: ...
    def append(self, value: _T) -> None: ...
    def extend(self, values: Iterable[_T]) -> None: ...
    def insert(self, index: int, value: _T) -> None: ...
    def remove(self, value: _T) -> None: ...
    def pop(self, index: int = ...) -> _T: ...


class _MessageContainer(Generic[_M]):
    """repeated 消息字段（运行时是 RepeatedCompositeFieldContainer）。"""

    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[_M]: ...
    def __getitem__(self, index: int) -> _M: ...
    def add(self, **kwargs: Any) -> _M: ...
    def extend(self, values: Iterable[_M]) -> None: ...
    def insert(self, index: int, value: _M) -> None: ...
    def remove(self, value: _M) -> None: ...
    def pop(self, index: int = ...) -> _M: ...


class _Message(Message):
    """所有 liqi 消息类的公共基类，只声明代码实际用到的接口。"""

    DESCRIPTOR: Any
    def __init__(self, **kwargs: Any) -> None: ...
    def SerializeToString(self, **kwargs: Any) -> bytes: ...
    def SerializePartialToString(self, **kwargs: Any) -> bytes: ...
    def ParseFromString(self, serialized: bytes) -> int: ...
    @classmethod
    def FromString(cls: type[Self], s: bytes) -> Self: ...
    def HasField(self, field_name: str) -> bool: ...
    def ClearField(self, field_name: str) -> None: ...
    def Clear(self) -> None: ...
    def CopyFrom(self, other_msg: Any) -> None: ...
    def MergeFrom(self, other_msg: Any) -> None: ...
    def WhichOneof(self, oneof_group: str) -> str | None: ...
    def IsInitialized(self) -> bool: ...
    def ListFields(self) -> Any: ...


'''


def local_name(desc: Any) -> str:
    """去掉自身所属包的包名前缀，嵌套类型保留点号（如 Account.Badge）。

    运行时 liqi_pb2 对 12 个 proto 文件里的顶层消息一律按短名导出
    （globals()[message.name]），所以 lq.config.SheetData 在存根里就是 SheetData。
    跨包引用必须同样落到短名上，否则静态解析不到。
    """
    package = desc.file.package
    return desc.full_name.removeprefix(f"{package}." if package else "")


def field_type(field: Any) -> str:
    """返回字段的 Python 类型表达式；消息类型统一加引号做前向引用。"""
    if field.type == field.TYPE_MESSAGE:
        ref = f'"{local_name(field.message_type)}"'
        return f"_MessageContainer[{ref}]" if field.is_repeated else ref
    scalar = SCALARS.get(field.type)
    if scalar is None:
        return "Any"
    return f"_ScalarContainer[{scalar}]" if field.is_repeated else scalar


def emit_message(desc: Any, lines: list[str], indent: str, seen: set[str], base: str) -> None:
    name = local_name(desc)
    if name in seen:
        return
    seen.add(name)
    inner = indent + "    "
    lines.append(f"{indent}class {desc.name}({base}):")
    body: list[str] = []
    for field in desc.fields:
        if keyword.iskeyword(field.name) or field.name == "DESCRIPTOR":
            body.append(f"{inner}# 字段名 {field.name!r} 是 Python 关键字，无法声明为属性")
            continue
        body.append(f"{inner}{field.name}: {field_type(field)}")
    for nested in desc.nested_types:
        if nested.GetOptions().map_entry:
            continue
        body.append("")
        emit_message(nested, body, inner, seen, "_Message")
    if not body:
        body.append(f"{inner}...")
    lines.extend(body)


def header(source: str) -> list[str]:
    return [
        "# 本文件由 tools/gen_proto_stubs.py 生成，请勿手改。",
        f"# 运行时实现：{source}",
        "# 协议数据变化后重跑：uv run python tools/gen_proto_stubs.py",
        "",
    ]


def generate_liqi() -> str:
    fds = descriptor_pb2.FileDescriptorSet()
    fds.ParseFromString(DESC.read_bytes())
    pool = descriptor_pool.DescriptorPool()
    for file in fds.file:
        pool.Add(file)

    lines = header("动态构建的 proto/liqi_pb2.py（liqi.desc + message_factory）")
    lines.append(CONTAINERS)
    seen: set[str] = set()
    count = 0
    for file in fds.file:
        for message_proto in file.message_type:
            desc = pool.FindMessageTypeByName(f"{file.package}.{message_proto.name}")
            emit_message(desc, lines, "", seen, "_Message")
            lines.append("")
            count += 1
    lines.append(f"# 顶层消息 {count} 个；嵌套类型按点号内联，与运行时 liqi_pb2.Foo.Bar 对应")
    return "\n".join(lines) + "\n"


def generate_basic() -> str:
    from proto import basic_pb2

    lines = header("protoc 生成的 proto/basic_pb2.py（basic.proto）")
    lines.append("from typing import Any")
    lines.append("")
    lines.append("from google.protobuf.message import Message")
    lines.append("")
    lines.append("DESCRIPTOR: Any")
    lines.append("")
    seen: set[str] = set()
    for desc in basic_pb2.DESCRIPTOR.message_types_by_name.values():
        emit_message(desc, lines, "", seen, "Message")
        lines.append("")
    return "\n".join(lines) + "\n"


def write_stub(path: Path, content: str) -> None:
    rel = path.relative_to(BASE_DIR)
    if path.exists() and path.read_text(encoding="utf-8") == content:
        print(f"无变化：{rel}")
        return
    path.write_text(content, encoding="utf-8")
    print(f"已生成 {rel}（{len(content.splitlines())} 行）")


def main() -> None:
    write_stub(LIQI_STUB, generate_liqi())
    write_stub(BASIC_STUB, generate_basic())


if __name__ == "__main__":
    main()
