from pyrogram import Client, filters
import os

API_ID = 21680958      # isi dengan api id kamu
API_HASH = "1efb3f668181200b37eaaa9a6777d54b"
BOT_TOKEN = "8126367544:AAE_WoU6baGVl6GlZM_uswzkYN7yq0e0nmE"

bot = Client("bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@bot.on_message(filters.command("start"))
async def start(client, message):
    await message.reply(
        "Halo! Tekan /create untuk membuat session string."
    )

@bot.on_message(filters.command("create"))
async def generate(client, message):
    await message.reply(
        "Masukkan nomor Telegram kamu dengan format internasional.\n\nContoh: +628xxxx"
    )

    # Step menunggu nomor
    nomor = await client.listen(message.chat.id)

    await message.reply("Kirim kode OTP yang dikirim Telegram.")

    # Step menunggu OTP
    otp = await client.listen(message.chat.id)

    # Membuat client sementara untuk generate session
    temp = Client(
        "temp",
        api_id=API_ID,
        api_hash=API_HASH,
        phone_number=nomor.text
    )

    await temp.connect()
    try:
        await temp.sign_in(nomor.text, otp.text)
    except:
        await message.reply("OTP salah atau expired.")
        await temp.disconnect()
        return

    session_string = await temp.export_session_string()
    await message.reply(
        f"Berhasil!\n\n`{session_string}`\n\nSimpan baik-baik session string ini.",
        quote=True
    )

    await temp.disconnect()

bot.run()
