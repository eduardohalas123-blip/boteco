import discord
from discord.ext import commands
import random

# ===== CONFIGURAÇÃO =====
intents = discord.Intents.default()
intents.message_content = True  # IMPORTANTE

bot = commands.Bot(command_prefix="!", intents=intents)

# ===== EVENTO DE INÍCIO =====
@bot.event
async def on_ready():
    print(f"🌍 EcoBot conectado como {bot.user}")

# ===== COMANDO IMPACTO =====
@bot.command()
async def impacto(ctx):
    fatos = [
        "🌍 Cerca de 8 milhões de toneladas de plástico vão parar nos oceanos todos os anos.",
        "🔥 As florestas absorvem cerca de 30% do CO₂ emitido no mundo.",
        "💧 Apenas 2,5% da água do planeta é doce.",
        "🐢 Mais de 1 milhão de animais marinhos morrem por causa do plástico por ano.",
        "🌡️ A temperatura global já aumentou mais de 1°C desde a era pré-industrial."
    ]

    await ctx.send(random.choice(fatos))

# ===== COMANDO DESAFIO =====
@bot.command()
async def desafio(ctx):
    desafios = [
        "🌱 Passe 1 dia sem usar plástico descartável.",
        "🚿 Tome um banho de no máximo 5 minutos hoje.",
        "🚲 Use transporte público ou bicicleta hoje.",
        "🍎 Não desperdice comida hoje.",
        "💡 Desligue aparelhos da tomada antes de dormir."
    ]

    await ctx.send(f"🔥 Desafio ecológico:\n{random.choice(desafios)}")

@bot.command()
async def terra_triste(ctx):
    with open('imageeco/terra.jpg', 'rb') as f:
        #Vamos armazenar o arquivo convertido da biblioteca do Discord nesta variável!
        picture = discord.File(f)
    # Podemos então enviar esse arquivo como um parâmetro
    await ctx.send(file=picture)

@bot.command()
async def pegada(ctx):
    await ctx.send("🌍 Vamos calcular sua pegada ecológica básica!")
    await ctx.send("Você usa carro todos os dias? (sim/não)")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        msg1 = await bot.wait_for("message", check=check, timeout=30)
        carro = msg1.content.lower()

        await ctx.send("🚿 Seu banho dura mais de 10 minutos? (sim/não)")
        msg2 = await bot.wait_for("message", check=check, timeout=30)
        banho = msg2.content.lower()

        await ctx.send("♻️ Você recicla com frequência? (sim/não)")
        msg3 = await bot.wait_for("message", check=check, timeout=30)
        recicla = msg3.content.lower()

        pontos = 0

        if carro == "sim":
            pontos += 2
        if banho == "sim":
            pontos += 1
        if recicla == "não":
            pontos += 2

        # Resultado
        if pontos <= 1:
            resultado = "🌱 Parabéns! Seu impacto ambiental é baixo!"
        elif pontos <= 3:
            resultado = "🌍 Seu impacto é moderado. Dá para melhorar!"
        else:
            resultado = "🔥 Seu impacto está alto. Vamos mudar alguns hábitos!"

        await ctx.send(f"📊 Resultado:\n{resultado}")

    except:
        await ctx.send("⏳ Você demorou para responder! Tente novamente com !pegada")

@bot.command()
async def ecopicture(ctx):
    eco_imgs = [
        {
            "nome": "Tigre em Extinção",
            "url": "https://upload.wikimedia.org/wikipedia/commons/5/56/Tiger.50.jpg",
            "mensagem": "🐯 Os tigres estão em perigo! Proteger seus habitats é essencial."
        },
        {
            "nome": "Floresta Tropical",
            "url": "https://upload.wikimedia.org/wikipedia/commons/8/85/Rainforest_Lush_Green.jpg",
            "mensagem": "🌳 Florestas tropicais são vitais para a vida no planeta. Preserve-as!"
        },
        {
            "nome": "Energia Eólica",
            "url": "https://upload.wikimedia.org/wikipedia/commons/7/7f/Wind_turbines_in_Germany.jpg",
            "mensagem": "💨 A energia eólica é limpa e ajuda a reduzir o aquecimento global."
        },
        {
            "nome": "Reciclagem de Plástico",
            "url": "https://upload.wikimedia.org/wikipedia/commons/3/33/Recycling_bin_with_plastic.jpg",
            "mensagem": "♻️ Recicle plástico sempre que possível e ajude a reduzir a poluição."
        },
        {
            "nome": "Oceanos Limpos",
            "url": "https://upload.wikimedia.org/wikipedia/commons/2/2f/Ocean_wave_clear.jpg",
            "mensagem": "🌊 Mantenha os oceanos limpos. Evite jogar lixo em rios e mares."
        }
    ]

    # Escolhe uma imagem aleatória
    eco = random.choice(eco_imgs)

    embed = discord.Embed(
        title=f"🌱 {eco['nome']}",
        description=eco["mensagem"],
        color=discord.Color.green()
    )
    embed.set_image(url=eco["url"])

    await ctx.send(embed=embed)

