import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='sc!', intents=intents)

@bot.event
async def on_ready():
    print(f'Funcionando dahora, {bot.user.name}')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if "sc!ping" in message.content.lower():
        await message.channel.send("pong")

bot.run(token, log_handler=handler, log_level=logging.DEBUG)