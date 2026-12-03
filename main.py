import discord
from discord.ext import commands
from discord import app_commands
import os

TOKEN = os.getenv("DISCORD_TOKEN")
# Metti il tuo token in Render -> Environment -> DISCORD_TOKEN

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

# ========== 100 COMANDI RP ==========
# Ogni comando = 1 pannello diverso

COMANDI = [
    # CITTADINANZA - 1-15
    ("cittadinanza", "Richiedi Cittadinanza", "🇮🇹"),
    ("documenti", "Richiedi Documenti", "🪪"),
    ("carta-identita", "Carta d'Identità", "🪪"),
    ("passaporto", "Passaporto", "🛂"),
    ("patente", "Patente di Guida", "🚗"),
    ("residenza", "Residenza", "🏠"),
    ("codice-fiscale", "Codice Fiscale", "🧾"),
    ("nascita", "Certificato Nascita", "👶"),
    ("matrimonio", "Matrimonio", "💍"),
    ("divorzio", "Divorzio", "💔"),
    ("nome", "Cambio Nome", "✏️"),
    ("cognome", "Cambio Cognome", "✏️"),
    ("adozione", "Adozione", "👨‍👩‍👧"),
    ("morte", "Certificato Morte", "⚰️"),
    ("visto", "Visto / Permesso", "🛃"),
    # PORTO ARMI - 16-30
    ("porto-armi", "Porto d'Armi", "🔫"),
    ("porto-armi-caccia", "Porto Armi Caccia", "🦌"),
    ("porto-armi-difesa", "Porto Armi Difesa", "🛡️"),
    ("porto-armi-sportivo", "Porto Armi Sportivo", "🎯"),
    ("licenza-armi", "Licenza Armi", "📜"),
    ("rinnovo-armi", "Rinnovo Porto Armi", "🔄"),
    ("denuncia-armi", "Denuncia Armi", "🚨"),
    ("compra-arma", "Compra Arma", "🛒"),
    ("vendi-arma", "Vendi Arma", "💰"),
    ("deposito-armi", "Deposito Armi", "🔒"),
    ("poligono", "Poligono di Tiro", "🎯"),
    ("corso-armi", "Corso Armi", "📚"),
    ("visita-armi", "Visita Medica Armi", "🩺"),
    ("fedina", "Fedina Penale", "📋"),
    ("nulla-osta", "Nulla Osta Armi", "✅"),
    # LAVORO - 31-45
    ("lavoro", "Trova Lavoro", "💼"),
    ("polizia", "Diventa Poliziotto", "👮"),
    ("carabinieri", "Diventa Carabiniere", "🫡"),
    ("medico", "Diventa Medico", "👨‍⚕️"),
    ("avvocato", "Diventa Avvocato", "⚖️"),
    ("giudice", "Diventa Giudice", "🧑‍⚖️"),
    ("meccanico", "Diventa Meccanico", "🔧"),
    ("tassista", "Diventa Tassista", "🚕"),
    ("pompiere", "Diventa Pompiere", "🚒"),
    ("giornalista", "Diventa Giornalista", "📰"),
    ("insegnante", "Diventa Insegnante", "👩‍🏫"),
    ("cuoco", "Diventa Cuoco", "👨‍🍳"),
    ("barista", "Diventa Barista", "☕"),
    ("imprenditore", "Diventa Imprenditore", "💰"),
    ("disoccupato", "Sussidio Disoccupato", "📉"),
    # AUTO / MOTO - 46-60
    ("auto", "Compra Auto", "🚗"),
    ("moto", "Compra Moto", "🏍️"),
    ("immatricolazione", "Immatricolazione", "📄"),
    ("bollo", "Paga Bollo", "🧾"),
    ("assicurazione", "Assicurazione", "🛡️"),
    ("revisione", "Revisione Auto", "🔧"),
    ("multa", "Paga Multa", "🚨"),
    ("incidenti", "Denuncia Incidente", "💥"),
    ("furto-auto", "Denuncia Furto Auto", "🚔"),
    ("targa", "Targa Personalizzata", "🔢"),
    ("noleggio", "Noleggio Auto", "🔑"),
    ("vendita-auto", "Vendi Auto", "💸"),
    ("officina", "Officina", "🛠️"),
    ("carrozzeria", "Carrozzeria", "🎨"),
    ("benzina", "Benzina / Diesel", "⛽"),
    # CASA / BANCA - 61-75
    ("casa", "Compra Casa", "🏠"),
    ("affitto", "Affitta Casa", "🔑"),
    ("mutuo", "Mutuo Casa", "🏦"),
    ("banca", "Conto in Banca", "💳"),
    ("bonifico", "Fai Bonifico", "💸"),
    ("prestito", "Chiedi Prestito", "💰"),
    ("deposito", "Deposita Soldi", "🏧"),
    ("prelievo", "Preleva Soldi", "💵"),
    ("investimenti", "Investimenti", "📈"),
    ("tasse", "Paga Tasse", "🧾"),
    ("bollette", "Paga Bollette", "💡"),
    ("negozio", "Apri Negozio", "🏪"),
    ("azienda", "Apri Azienda", "🏢"),
    ("fallimento", "Fallimento", "📉"),
    ("eredita", "Eredità", "📜"),
    # OSPEDALE / SCUOLA / ALTRO - 76-100
    ("ospedale", "Ospedale", "🏥"),
    ("visita", "Visita Medica", "🩺"),
    ("ricetta", "Ricetta Medica", "💊"),
    ("farmacia", "Farmacia", "💊"),
    ("ambulanza", "Chiama Ambulanza", "🚑"),
    ("scuola", "Iscriviti a Scuola", "🏫"),
    ("universita", "Università", "🎓"),
    ("esami", "Esami", "📝"),
    ("diploma", "Diploma", "🎓"),
    ("sport", "Palestra / Sport", "🏋️"),
    ("squadra", "Squadra Calcio", "⚽"),
    ("viaggi", "Viaggi / Aerei", "✈️"),
    ("hotel", "Prenota Hotel", "🏨"),
    ("ristorante", "Prenota Ristorante", "🍽️"),
    ("cinema", "Cinema", "🎬"),
    ("telefono", "Telefono / SIM", "📱"),
    ("internet", "Internet / WiFi", "🌐"),
    ("animali", "Animali Domestici", "🐶"),
    ("denuncia", "Fai Denuncia", "🚨"),
    ("segnala", "Segnala Giocatore", "⚠️"),
    ("help", "Aiuto / Tutti i Comandi", "❓"),
    ("info", "Info Server", "ℹ️"),
    ("regole", "Regole Server", "📜"),
    ("staff", "Chiama Staff", "🛠️"),
    ("ticket", "Apri Ticket", "🎫"),
]

