# app/websocket/manager.py
from typing import Dict, List
from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        # channel_name -> list[WebSocket]
        self.channels: Dict[str, List[WebSocket]] = {}
        # websocket -> channel_name (for disconnect)
        self.ws_channel: Dict[WebSocket, str] = {}

    async def connect(self, websocket: WebSocket, channel: str):
        await websocket.accept()
        self.channels.setdefault(channel, []).append(websocket)
        self.ws_channel[websocket] = channel

    def disconnect(self, websocket: WebSocket):
        channel = self.ws_channel.get(websocket)
        if not channel:
            return

        if websocket in self.channels.get(channel, []):
            self.channels[channel].remove(websocket)

        self.ws_channel.pop(websocket, None)

        # cleanup empty channel
        if channel in self.channels and len(self.channels[channel]) == 0:
            self.channels.pop(channel, None)

    # ✅ FIXED
    def is_user_active(self, channel: str, user_id: int) -> bool:
        """
        Untuk chat personal:
        - 1 socket  = lawan belum buka chat
        - 2 socket = kedua user sedang buka chat
        """
        sockets = self.channels.get(channel, [])

        # cukup cek jumlah user
        return len(sockets) >= 2

    async def send_personal(self, websocket: WebSocket, data: dict):
        await websocket.send_json(data)

    async def broadcast(self, channel: str, data: dict):
        conns = list(self.channels.get(channel, []))
        for ws in conns:
            try:
                await ws.send_json(data)
            except Exception:
                try:
                    await ws.close()
                except:
                    pass
                self.disconnect(ws)

manager = ConnectionManager()
