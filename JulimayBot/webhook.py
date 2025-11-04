from fastapi import FastAPI, Request
import uvicorn
from aiogram import Bot

BOT_TOKEN = "8443648555:AAF6Zxho3HuRExAiSeMtyalV7-1ZC5p_0Wc"
bot = Bot(token=BOT_TOKEN)

app = FastAPI()

@app.post("/crypto-webhook")
async def crypto_webhook(req: Request):
    data = await req.json()
    print("Получили webhook от Crypto Pay:", data)
    
    # проверяем, что счет оплачен
    invoice = data.get("invoice")
    if invoice and invoice.get("status") == "paid":
        payload = invoice.get("payload")
        if payload:
            user_id, pay_username, amount_stars = payload.split("|")
            user_id = int(user_id)
            amount_stars = int(amount_stars)
            # отправляем сообщение пользователю, что он получил звёзды
            await bot.send_message(user_id, f"✅ Счёт #{invoice['invoice_id']} оплачен! Вы получили {amount_stars}⭐️")
    
    return {"ok": True}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)