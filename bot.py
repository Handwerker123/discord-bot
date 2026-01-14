import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} ist online!")

@bot.event
async def on_member_join(member):
    # --- Embed Nachricht im Willkommen Channel ---
    willkommen_channel = discord.utils.get(member.guild.text_channels, name="willkommen")

    if willkommen_channel:
        embed = discord.Embed(
            title="👋 Willkommen bei den Handwerkern!",
            description=(
                f"{member.mention}, schön dass du da bist!\n\n"
                "Bitte stelle dich kurz vor und teile deinen **Gamer Namen** mit uns 😊"
            ),
            color=discord.Color.green()
        )
        embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)
        embed.set_footer(text=f"Server: {member.guild.name}")

        await willkommen_channel.send(embed=embed)

    # --- Rolle R5 vergeben ---
    role = discord.utils.get(member.guild.roles, name="R5")
    if role:
        await member.add_roles(role)
    else:
        print("⚠️ Rolle 'R5' wurde nicht gefunden!")

    # --- Private Nachricht an User ---
    try:
        dm_embed = discord.Embed(
            title="👋 Herzlich Willkommen!",
            description=(
                f"Hallo {member.name}!\n\n"
                "Willkommen auf unserem Server **Handwerker**!\n"
                "Schreib kurz in #willkommen deinen Gamer Namen.\n\n"
                "Viel Spaß und gutes Miteinander! ✨"
            ),
            color=discord.Color.blue()
        )

        await member.send(embed=dm_embed)
    except:
        print(f"⚠️ Konnte keine DM an {member.name} senden.")

bot.run("MTQ2MDk3MzgyNDk5OTk0ODM0MA.GqM18o.PFv3MzO6XnT96oO__ARyexNab0U4Jz8Cij508k")


