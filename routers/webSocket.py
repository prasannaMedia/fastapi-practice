from fastapi import WebSocket, APIRouter

router=APIRouter(
    prefix="/realtime",
    tags=["real-time"]
    
)

@router.websocket("/ws")
async def websocket_endpoint(ws:WebSocket):
    
    await ws.accept()
    while True:
        data=await ws.receive_text()        
        await ws.send_text(f"data:{data}")
