import discord
from discord.ext import commands, tasks
from aiohttp import web
import asyncio
import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(
    filename='discord.log',
    encoding='utf-8',
    mode='w'
)

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(
    command_prefix='$$',
    intents=intents
)

async def health_check(request):
    return web.Response(text="Bot online!")


async def start_web_server():
    app = web.Application()
    app.router.add_get("/", health_check)

    runner = web.AppRunner(app)
    await runner.setup()

    port = int(os.getenv("PORT", 10000))

    site = web.TCPSite(
        runner,
        "0.0.0.0",
        port
    )

    await site.start()

    print(f"Servidor web rodando na porta {port}")

@tasks.loop(minutes=5)
async def heartbeat():
    print("Bot funcionando normalmente.")

@bot.event
async def on_ready():
    print(f"Funcionando dahora, {bot.user.name}")

    if not heartbeat.is_running():
        heartbeat.start()

@bot.command()
async def ping(ctx):
    await ctx.send("pong")


@bot.command()
@commands.has_permissions(administrator=True)
async def say(ctx, canal: discord.TextChannel, *, mensagem):
    limite = 2000

    for i in range(0, len(mensagem), limite):
        parte = mensagem[i:i + limite]
        await canal.send(parte)

async def main():
    await start_web_server()
    await bot.start(token)


asyncio.run(main())