# app/routers/ws_chat.py
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, status, Depends
from app.websocket.manager import manager
from app.database import SessionLocal
from app.core.security import verify_token  # Sesuaikan dengan security module Anda
from app import crud
from sqlalchemy.orm import Session
from jose import JWTError, jwt


router = APIRouter(prefix="/ws", tags=["ws-chat"])

# Helper to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_user_from_token(token: str, db: Session):
    
    payload = verify_token(token)

    user_id = payload.get("sub") or payload.get("id")

    user = crud.user.get_user(db, user_id=int(user_id))
    
    if not user:
        raise ValueError("User not found")

    return user


# ---------------------------
# WS PERSONAL (1-1)
# URL: ws://host/ws/personal?token=...&with=OTHER_USER_ID

@router.websocket("/notifications")
async def ws_notifications(websocket: WebSocket):
    token = websocket.query_params.get("token")

    if not token:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        return

    db = SessionLocal()

    try:
        current_user = get_user_from_token(token, db)
    except:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        db.close()
        return

    channel = f"notif_{current_user.id}"

    await manager.connect(websocket, channel)
    print(f"🔔 NOTIF CONNECTED user:{current_user.id}")

    try:
        while True:
            await websocket.receive_text()  # Keep alive
    except WebSocketDisconnect:
        print(f"🔌 NOTIF DISCONNECTED user:{current_user.id}")
        manager.disconnect(websocket)
    finally:
        db.close()

# ---------------------------
@router.websocket("/personal")
async def ws_personal(websocket: WebSocket):
    token = websocket.query_params.get("token")
    with_user = websocket.query_params.get("with")
    
    print(f"🔗 WS attempt token:{token[:20] if token else None}, with:{with_user}")
    
    if not token or not with_user:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        return

    db = SessionLocal()

    # AUTH
    try:
        current_user = get_user_from_token(token, db)
        print(f"✅ Auth: {current_user.id}")
    except Exception as e:
        print(f"❌ Auth fail: {e}")
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        db.close()
        return

    # CHANNEL
    try:
        u1 = str(current_user.id)
        u2 = str(int(with_user))
        pair = sorted([u1, u2])
        channel = f"personal_{pair[0]}_{pair[1]}"
        print("📢 Channel:", channel)
    except:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        db.close()
        return

    # CONNECT
    await manager.connect(websocket, channel)

    # ✅ MARK READ saat connect (untuk pesan lama)
    crud.messages.mark_as_read(
        db,
        sender=int(with_user),
        receiver=current_user.id
    )

    # ✅ Broadcast read status ke pengirim
    await manager.broadcast(channel, {
        "type": "read",
        "reader_id": current_user.id,
        "sender_id": int(with_user)
    })

    # SEND HISTORY
    try:
        history = crud.messages.get_personal_chat(
            db,
            current_user.id,
            int(with_user)
        )

        await websocket.send_json({
            "type": "history",
            "messages": [serialize_personal(m) for m in history]
        })

    except Exception as e:
        print("⚠️ History Error:", e)
        await websocket.send_json({"type": "history", "messages": []})

    # MAIN LOOP
    try:
        while True:
            data = await websocket.receive_json()
            msg_type = data.get("type", "message")
            
            # ✅ HANDLE MARK_READ dari frontend
            if msg_type == "mark_read":
                print(f"📖 Mark read request from user {current_user.id}")
                
                # Mark pesan dari lawan jadi read
                crud.messages.mark_as_read(
                    db,
                    sender=int(with_user),
                    receiver=current_user.id
                )
                
                # Broadcast ke pengirim bahwa pesannya sudah dibaca
                await manager.broadcast(channel, {
                    "type": "read",
                    "reader_id": current_user.id,
                    "sender_id": int(with_user)
                })
                continue
            
            # ✅ HANDLE MESSAGE
            text = data.get("message", "").strip()
            if not text:
                continue

            # apakah receiver sedang online?
            receiver_online = manager.is_user_active(channel, int(with_user))

            class MessageData:
                def __init__(self, receiver_id, message):
                    self.receiver_id = receiver_id
                    self.message = message

            msg_data = MessageData(int(with_user), text)

            msg = crud.messages.send_personal_message(
                db,
                sender_id=current_user.id,
                data=msg_data,
                is_read=receiver_online  # ✅ auto seen kalau online
            )

            # Broadcast message baru
            await manager.broadcast(channel, {
                "type": "message",
                "message": serialize_personal(msg)
            })

            # ✅ KIRIM NOTIF GLOBAL KE RECEIVER
            await manager.broadcast(
                f"notif_{int(with_user)}",
                {
                    "type": "message",
                    "message": serialize_personal(msg),
                }
            )

            
            # ✅ Jika receiver online, langsung broadcast read
            if receiver_online:
                await manager.broadcast(channel, {
                    "type": "read",
                    "reader_id": int(with_user),
                    "sender_id": current_user.id
                })

    except WebSocketDisconnect:
        print("🔌 Disconnected:", current_user.id)
        manager.disconnect(websocket)

    except Exception as e:
        print("❌ WS Error:", e)
        manager.disconnect(websocket)

    finally:
        db.close()
        print("✅ DB closed")
