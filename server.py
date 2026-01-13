from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# чтобы работало даже если html открыт отдельно / с другого порта
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["*"],
)

class GateReq(BaseModel):
    password: str

SECRET = "Hello, Kyzylorda"  # пароль ТОЛЬКО на сервере

@app.post("/api/gate")
def gate(req: GateReq):
    return {"ok": req.password == SECRET}
