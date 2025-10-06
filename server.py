from fastapi import FastAPI, Request

app = FastAPI()

@app.post("/api/GoGift/webhook")
async def recieve_webhook(request: Request):
    payload = await request.json()
    print("Webhook received",payload)
    return{"message":"Webhook received successfully"}

@app.get("/")
def root():
    return {"message":"Server Running"}