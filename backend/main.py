from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import json
import asyncio
import websockets

app = FastAPI()

@app.get("/")
async def root():
    return {"message" : "Hello world"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    
    # Connect to the external WebSocket feed
    uri = "wss://socket.india.delta.exchange"
    
    try:
        async with websockets.connect(uri) as external_ws:
            # Subscribe to channels
            subscribe_message = {
                "type": "subscribe",
                "payload": {
                    "channels": [
                        {
                            "name": "v2/ticker",
                            "symbols": ["BTCUSD", "ETHUSD"]
                        },
                        {
                            "name": "l2_orderbook",
                            "symbols": ["BTCUSD"]
                        },
                        {
                            "name": "funding_rate",
                            "symbols": ["all"]
                        }
                    ]
                }
            }
            
            # Send subscription
            await external_ws.send(json.dumps(subscribe_message))
            
            # Relay messages from external feed to client
            while True:
                message = await external_ws.recv()
                await websocket.send_text(message)
                
    except WebSocketDisconnect:
        print("Client disconnected")
    except Exception as e:
        print(f"Error: {e}")
        await websocket.close(code=1000)