# ---------------------------
# WS ROOM (group)
# URL: ws://host/ws/room?token=...&room_id=123
# ---------------------------
@router.websocket("/room")
async def ws_room(websocket: WebSocket):
    
    token = websocket.query_params.get("token")
    room_id = websocket.query_params.get("room_id")
    
    if not token or not room_id:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        return

    db = SessionLocal()
    try:
        current_user = get_user_from_token(token, db)
    except Exception:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        db.close()
        return

    channel = f"room_{room_id}"
    await manager.connect(websocket, channel)

    # Send history
    try:
        history = crud.messages.get_room_messages(db, int(room_id))
        await websocket.send_json({
            "type": "history", 
            "messages": [serialize_room(m) for m in history]
        })
    except Exception:
        await websocket.send_json({"type": "history", "messages": []})

    try:
        while True:
            data = await websocket.receive_json()
            text = data.get("message", "").strip()
            if not text:
                continue

            # Save message
            class MessageData:
                def __init__(self, room_id, message):
                    self.room_id = room_id
                    self.message = message
            
            msg_data = MessageData(int(room_id), text)
            msg = crud.send_room_message(db, user_id=current_user.id, data=msg_data)
            
            out = serialize_room(msg)
            await manager.broadcast(channel, {"type": "message", "message": out})
            
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception:
        manager.disconnect(websocket)
    finally:
        db.close()


# ---------------------------
# WS TEAM (task_id)
# URL: ws://host/ws/team?token=...&task_id=123
# ---------------------------
@router.websocket("/team")
async def ws_team(websocket: WebSocket):
    
    token = websocket.query_params.get("token")
    task_id = websocket.query_params.get("task_id")
    
    if not token or not task_id:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        return

    db = SessionLocal()
    try:
        current_user = get_user_from_token(token, db)
    except Exception:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        db.close()
        return

    channel = f"team_{task_id}"
    await manager.connect(websocket, channel)

    # Send history
    try:
        history = crud.messages.get_team_messages(db, int(task_id))
        await websocket.send_json({
            "type": "history", 
            "messages": [serialize_team(m) for m in history]
        })
    except Exception:
        await websocket.send_json({"type": "history", "messages": []})

    try:
        while True:
            data = await websocket.receive_json()
            text = data.get("message", "").strip()
            if not text:
                continue

            class MessageData:
                def __init__(self, task_id, message):
                    self.task_id = task_id
                    self.message = message
            
            msg_data = MessageData(int(task_id), text)
            msg = crud.send_team_message(db, user_id=current_user.id, data=msg_data)
            
            out = serialize_team(msg)
            await manager.broadcast(channel, {"type": "message", "message": out})
            
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception:
        manager.disconnect(websocket)
    finally:
        db.close()


# ---------------------------
# Serializers
# ---------------------------
def serialize_personal(msg):
    return {
        "id": msg.id,
        "sender_id": msg.sender_id,
        "receiver_id": msg.receiver_id,
        "message": msg.message,
        "created_at": msg.created_at.isoformat() if msg.created_at else None,
        "is_read": msg.is_read,  # ✅ PENTING!
        "sender": {
            "id": msg.sender.id,
            "fullname": msg.sender.fullname
        } if hasattr(msg, 'sender') and msg.sender else None,
        "receiver": {
            "id": msg.receiver.id,
            "fullname": msg.receiver.fullname
        } if hasattr(msg, 'receiver') and msg.receiver else None,
    }

def serialize_room(m):
    return {
        "id": m.id,
        "user_id": m.user_id,
        "room_id": m.room_id,
        "message": m.message,
        "created_at": m.created_at.isoformat() if hasattr(m.created_at, 'isoformat') else str(m.created_at)
    }

def serialize_team(m):
    return {
        "id": m.id,
        "user_id": m.user_id,
        "task_id": m.task_id,
        "message": m.message,
        "created_at": m.created_at.isoformat() if hasattr(m.created_at, 'isoformat') else str(m.created_at)
    }