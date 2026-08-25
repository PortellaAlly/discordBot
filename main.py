import discord
from discord.ext import commands, tasks
import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='$$', intents=intents)

# Heartbeat task to indicate the bot is running
@tasks.loop(minutes=2)
async def heartbeat():
    print("Bot funcionando normalmente.")

@bot.event
async def on_ready():
    print(f'Funcionando dahora, {bot.user.name}')
    
    if not heartbeat.is_running():
        heartbeat.start()

@bot.command()
async def ping(ctx):
    await ctx.send(f"pong")

@bot.command()
@commands.has_permissions(administrator=True)
async def say(ctx, canal: discord.TextChannel, *, mensagem):
    limite = 2000

    for i in range(0, len(mensagem), limite):
        parte = mensagem[i:i + limite]
        await canal.send(parte)

bot.run(token, log_handler=handler, log_level=logging.DEBUG)