@bot.command()
async def extincao(ctx):
    especies = [
        {
            "nome": "Foca-monge do Mediterrâneo",
            "url": "https://upload.wikimedia.org/wikipedia/commons/5/5e/Monk_seal.jpg",
            "mensagem": "🐾 A foca-monge está criticamente em perigo devido à pesca e poluição.",
            "solucao": "🌊 Apoie organizações que protegem habitats marinhos e evite poluir os oceanos."
        },
        {
            "nome": "Tartaruga-de-couro",
            "url": "https://upload.wikimedia.org/wikipedia/commons/3/3e/Leatherback_sea_turtle.jpg",
            "mensagem": "🐢 A tartaruga-de-couro corre risco de extinção por pesca acidental e poluição marinha.",
            "solucao": "♻️ Reduza o uso de plásticos e apoie projetos de proteção às tartarugas."
        },
        {
            "nome": "Rinoceronte-de-Java",
            "url": "https://upload.wikimedia.org/wikipedia/commons/0/09/Javan_rhino_%28Rhinoceros_sondaicus%29.jpg",
            "mensagem": "🦏 O rinoceronte-de-Java é uma das espécies mais raras do mundo.",
            "solucao": "🌿 Apoie reservas naturais e campanhas contra caça ilegal."
        },
        {
            "nome": "Gorila-das-montanhas",
            "url": "https://upload.wikimedia.org/wikipedia/commons/6/6b/Gorilla_gorilla_gorilla_2.jpg",
            "mensagem": "🦍 Os gorilas-das-montanhas estão ameaçados por caça e destruição de habitat.",
            "solucao": "🏞️ Contribua para parques e reservas naturais e evite produtos que incentivem o desmatamento."
        },
        {
            "nome": "Arara-azul-grande",
            "url": "https://upload.wikimedia.org/wikipedia/commons/7/7d/Anodorhynchus_hyacinthinus_-_Denkmal_Rio_de_Janeiro.jpg",
            "mensagem": "🦜 A arara-azul-grande é ameaçada pela captura ilegal e perda de habitat.",
            "solucao": "🌱 Apoie projetos de preservação e evite comprar animais exóticos."
        },
        {
            "nome": "Leão-marinho-da-Califórnia",
            "url": "https://upload.wikimedia.org/wikipedia/commons/e/e3/California_Sea_Lion.jpg",
            "mensagem": "🦭 O leão-marinho enfrenta ameaças como pesca e poluição marinha.",
            "solucao": "🌊 Evite poluir praias e rios e apoie a conservação marinha."
        },
        {
            "nome": "Elefante-africano",
            "url": "https://upload.wikimedia.org/wikipedia/commons/3/37/African_Bush_Elephant.jpg",
            "mensagem": "🐘 Caça ilegal e perda de habitat colocam os elefantes em risco.",
            "solucao": "🌿 Não compre produtos de marfim e apoie reservas de proteção a elefantes."
        },
        {
            "nome": "Panda-gigante",
            "url": "https://upload.wikimedia.org/wikipedia/commons/0/0f/Grosser_Panda.JPG",
            "mensagem": "🐼 O panda ainda depende de conservação intensa devido à perda de habitat.",
            "solucao": "🌱 Apoie organizações que protegem florestas de bambu e reservas naturais."
        },
        {
            "nome": "Lêmure-de-cauda-anelada",
            "url": "https://upload.wikimedia.org/wikipedia/commons/1/1e/Lemur_catta.jpg",
            "mensagem": "🐒 A destruição da floresta de Madagascar ameaça os lêmures.",
            "solucao": "🌳 Apoie projetos de reflorestamento e conservação da biodiversidade."
        },
        {
            "nome": "Peixe-boi-da-Amazônia",
            "url": "https://upload.wikimedia.org/wikipedia/commons/0/0d/Trichechus_inunguis_1.jpg",
            "mensagem": "🐋 O peixe-boi da Amazônia é vulnerável à caça e à poluição.",
            "solucao": "💧 Preserve rios limpos e apoie áreas protegidas na Amazônia."
        }
    ]

    especie = random.choice(especies)

    embed = discord.Embed(
        title=f"🌿 {especie['nome']}",
        description=f"{especie['mensagem']}\n\n💡 **Como ajudar:** {especie['solucao']}",
        color=discord.Color.red()
    )
    embed.set_image(url=especie["url"])

    await ctx.send(embed=embed)



# ===== RODAR BOT =====
bot.run("")
