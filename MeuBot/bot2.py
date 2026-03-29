import discord
from botlogic import gen_pass

# A variável intents armazena as permissões do bot
Intents = discord.Intents.default()
# Ativar a permissão para ler o conteúdo das mensagens
Intents.message_content = True
# Criar um bot e passar as permissões
Client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Fizemos login como {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$hello'):
        await message.channel.send("Hello!")
    elif message.content.startswith('$bye'):
        await message.channel.send("\U0001f642")
    else:
        await message.channel.send(message.content)
        
gen_pass(15)


async def login()

client.run("")
