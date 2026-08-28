import os
import sys
import time
import subprocess

# Auto-installation des dépendances manquantes au démarrage
REQUIRED_PACKAGES = ["requests", "colorama", "pyfiglet"]

def auto_install_requirements():
    for package in REQUIRED_PACKAGES:
        try:
            __import__(package)
        except ImportError:
            print(f"[+] Installation automatique du module manquant : {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])

auto_install_requirements()

import requests
import pyfiglet
from colorama import init, Fore, Style

# Initialisation de colorama
init(autoreset=True)

# Couleurs pour l'effet arc-en-ciel sur le mot TANKACHI
RAINBOW_COLORS = [
    Fore.RED,
    Fore.LIGHTRED_EX,
    Fore.YELLOW,
    Fore.LIGHTYELLOW_EX,
    Fore.GREEN,
    Fore.LIGHTGREEN_EX,
    Fore.CYAN,
    Fore.LIGHTCYAN_EX,
    Fore.BLUE,
    Fore.LIGHTBLUE_EX,
    Fore.MAGENTA,
    Fore.LIGHTMAGENTA_EX
]

def make_rainbow_text(text):
    """Colorie chaque caractère de TANKACHI en arc-en-ciel."""
    colored_result = ""
    color_index = 0
    for char in text:
        if char in ["\n", "\r", " "]:
            colored_result += char
        else:
            color = RAINBOW_COLORS[color_index % len(RAINBOW_COLORS)]
            colored_result += Style.BRIGHT + color + char
            color_index += 1
    return colored_result + Style.RESET_ALL

def print_banner():
    """Affiche la bannière avec TANKACHI en multicolore et le reste en vert."""
    figlet_text = pyfiglet.figlet_format("TANKACHI", font="standard")
    rainbow_tankachi = make_rainbow_text(figlet_text)
    
    print(Fore.GREEN + Style.BRIGHT + "==========================================================================")
    print(rainbow_tankachi, end="")
    print(Fore.GREEN + Style.BRIGHT + "              [ RGPD & DATA LEAK CLEANER ]")
    print(Fore.GREEN + Style.BRIGHT + "                      BY TANKACHI")
    print(Fore.GREEN + Style.BRIGHT + "==========================================================================" + Style.RESET_ALL)

# Base locale d'adresses DPO/Privacy
DPO_DATABASE = {
    # --- Réseaux Sociaux & Messageries ---
    "adobe": "privacy@adobe.com",
    "canva": "privacy@canva.com",
    "deezer": "privacy@deezer.com",
    "linkedin": "privacy@linkedin.com",
    "twitter": "privacy@twitter.com",
    "x": "privacy@twitter.com",
    "wattpad": "privacy@wattpad.com",
    "facebook": "privacy@facebook.com",
    "instagram": "privacy@instagram.com",
    "snapchat": "dpo@snap.com",
    "tiktok": "privacy@tiktok.com",
    "discord": "privacy@discord.com",
    "reddit": "privacy@reddit.com",
    "telegram": "dpo@telegram.org",
    "pinterest": "privacy@pinterest.com",
    "twitch": "privacy@twitch.tv",
    "whatsapp": "privacy@whatsapp.com",
    "tumblr": "privacy@tumblr.com",
    "quora": "privacy@quora.com",
    "viber": "dpo@viber.com",
    "line": "line_privacy_office@linecorp.com",
    "signal": "privacy@signal.org",
    "mastodon": "privacy@joinmastodon.org",
    "threads": "privacy@instagram.com",

    # --- Gaming & Plateformes ---
    "steam": "questions@valvesoftware.com",
    "valve": "questions@valvesoftware.com",
    "epicgames": "privacy@epicgames.com",
    "epic games": "privacy@epicgames.com",
    "roblox": "privacy@roblox.com",
    "playstation": "siee.dpo@sony.com",
    "sony": "siee.dpo@sony.com",
    "xbox": "privacy@microsoft.com",
    "microsoft": "privacy@microsoft.com",
    "nintendo": "privacypolicy@nintendo.fr",
    "ubisoft": "privacy@ubisoft.com",
    "ea": "privacy@ea.com",
    "electronic arts": "privacy@ea.com",
    "riotgames": "privacy@riotgames.com",
    "riot games": "privacy@riotgames.com",
    "blizzard": "privacy@blizzard.com",
    "activision": "privacy@activision.com",
    "nexusmods": "support@nexusmods.com",
    "gog": "privacy@gog.com",

    # --- Streaming, Musique & Médias ---
    "spotify": "privacy@spotify.com",
    "netflix": "privacy@netflix.com",
    "soundcloud": "dataprotection@soundcloud.com",
    "dailymotion": "dpo@dailymotion.com",
    "deezer": "privacy@deezer.com",
    "youtube": "privacy@google.com",
    "google": "privacy@google.com",
    "disneyplus": "privacy@disney.com",
    "disney": "privacy@disney.com",
    "crunchyroll": "privacy@crunchyroll.com",
    "vimeo": "privacy@vimeo.com",
    "primevideo": "privacypolicy@amazon.com",
    "tidal": "privacy@tidal.com",
    "apple": "dpo@apple.com",

    # --- Productivité, Cloud, Dev & Webmaster ---
    "dropbox": "privacy@dropbox.com",
    "duolingo": "privacy@duolingo.com",
    "trello": "privacy@atlassian.com",
    "atlassian": "privacy@atlassian.com",
    "notion": "privacy@makenotion.com",
    "evernote": "privacy@evernote.com",
    "zoom": "privacy@zoom.us",
    "slack": "privacy@slack.com",
    "github": "privacy@github.com",
    "gitlab": "dpo@gitlab.com",
    "bitbucket": "privacy@atlassian.com",
    "wordpress": "dpo@automattic.com",
    "wix": "privacy@wix.com",
    "shopify": "privacy@shopify.com",
    "ovh": "cil@ovh.net",
    "hostinger": "gdpr@hostinger.com",
    "ionos": "dpo@ionos.fr",
    "pythonanywhere": "privacy@pythonanywhere.com",
    "vercel": "privacy@vercel.com",
    "netlify": "privacy@netlify.com",

    # --- E-commerce, Voyage & Services ---
    "amazon": "privacypolicy@amazon.com",
    "ebay": "privacy@ebay.com",
    "ubereats": "privacy@uber.com",
    "uber": "privacy@uber.com",
    "airbnb": "dpo@airbnb.com",
    "booking": "dataprotectionoffice@booking.com",
    "vinted": "dpo@vinted.com",
    "aliexpress": "privacy@alibaba-inc.com",
    "alibaba": "privacy@alibaba-inc.com",
    "deliveroo": "dpo@deliveroo.com",
    "blablacar": "dataprotection@blablacar.com",
    "paypal": "dpo@paypal.com",
    "stripe": "privacy@stripe.com",
    "revolut": "dpo@revolut.com",
    "n26": "privacy@n26.com",
    "fnac": "dpo@fnacdarty.com",
    "darty": "dpo@fnacdarty.com",
    "cdiscount": "informatique-et-libertes@cdiscount.com",
    "leboncoin": "dpo@scmfrance.fr",
    "shein": "privacy@shein.com",
    "temu": "privacy@temu.com",
    "zalando": "privacy@zalando.de"
}

def clear_screen():
    """Nettoie l'écran du terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def check_leaks(email):
    """Interroge l'API XposedOrNot pour lister les fuites."""
    print(Fore.YELLOW + f"\n[*] Scan des fuites pour {email} en cours...")
    url = f"https://api.xposedornot.com/v1/check-email/{email}"
    
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if "breaches" in data and data["breaches"]:
                breaches = data["breaches"][0] if isinstance(data["breaches"][0], list) else data["breaches"]
                return breaches
        return []
    except Exception as e:
        print(Fore.RED + f"[!] Erreur lors de la connexion à l'API : {e}")
        return []

def print_rgpd_template(user_email, target_dpo, service_name):
    """Affiche le modèle de mail et le contact DPO."""
    print(Fore.CYAN + f"\n--------------------------------------------------")
    print(Fore.WHITE + f"Service concerné : {service_name.upper()}")
    print(Fore.YELLOW + f" Contact DPO à joindre : {target_dpo}")
    print(Fore.CYAN + f"--------------------------------------------------")
    print(Fore.WHITE + "Modèle de mail à copier/coller :\n")
    
    template = f"""Objet : Demande d'effacement de données personnelles (Art. 17 RGPD)

Madame, Monsieur,

Conformément à l'article 17 du Règlement Général sur la Protection des Données (RGPD), je vous demande l'effacement définitif et complet de toutes mes données personnelles associées à l'adresse e-mail : {user_email}.

Merci de me confirmer la suppression effective sous un délai maximal de 30 jours.

Cordialement,
{user_email}"""
    
    print(Fore.LIGHTBLACK_EX + template)

def main():
    while True:
        clear_screen()
        print_banner()
        
        target_user_email = input(Fore.WHITE + "Veuillez saisir l'adresse e-mail à vérifier : ").strip()

        if target_user_email:
            leaks = check_leaks(target_user_email)

            if not leaks:
                print(Fore.GREEN + "\n[+] Aucune fuite détectée pour cet e-mail !")
            else:
                print(Fore.RED + f"\n[!] ATTENTION : {len(leaks)} fuite(s) de données trouvée(s) :")
                for leak in leaks:
                    print(Fore.LIGHTRED_EX + f"  - {leak}")

                print("\n" + "=" * 50)
                print(Fore.CYAN + "PROCÉDURE DE SUPPRESSION RECOMMANDÉE")
                print("=" * 50)

                found_dpo = False
                for leak in leaks:
                    leak_lower = leak.lower()
                    if leak_lower in DPO_DATABASE:
                        dpo_mail = DPO_DATABASE[leak_lower]
                        print_rgpd_template(target_user_email, dpo_mail, leak)
                        found_dpo = True

                if not found_dpo:
                    print(Fore.YELLOW + "\nAucun contact DPO direct trouvé dans la base locale pour ces services.")
                    print(Fore.WHITE + "Conseil : Cherchez la rubrique 'Politique de confidentialité' ou le contact DPO sur le site du service concerné.")

        print("\n" + "=" * 50)
        choice = input(Fore.WHITE + "Souhaitez-vous scanner une autre adresse e-mail ? (o/n) : ").strip().lower()
        if choice != 'o':
            print(Fore.GREEN + "\nMerci d'avoir utilisé mon programme, à bientôt ! N'hésite pas à regarder ce que j'ai d'autre comme programmes.")
            time.sleep(5)
            sys.exit(0)

if __name__ == "__main__":
    main()