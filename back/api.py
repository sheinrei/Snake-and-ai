from fastapi import FastAPI, WebSocket
from q_learning import choose_action


app = FastAPI()

@app.websocket("/ws/snake")
async def snake_socket(websocket: WebSocket):
    await websocket.accept()

    while True:
        command = await websocket.receive_text()

        if command == "STEP":
            state = command[state]
            action = choose_action(state, False, True)

            await websocket.send_json({
                "action": "LEFT",
                "score": 12
            })