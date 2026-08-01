import websockets
import asyncio

client_list = {}


async def broadcast(message):
    for client in client_list:
        await client.send(message)


async def handler(websocket):
    try:
        username = await websocket.recv()
        client_list[websocket] = username

        welcome_msg = f"--- {username} joined the chat ---"
        print(welcome_msg)
        await broadcast(welcome_msg)

        async for message in websocket:
            formatted_message = f"[{username}]: {message}"
            print(formatted_message)
            await broadcast(formatted_message)

    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        if websocket in client_list:
            leaving_user = client_list.pop(websocket)
            leave_msg = f"--- {leaving_user} left the chat ---"
            print(leave_msg)
            await broadcast(leave_msg)


async def main():
    async with websockets.serve(handler, "localhost", 8000):
        print("Server started...")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
