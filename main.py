import ssl
import asyncio
import websockets

def make_ssl_context() -> ssl.SSLContext:
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.load_verify_locations("..\\certs\\ca.crt")
    ctx.load_cert_chain(
        certfile="..\\certs\\client.crt",
        keyfile="..\\certs\\client.key"
    )
    ctx.check_hostname = True
    ctx.verify_mode = ssl.CERT_REQUIRED
    return ctx

async def connect():
    ssl_ctx = make_ssl_context()
    uri = "wss://localhost:8765/ws"
    async with websockets.connect(uri, ssl=ssl_ctx) as ws:
        print("Connected to Server B over mTLS!")
        await ws.send("Hello from Server A")
        response = await ws.recv()
        print(f"Server B replied: {response}")

if __name__ == "__main__":
    asyncio.run(connect())
