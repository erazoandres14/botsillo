import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

frases = [
    "«¡Voy a ser el Rey de los Piratas!» — Monkey D. Luffy",
    "«¡Kamehameha!» — Goku",
    "«¡Dattebayo!» — Naruto Uzumaki",
    "«El poder no es voluntad, es el fenómeno de hacer que las cosas sucedan.» — Madara Uchiha",
    "«Si no arriesgas tu vida, no puedes crear un futuro.» — Monkey D. Luffy"
]

@bot.event
async def on_ready():
    print("Bot listo:", bot.user)

@bot.command()
async def frase(ctx):
    await ctx.send(random.choice(frases))

@bot.command()
async def ki(ctx):
    nivel = random.randint(100, 10000)
    await ctx.send(ctx.author.name + ", tu nivel de ki hoy es: **" + str(nivel) + "** ⚡")

@bot.command()
async def ayuda(ctx):
    await ctx.send(
                    "1. ki -> Muestra tu poder actual Saiyan! ☀️\n" 
                    "2. frase -> Frase iconica del personaje 🪏\n"
                    "3. ayuda -> Muestra todos los comandos 🔧"
                )


bot.run("TOKEN")
