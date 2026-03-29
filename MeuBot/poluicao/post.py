import discord 
from discord.ext import commands
import os
import random
import token

#inicio do bot

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="&", intents=intents)
@bot.command
async def question():
    while True:
        novidade = str(input("O que você gostaria saber sobre poluição?"))
        if novidade == 'o que é poluição?'or "O que é poluição?":
            print('É a introdução de agentes que desgastam o meio ambiente')
        elif novidade == 'Fato' or 'fato':
            rand = random.randint(1, 4)
            if rand == int(1):
                print("O plástico é feito de petróleo")
            elif rand == int(2):
                print("O país menos poluído é Bahamas")
            elif rand == int(3):
                print("Tem uma ilha feita de lixo no Atlântico")
            elif rand == int(4):
                print("O resíduo que contém gordura não pode ir para o lixo seco")
        
        elif novidade == 'dicas' or 'Dicas':
            dicas = random.randint(1, 3)
            if dicas == 1:
                print('separe o lixo, mesmo de forma simples')
            elif dicas == 2:
                print('Não desperdiçe água')
            elif dicas == 3:
                print('Não polua os rios')
        elif novidade == "fechar" or "Fechar":
            break
        
#comando do bot
@bot.event
async def on_ready():
    print(f'Logado como {bot.user} (ID: {bot.user.id}) ')
    print('o bot está pronto')
    
@bot.command
async def ajuda():
    print('O bot está pronto para ajudar voçê')
    

bot.run(token.TOKEN)

        
        