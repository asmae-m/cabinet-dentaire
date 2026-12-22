from flask import Flask, request, send_file
import urllib.parse, os

app = Flask(__name__)
NUMERO_WHATSAPP = "212654097694"
LIEN_MAPS = "https://maps.app.goo.gl/cqshFpv3DBsVXDZz9?g_st=aw"

def get_photo(mot):
    for f in os.listdir("."):
        if mot in f.lower() and f.endswith((".jpg", ".jpeg", ".png", ".jfif", ".webp")):
            return f
    return None

@app.route('/photo/<mot>')
def photo(mot):
    f = get_photo(mot)
    if f:
        return send_file(f)
    return "Photo non trouvée", 404

@app.route('/')
def home():
    return f"""
    <html><head><title>Cabinet Dentaire Dr. ELAZZOUZI NADA</title>
    <style>
        body{{font-family: Arial; margin:0; background:#fdf2f8; text-align:center}}
        .header{{background:#e7548a; color:white; padding:40px}}
        .card{{background:white; margin:20px auto; padding:20px; width:85%; border-radius:15px; box-shadow: 0 0 10px #ccc}}
        .btn{{background:#e7548a; color:white; padding:15px 30px; text-decoration:none; border-radius:10px; font-size:18px; display:inline-block}}
        .btn-wa{{background:#25D366; color:white; padding:15px 25px; text-decoration:none; border-radius:50px; font-size:18px; display:inline-block}}
        .btn-maps{{background:#FF5722; color:white; padding:15px 25px; text-decoration:none; border-radius:50px; font-size:18px; display:inline-block}}
        img{{width:100%; border-radius:15px; margin-bottom:10px}}
    </style></head>
    <body>
        <div class="header"><h1>Cabinet Dentaire Dr. ELAZZOUZI NADA</h1><p>Votre sourire, notre priorité !</p></div>
        <div class="card">
            <img src="/photo/tbiba">
            <h2>Dr. ELAZZOUZI NADA</h2>
            <p>Chirurgien-Dentiste</p>
            <img src="/photo/cabinet">
            <h2>Notre Cabinet</h2>
            <h2>Nos Services</h2>
            <p>Nettoyage & Detartrage</p>
            <p>Blanchiment</p>
            <p>Soin des caries</p>
            <p>Orthodontie</p>
            <p>Implants dentaires</p>
            <br><a class="btn" href="/rendez-vous">Prendre Rendez-vous</a><br><br>
            <a class="btn-wa" href="https://wa.me/{NUMERO_WHATSAPP}?text=Salam, bghit nakhod rendez-vous">WhatsApp: 06 54 09 76 94</a><br><br>
            <a class="btn-maps" href="{LIEN_MAPS}">Voir sur Google Maps</a><br><br>
            <a href="/liste">Voir les rendez-vous</a>
        </div>
        <p>Localisation | 06 54 09 76 94 | Lun - Sam: 9h a 19h</p>
    </body></html>
    """

@app.route('/rendez-vous', methods=['GET', 'POST'])
def rdv():
    if request.method == 'POST':
        nom = request.form['nom']; tel = request.form['tel']; date = request.form['date']; service = request.form['service']
        msg = urllib.parse.quote(f"Salam, ana {nom}, bghit rendez-vous le {date} pour {service} chez Dr. ELAZZOUZI NADA. Tel: {tel}")
        link = f"https://wa.me/{NUMERO_WHATSAPP}?text={msg}"
        return f"<div style='text-align:center; margin-top:50px; font-family:Arial;'><h1 style='color:green;'>Merci {nom} !</h1><a href='{link}' style='background:#25D366; color:white; padding:15px 25px; text-decoration:none; border-radius:10px;'>Envoyer sur WhatsApp</a><br><br><a href='/'>Retour</a></div>"
    return """
    <html><body style="font-family:Arial; text-align:center; background:#fdf2f8;">
    <h1>Prendre Rendez-vous</h1>
    <form method="POST" style="background:white; width:85%; max-width:400px; margin:auto; padding:20px; border-radius:15px;">
        Nom: <br><input type="text" name="nom" required style="width:90%; padding:10px;"><br><br>
        Telephone: <br><input type="text" name="tel" required style="width:90%; padding:10px;"><br><br>
        Date: <br><input type="date" name="date" required style="width:90%; padding:10px;"><br><br>
        Service: <br><select name="service" style="width:90%; padding:10px;"><option>Nettoyage</option><option>Blanchiment</option><option>Soin des caries</option><option>Orthodontie</option><option>Implants dentaires</option></select><br><br>
        <button style="background:#e7548a; color:white; padding:12px 25px; border:none; border-radius:8px;">Confirmer</button>
    </form><br><a href="/">Retour</a></body></html>
    """

@app.route('/liste')
def liste():
    return "<h1 style='text-align:center;'>Les rendez-vous se font par WhatsApp</h1><center><a href='/'>Retour</a></center>"

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
