import zmq
from typing import Any
import ormsgpack


class ZMQPublisher:
    def __init__(self, host: str = "*", port: int = 8000) -> None:
        self._context = zmq.Context[zmq.Socket[bytes]]()
        self._socket = self._context.socket(zmq.PUB)
        self._socket.bind(f"tcp://{host}:{port}")

    def publish(self, msg: dict[str, Any]) -> bytes:
        msg_packed = ormsgpack.packb(msg, option=ormsgpack.OPT_SERIALIZE_NUMPY)
        # print(f"Publishing dict with keys: {msg.keys()}")
        self._socket.send(data=msg_packed)
        return msg_packed
