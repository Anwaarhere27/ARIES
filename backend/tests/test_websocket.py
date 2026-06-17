import asyncio
import json
import websockets


SESSION_ID = "20e1d206-480e-49e2-a8fa-29f7223177ca"


async def test_ws():
    uri = f"ws://127.0.0.1:8000/ws/interview/{SESSION_ID}"

    async with websockets.connect(uri) as websocket:
        first_message = await websocket.recv()
        print("FIRST MESSAGE:")
        print(first_message)

        await websocket.send(json.dumps({
            "type": "answer",
            "answer": "I have experience building FastAPI applications, LLM systems, RAG pipelines, and deploying AI services into production."
        }))

        response = await websocket.recv()
        print("SECOND MESSAGE:")
        print(response)


asyncio.run(test_ws())