# ========== MODAL - IL FORUM CHE SI APRE ==========
class RPModal(discord.ui.Modal, title="Modulo RP"):
    def __init__(self, comando_nome):
        super().__init__(title=f"{comando_nome[:40]}")
        self.comando = comando_nome
        self.add_item(discord.ui.TextInput(label="Nome RP", placeholder="Es: Marco Rossi", required=True))
        self.add_item(discord.ui.TextInput(label="Cognome RP", placeholder="Es: Rossi", required=True))
        self.add_item(discord.ui.TextInput(label="Motivo / Dettagli", placeholder="Scrivi tutto qui...", style=discord.TextStyle.paragraph, required=True))
        self.add_item(discord.ui.TextInput(label="Età RP", placeholder="Es: 25", required=False, max_length=3))
        self.add_item(discord.ui.TextInput(label="Telefono RP", placeholder="Es: 333...", required=False))

    async def on_submit(self, interaction: discord.Interaction):
        embed = discord.Embed(title=f"✅ Richiesta Inviata: {self.comando}", color=0x00ff00)
        embed.add_field(name="👤 Nome", value=self.children[0].value, inline=True)
        embed.add_field(name="👤 Cognome", value=self.children[1].value, inline=True)
        embed.add_field(name="📝 Dettagli", value=self.children[2].value, inline=False)
        embed.add_field(name="🎂 Età", value=self.children[3].value or "Non specificata", inline=True)
        embed.add_field(name="📱 Telefono", value=self.children[4].value or "Non specificato", inline=True)
        embed.add_field(name="📩 Status", value="In attesa di approvazione dallo Staff", inline=False)
        embed.set_footer(text=f"Richiesto da {interaction.user}")
        await interaction.response.send_message(embed=embed, ephemeral=True)

