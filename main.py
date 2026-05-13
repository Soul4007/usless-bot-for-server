import discord
from discord.ext import commands
import os

# Configura los intents obligatorios
intents = discord.Intents.default()
intents.members = True 

bot = commands.Bot(command_prefix="!", intents=intents)

# REEMPLAZA ESTOS NÚMEROS CON LOS TUYOS DE DISCORD
CANAL_VOZ_ID = 1503824694237859893
ROL_A_DAR_ID = 1504113498915995688

@bot.event
async def on_ready():
    print(f"Bot conectado exitosamente como {bot.user}")

@bot.event
async def on_voice_state_update(member, before, after):
    # Detecta entrada al canal de voz específico
    if after.channel and after.channel.id == CANAL_VOZ_ID:
        if before.channel is None or before.channel.id != CANAL_VOZ_ID:
            role = member.guild.get_role(ROL_A_DAR_ID)
            if role and role not in member.roles:
                await member.add_roles(role)

# Lee el Token de forma segura desde las variables de entorno de la nube
bot.run(os.getenv("DISCORD_TOKEN"))
