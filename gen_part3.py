import json

def e(name, t, cost, cur, link):
    return {"name": name, "type": t, "cost": cost, "currency": cur, "link": link}
def s(id_, name, cat, amount, alts, cur="$"):
    return {"id": id_, "name": name, "category": cat,
            "subscriptionCost": {"period": "monthly", "amount": amount, "currency": cur},
            "alternatives": alts}
FREE = "free"; ONE = "one-time"

data = [
  # ─── COMMUNICATION ───────────────────────────────────
  s("zoom-pro","Zoom Pro","Communication",15.99,[e("Google Meet",FREE,0,"$","https://meet.google.com/"),e("Jitsi Meet",FREE,0,"$","https://meet.jit.si/"),e("BigBlueButton",FREE,0,"$","https://bigbluebutton.org/")]),
  s("slack-pro","Slack Pro","Communication",8.75,[e("Discord",FREE,0,"$","https://discord.com/"),e("Mattermost",FREE,0,"$","https://mattermost.com/"),e("Rocket.Chat",FREE,0,"$","https://rocket.chat/")]),
  s("ms-teams","Microsoft Teams Essentials","Communication",4.00,[e("Element/Matrix",FREE,0,"$","https://element.io/"),e("Jitsi",FREE,0,"$","https://meet.jit.si/"),e("Rocket.Chat",FREE,0,"$","https://rocket.chat/")]),
  s("discord-nitro","Discord Nitro","Communication",9.99,[e("Discord Free",FREE,0,"$","https://discord.com/"),e("Revolt.chat",FREE,0,"$","https://revolt.chat/"),e("Guilded",FREE,0,"$","https://www.guilded.gg/")]),
  s("telegram-premium","Telegram Premium","Communication",4.99,[e("Telegram Free",FREE,0,"$","https://telegram.org/"),e("Signal",FREE,0,"$","https://signal.org/"),e("Element",FREE,0,"$","https://element.io/")]),
  s("webex","Cisco Webex","Communication",25.00,[e("Jitsi Meet",FREE,0,"$","https://meet.jit.si/"),e("Google Meet",FREE,0,"$","https://meet.google.com/"),e("BigBlueButton",FREE,0,"$","https://bigbluebutton.org/")]),
  s("ringcentral","RingCentral Core","Communication",30.00,[e("Jitsi Meet",FREE,0,"$","https://meet.jit.si/"),e("Google Meet",FREE,0,"$","https://meet.google.com/"),e("3CX Free",FREE,0,"$","https://www.3cx.com/")]),
  s("lark","Lark Standard","Communication",12.00,[e("Discord",FREE,0,"$","https://discord.com/"),e("Rocket.Chat",FREE,0,"$","https://rocket.chat/"),e("Mattermost",FREE,0,"$","https://mattermost.com/")]),
  # ─── SECURITY ────────────────────────────────────────
  s("nordvpn","NordVPN","Security",4.49,[e("Proton VPN Free",FREE,0,"$","https://protonvpn.com/"),e("Windscribe 10GB",FREE,0,"$","https://windscribe.com/"),e("Mullvad",ONE,5,"€","https://mullvad.net/")]),
  s("expressvpn","ExpressVPN","Security",12.95,[e("Proton VPN Free",FREE,0,"$","https://protonvpn.com/"),e("Windscribe",FREE,0,"$","https://windscribe.com/"),e("Wireguard Self-host",FREE,0,"$","https://www.wireguard.com/")]),
  s("surfshark","Surfshark Starter","Security",2.49,[e("Proton VPN Free",FREE,0,"$","https://protonvpn.com/"),e("Windscribe",FREE,0,"$","https://windscribe.com/"),e("WARP by Cloudflare",FREE,0,"$","https://one.one.one.one/")]),
  s("malwarebytes","Malwarebytes Premium","Security",3.75,[e("Windows Defender",FREE,0,"$","https://www.microsoft.com/security"),e("ClamAV",FREE,0,"$","https://www.clamav.net/"),e("Malwarebytes Free",FREE,0,"$","https://www.malwarebytes.com/")]),
  s("bitwarden-prem","Bitwarden Premium","Security",0.83,[e("Bitwarden Free",FREE,0,"$","https://bitwarden.com/"),e("KeePassXC",FREE,0,"$","https://keepassxc.org/"),e("Proton Pass",FREE,0,"$","https://proton.me/pass")]),
  s("dashlane","Dashlane Premium","Security",4.99,[e("Bitwarden",FREE,0,"$","https://bitwarden.com/"),e("KeePassXC",FREE,0,"$","https://keepassxc.org/"),e("Proton Pass",FREE,0,"$","https://proton.me/pass")]),
  s("keeper","Keeper Security","Security",4.92,[e("Bitwarden",FREE,0,"$","https://bitwarden.com/"),e("KeePassXC",FREE,0,"$","https://keepassxc.org/"),e("Vaultwarden",FREE,0,"$","https://github.com/dani-garcia/vaultwarden")]),
  s("norton360","Norton 360 Standard","Security",4.17,[e("Windows Defender",FREE,0,"$","https://www.microsoft.com/security"),e("ClamAV",FREE,0,"$","https://www.clamav.net/"),e("Avast Free",FREE,0,"$","https://www.avast.com/")]),
  s("mcafee","McAfee Total Protection","Security",4.99,[e("Windows Defender",FREE,0,"$","https://www.microsoft.com/security"),e("Malwarebytes Free",FREE,0,"$","https://www.malwarebytes.com/"),e("ClamAV",FREE,0,"$","https://www.clamav.net/")]),
  s("1password-teams","1Password Teams","Security",4.00,[e("Vaultwarden",FREE,0,"$","https://github.com/dani-garcia/vaultwarden"),e("Bitwarden",FREE,0,"$","https://bitwarden.com/"),e("Passbolt",FREE,0,"$","https://www.passbolt.com/")]),
  # ─── DEVELOPMENT ─────────────────────────────────────
  s("github-team","GitHub Team","Development",4.00,[e("GitLab Free",FREE,0,"$","https://gitlab.com/"),e("Gitea",FREE,0,"$","https://about.gitea.com/"),e("Codeberg",FREE,0,"$","https://codeberg.org/")]),
  s("gitlab-prem","GitLab Premium","Development",29.00,[e("GitLab Free",FREE,0,"$","https://gitlab.com/"),e("Gitea",FREE,0,"$","https://about.gitea.com/"),e("Forgejo",FREE,0,"$","https://forgejo.org/")]),
  s("jetbrains","JetBrains All Products","Development",24.90,[e("VS Code",FREE,0,"$","https://code.visualstudio.com/"),e("Neovim",FREE,0,"$","https://neovim.io/"),e("Eclipse",FREE,0,"$","https://www.eclipse.org/")]),
  s("postman","Postman Basic","Development",14.00,[e("Insomnia Free",FREE,0,"$","https://insomnia.rest/"),e("Hoppscotch",FREE,0,"$","https://hoppscotch.io/"),e("Thunder Client",FREE,0,"$","https://www.thunderclient.com/")]),
  s("vercel-pro","Vercel Pro","Development",20.00,[e("Netlify Free",FREE,0,"$","https://www.netlify.com/"),e("Cloudflare Pages",FREE,0,"$","https://pages.cloudflare.com/"),e("GitHub Pages",FREE,0,"$","https://pages.github.com/")]),
  s("linear-team","Linear Standard","Development",8.00,[e("Plane",FREE,0,"$","https://plane.so/"),e("Taiga",FREE,0,"$","https://taiga.io/"),e("Trello",FREE,0,"$","https://trello.com/")]),
  s("datadog","DataDog Infrastructure","Development",15.00,[e("Prometheus+Grafana",FREE,0,"$","https://prometheus.io/"),e("Netdata",FREE,0,"$","https://www.netdata.cloud/"),e("Zabbix",FREE,0,"$","https://www.zabbix.com/")]),
  s("sentry","Sentry Team","Development",26.00,[e("GlitchTip",FREE,0,"$","https://glitchtip.com/"),e("Highlight.io",FREE,0,"$","https://highlight.io/"),e("Bugsink",FREE,0,"$","https://www.bugsink.com/")]),
  s("cloudflare-teams","Cloudflare Teams","Development",6.00,[e("Nginx+Certbot",FREE,0,"$","https://letsencrypt.org/"),e("Caddy",FREE,0,"$","https://caddyserver.com/"),e("Traefik",FREE,0,"$","https://traefik.io/")]),
  s("netlify-pro","Netlify Pro","Development",19.00,[e("Netlify Free",FREE,0,"$","https://www.netlify.com/"),e("GitHub Pages",FREE,0,"$","https://pages.github.com/"),e("Cloudflare Pages",FREE,0,"$","https://pages.cloudflare.com/")]),
  s("railway","Railway Pro","Development",20.00,[e("Fly.io Free",FREE,0,"$","https://fly.io/"),e("Render Free",FREE,0,"$","https://render.com/"),e("Oracle Cloud Free",FREE,0,"$","https://www.oracle.com/cloud/free/")]),
  s("planetscale","PlanetScale Scaler","Development",39.00,[e("Supabase Free",FREE,0,"$","https://supabase.com/"),e("Neon Free",FREE,0,"$","https://neon.tech/"),e("TiDB Serverless",FREE,0,"$","https://tidbcloud.com/")]),
  s("supabase","Supabase Pro","Development",25.00,[e("Supabase Free",FREE,0,"$","https://supabase.com/"),e("Appwrite",FREE,0,"$","https://appwrite.io/"),e("PocketBase",FREE,0,"$","https://pocketbase.io/")]),
  # ─── EDUCATION ───────────────────────────────────────
  s("skillshare","Skillshare Premium","Education",13.99,[e("YouTube Tutorials",FREE,0,"$","https://youtube.com/"),e("MIT OpenCourseWare",FREE,0,"$","https://ocw.mit.edu/"),e("freeCodeCamp",FREE,0,"$","https://www.freecodecamp.org/")]),
  s("udemy-plan","Udemy Personal Plan","Education",19.99,[e("Coursera Audit",FREE,0,"$","https://www.coursera.org/"),e("edX Free",FREE,0,"$","https://www.edx.org/"),e("Khan Academy",FREE,0,"$","https://www.khanacademy.org/")]),
  s("duolingo-plus","Duolingo Plus","Education",6.99,[e("Duolingo Free",FREE,0,"$","https://www.duolingo.com/"),e("Anki",FREE,0,"$","https://apps.ankiweb.net/"),e("Clozemaster",FREE,0,"$","https://www.clozemaster.com/")]),
  s("masterclass","MasterClass","Education",15.00,[e("YouTube",FREE,0,"$","https://youtube.com/"),e("Coursera Free",FREE,0,"$","https://www.coursera.org/"),e("TED Talks",FREE,0,"$","https://www.ted.com/")]),
  s("brilliant","Brilliant Premium","Education",13.49,[e("Khan Academy",FREE,0,"$","https://www.khanacademy.org/"),e("3Blue1Brown",FREE,0,"$","https://youtube.com/@3blue1brown"),e("MIT OCW",FREE,0,"$","https://ocw.mit.edu/")]),
  s("pluralsight","Pluralsight","Education",29.00,[e("freeCodeCamp",FREE,0,"$","https://www.freecodecamp.org/"),e("The Odin Project",FREE,0,"$","https://www.theodinproject.com/"),e("CS50",FREE,0,"$","https://cs50.harvard.edu/")]),
  s("linkedin-learning","LinkedIn Learning","Education",39.99,[e("YouTube Tutorials",FREE,0,"$","https://youtube.com/"),e("Coursera Free",FREE,0,"$","https://www.coursera.org/"),e("Khan Academy",FREE,0,"$","https://www.khanacademy.org/")]),
  s("codecademy-pro","Codecademy Pro","Education",17.49,[e("freeCodeCamp",FREE,0,"$","https://www.freecodecamp.org/"),e("The Odin Project",FREE,0,"$","https://www.theodinproject.com/"),e("CS50",FREE,0,"$","https://cs50.harvard.edu/")]),
  s("coursera-plus","Coursera Plus","Education",59.00,[e("edX Free Audit",FREE,0,"$","https://www.edx.org/"),e("Khan Academy",FREE,0,"$","https://www.khanacademy.org/"),e("MIT OCW",FREE,0,"$","https://ocw.mit.edu/")]),
  # ─── GAMING ──────────────────────────────────────────
  s("xbox-game-pass","Xbox Game Pass Ultimate","Gaming",19.99,[e("Epic Free Games",FREE,0,"$","https://www.epicgames.com/store/"),e("Steam Free-to-Play",FREE,0,"$","https://store.steampowered.com/"),e("GOG Galaxy",FREE,0,"$","https://www.gog.com/")]),
  s("ps-plus","PlayStation Plus Essential","Gaming",9.99,[e("Epic Free Games",FREE,0,"$","https://www.epicgames.com/store/"),e("PlayStation Free-to-Play",FREE,0,"$","https://www.playstation.com/"),e("Itch.io Free",FREE,0,"$","https://itch.io/")]),
  s("ea-play","EA Play","Gaming",5.99,[e("Epic Free Games",FREE,0,"$","https://www.epicgames.com/store/"),e("Steam F2P",FREE,0,"$","https://store.steampowered.com/"),e("Itch.io",FREE,0,"$","https://itch.io/")]),
  s("nintendo-online","Nintendo Switch Online","Gaming",3.99,[e("Itch.io Free",FREE,0,"$","https://itch.io/"),e("OpenEmu",FREE,0,"$","https://openemu.org/"),e("RetroArch",FREE,0,"$","https://www.retroarch.com/")]),
  s("nvidia-now","NVIDIA GeForce NOW Priority","Gaming",9.99,[e("Steam Remote Play",FREE,0,"$","https://store.steampowered.com/"),e("Parsec Free",FREE,0,"$","https://parsec.app/"),e("Moonlight Free",FREE,0,"$","https://moonlight-stream.org/")]),
  s("shadow-gaming","Shadow Gaming PC","Gaming",29.99,[e("Parsec Free",FREE,0,"$","https://parsec.app/"),e("Steam Link",FREE,0,"$","https://store.steampowered.com/"),e("Moonlight",FREE,0,"$","https://moonlight-stream.org/")]),
  # ─── READING / FINANCE / UTILITIES ───────────────────
  s("kindle-unlimited","Kindle Unlimited","Reading",11.99,[e("Open Library",FREE,0,"$","https://openlibrary.org/"),e("Project Gutenberg",FREE,0,"$","https://www.gutenberg.org/"),e("Standard Ebooks",FREE,0,"$","https://standardebooks.org/")]),
  s("scribd","Scribd","Reading",11.99,[e("Open Library",FREE,0,"$","https://openlibrary.org/"),e("Project Gutenberg",FREE,0,"$","https://www.gutenberg.org/"),e("Libby",FREE,0,"$","https://libbyapp.com/")]),
  s("medium","Medium Membership","Reading",5.00,[e("Substack Free",FREE,0,"$","https://substack.com/"),e("Dev.to",FREE,0,"$","https://dev.to/"),e("Hashnode",FREE,0,"$","https://hashnode.com/")]),
  s("ynab","YNAB","Finance",14.99,[e("ActualBudget",FREE,0,"$","https://actualbudget.org/"),e("Firefly III",FREE,0,"$","https://www.firefly-iii.org/"),e("GNUCash",FREE,0,"$","https://www.gnucash.org/")]),
  s("quickbooks","QuickBooks Simple Start","Finance",30.00,[e("Wave",FREE,0,"$","https://www.waveapps.com/"),e("GNUCash",FREE,0,"$","https://www.gnucash.org/"),e("Akaunting",FREE,0,"$","https://akaunting.com/")]),
  s("freshbooks","FreshBooks Lite","Finance",19.00,[e("Wave",FREE,0,"$","https://www.waveapps.com/"),e("Invoice Ninja",FREE,0,"$","https://www.invoiceninja.com/"),e("Akaunting",FREE,0,"$","https://akaunting.com/")]),
  s("cleanmymac","CleanMyMac X","Utilities",9.99,[e("OnyX",FREE,0,"$","https://www.titanium-software.fr/"),e("BleachBit",FREE,0,"$","https://www.bleachbit.org/"),e("Disk Diag",ONE,9.99,"$","https://apps.apple.com/")]),
  s("alfred","Alfred Powerpack","Utilities",3.75,[e("Raycast Free",FREE,0,"$","https://www.raycast.com/"),e("ueli",FREE,0,"$","https://ueli.app/"),e("Launchy",FREE,0,"$","https://www.launchy.net/")]),
  s("pdf-expert","PDF Expert","Utilities",4.17,[e("Okular",FREE,0,"$","https://okular.kde.org/"),e("PDF24",FREE,0,"$","https://www.pdf24.org/"),e("LibreOffice Draw",FREE,0,"$","https://www.libreoffice.org/")]),
  s("fantastical","Fantastical Premium","Utilities",4.99,[e("Google Calendar",FREE,0,"$","https://calendar.google.com/"),e("Thunderbird Calendar",FREE,0,"$","https://www.thunderbird.net/"),e("Proton Calendar",FREE,0,"$","https://proton.me/calendar")]),
  s("setapp","Setapp","Utilities",9.99,[e("Individual apps",FREE,0,"$","https://alternativeto.net/"),e("Open Source alternatives",FREE,0,"$","https://opensource.com/"),e("Homebrew apps",FREE,0,"$","https://brew.sh/")]),
  s("istat-menus","iStatMenus","Utilities",9.99,[e("Stats (Mac)",FREE,0,"$","https://github.com/exelban/stats"),e("Activity Monitor",FREE,0,"$","https://support.apple.com/"),e("htop",FREE,0,"$","https://htop.dev/")]),
  # ─── EMAIL ───────────────────────────────────────────
  s("gsuite","Google Workspace Starter","Email",6.00,[e("ProtonMail Free",FREE,0,"$","https://proton.me/mail"),e("Tutanota Free",FREE,0,"$","https://tuta.com/"),e("Zoho Mail Free",FREE,0,"$","https://www.zoho.com/mail/")]),
  s("proton-plus","Proton Mail Plus","Email",4.99,[e("Proton Mail Free",FREE,0,"$","https://proton.me/mail"),e("Tutanota",FREE,0,"$","https://tuta.com/"),e("SimpleLogin",FREE,0,"$","https://simplelogin.io/")]),
  s("superhuman","Superhuman","Email",30.00,[e("Thunderbird",FREE,0,"$","https://www.thunderbird.net/"),e("Proton Mail",FREE,0,"$","https://proton.me/mail"),e("Evolution",FREE,0,"$","https://wiki.gnome.org/Apps/Evolution")]),
  s("fastmail","Fastmail","Email",3.00,[e("ProtonMail Free",FREE,0,"$","https://proton.me/mail"),e("Tutanota Free",FREE,0,"$","https://tuta.com/"),e("Zoho Mail",FREE,0,"$","https://www.zoho.com/mail/")]),
  s("hey-email","HEY Email","Email",12.00,[e("Proton Mail Free",FREE,0,"$","https://proton.me/mail"),e("Tutanota",FREE,0,"$","https://tuta.com/"),e("Thunderbird",FREE,0,"$","https://www.thunderbird.net/")]),
  # ─── CLOUD / HOSTING ─────────────────────────────────
  s("icloud-plus","iCloud+ 50GB","Cloud",0.99,[e("Google Drive 15GB",FREE,0,"$","https://drive.google.com/"),e("Mega 20GB",FREE,0,"$","https://mega.io/"),e("Proton Drive",FREE,0,"$","https://proton.me/drive")]),
  s("backblaze","Backblaze Personal","Cloud",9.00,[e("Duplicati",FREE,0,"$","https://www.duplicati.com/"),e("Restic",FREE,0,"$","https://restic.net/"),e("Borg Backup",FREE,0,"$","https://www.borgbackup.org/")]),
  s("heroku","Heroku Basic","Hosting",5.00,[e("Fly.io Free",FREE,0,"$","https://fly.io/"),e("Railway Free",FREE,0,"$","https://railway.app/"),e("Render Free",FREE,0,"$","https://render.com/")]),
  s("digitalocean","DigitalOcean Droplet","Hosting",6.00,[e("Oracle Free VPS",FREE,0,"$","https://www.oracle.com/cloud/free/"),e("Google Cloud Free",FREE,0,"$","https://cloud.google.com/free"),e("Hetzner",ONE,4,"€","https://www.hetzner.com/")]),
  s("wpengine","WP Engine Starter","Hosting",25.00,[e("Coolify",FREE,0,"$","https://coolify.io/"),e("Dokku",FREE,0,"$","https://dokku.com/"),e("WordPress.com Free",FREE,0,"$","https://wordpress.com/")]),
]

with open("part3.json","w",encoding="utf-8") as f:
    json.dump(data,f,ensure_ascii=False,indent=2)
print(f"Part 3: {len(data)} apps")