# ========== VIEW - I BOTTONI DEL PANNELLO ==========
class PannelloView(discord.ui.View):
    def __init__(self, nome_comando, pagina=0):
        super().__init__(timeout=None)
        self.nome = nome_comando
        self.pagina = pagina
        # 25 bottoni per pagina = sembra migliaia con le pagine!
        for i in range(20):
            idx = pagina * 20 + i + 1
            btn = discord.ui.Button(label=f"{nome_comando} #{idx}", style=discord.ButtonStyle.primary, custom_id=f"{nome_comando}_{idx}", emoji="📋")
            btn.callback = self.crea_callback(nome_comando, idx)
            self.add_item(btn)
        # Bottoni navigazione
        prev = discord.ui.Button(label="◀️ INDIETRO", style=discord.ButtonStyle.danger)
        prev.callback = self.indietro
        self.add_item(prev)
        nxt = discord.ui.Button(label="AVANTI ▶️", style=discord.ButtonStyle.success)
        nxt.callback = self.avanti
        self.add_item(nxt)
        # Bottone forum
        forum = discord.ui.Button(label="📝 APRI MODULO / FORUM", style=discord.ButtonStyle.secondary)
        forum.callback = self.apri_forum
        self.add_item(forum)
        # Bottone ticket
        ticket = discord.ui.Button(label="🎫 TICKET STAFF", style=discord.ButtonStyle.secondary)
        ticket.callback = self.ticket
        self.add_item(ticket)

    def crea_callback(self, nome, idx):
        async def cb(interaction: discord.Interaction):
            await interaction.response.send_modal(RPModal(f"{nome} - Opzione {idx}"))
        return cb

    async def indietro(self, interaction: discord.Interaction):
        nuova = max(0, self.pagina - 1)
        embed = crea_embed(self.nome, nuova)
        await interaction.response.edit_message(embed=embed, view=PannelloView(self.nome, nuova))

    async def avanti(self, interaction: discord.Interaction):
        embed = crea_embed(self.nome, self.pagina + 1)
        await interaction.response.edit_message(embed=embed, view=PannelloView(self.nome, self.pagina + 1))

    async def apri_forum(self, interaction: discord.Interaction):
        await interaction.response.send_modal(RPModal(self.nome))

    async def ticket(self, interaction: discord.Interaction):
        await interaction.response.send_message("🎫 Ticket creato! Uno staff ti contatterà presto!", ephemeral=True)

def crea_embed(nome, pagina):
    embed = discord.Embed(title=f"🇮🇹 EMILIA RP - {nome.upper()}", description=f"**Pannello {nome}**\nPagina {pagina+1} - Premi un bottone per aprire il forum!\n\n👇 **SCEGLI UN'OPZIONE:**", color=0x0099ff)
    embed.add_field(name="📋 Come funziona", value="1. Premi un bottone\n2. Compila il forum\n3. Invia allo Staff", inline=False)
    embed.set_footer(text="EMILIA RP - BOT | 100 Comandi")
    return embed

# ========== CREA I 100 COMANDI AUTOMATICAMENTE ==========
@bot.event
async def on_ready():
    print(f"✅ BOT ONLINE: {bot.user} - {len(COMANDI)} comandi")
    try:
        synced = await bot.tree.sync()
        print(f"✅ Sincronizzati {len(synced)} comandi")
    except Exception as e:
        print(e)

def crea_comando(nome_comando):
    async def comando_callback(interaction: discord.Interaction):
        embed = crea_embed(nome_comando, 0)
        await interaction.response.send_message(embed=embed, view=PannelloView(nome_comando, 0), ephemeral=False)
    return comando_callback

for nome, descrizione, emoji in COMANDI:
    cmd = app_commands.Command(name=nome, description=f"{emoji} {descrizione}", callback=crea_comando(nome))
    bot.tree.add_command(cmd)

# Comando extra per lista
@bot.tree.command(name="lista", description="📜 Vedi tutti i 100 comandi")
async def lista(interaction: discord.Interaction):
    testo = "\n".join([f"/{n} - {d}" for n, d, e in COMANDI])
    # Discord max 2000 caratteri, dividi
    for i in range(0, len(testo), 1900):
        await interaction.response.send_message(f"```{testo[i:i+1900]}```", ephemeral=True) if i==0 else await interaction.followup.send(f"```{testo[i:i+1900]}```", ephemeral=True)

bot.run(TOKEN)
