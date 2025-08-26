import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv 
import os

load_dotenv()
token = os.getenv('TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='$', intents=intents)

role1 = "The Law"
role2 = "Gamer"

@bot.event
async def on_ready():
    print("{bot.user.name}, Loaded")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if any(role.name == "Gif perms" for role in message.author.roles):
        return  

    if "gif" in message.content.lower():
        await message.delete()


    await bot.process_commands(message)

@bot.command()
async def assign(ctx):
    role = discord.utils.get(ctx.guild.roles, name=role1)
    if role:
        await ctx.author.add_roles(role)

bot.run(token, log_handler=handler, log_level=logging.DEBUG)

git init