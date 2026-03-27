import json

def e(name, type_, cost, currency, link):
    return {"name": name, "type": type_, "cost": cost, "currency": currency, "link": link}

def s(id_, name, cat, amount, alternatives, currency="$"):
    return {"id": id_, "name": name, "category": cat, "subscriptionCost": {"period": "monthly", "amount": amount, "currency": currency}, "alternatives": alternatives}

data = [
    # ─── DESIGN ───────────────────────────────────────────────
    s("adobe-photoshop","Adobe Photoshop","Design",22.99,[e("Affinity Photo","one-time",69.99,"$","https://affinity.serif.com/photo/"),e("Photopea","free",0,"$","https://www.photopea.com/"),e("GIMP","free",0,"$","https://www.gimp.org/"),e("Krita","free",0,"$","https://krita.org/")]),
    s("adobe-illustrator","Adobe Illustrator","Design",22.99,[e("Affinity Designer","one-time",69.99,"$","https://affinity.serif.com/designer/"),e("Inkscape","free",0,"$","https://inkscape.org/"),e("Vectornator","free",0,"$","https://www.vectornator.io/")]),
    s("adobe-indesign","Adobe InDesign","Design",22.99,[e("Affinity Publisher","one-time",69.99,"$","https://affinity.serif.com/publisher/"),e("Scribus","free",0,"$","https://www.scribus.net/"),e("QuarkXPress","one-time",399,"$","https://www.quark.com/")]),
    s("canva-pro","Canva Pro","Design",14.99,[e("Canva Free","free",0,"$","https://canva.com/"),e("Pixlr X","free",0,"$","https://pixlr.com/"),e("Penpot","free",0,"$","https://penpot.app/"),e("Gravit Designer","free",0,"$","https://www.designer.io/")]),
    s("figma-pro","Figma Professional","Design",15.00,[e("Penpot","free",0,"$","https://penpot.app/"),e("Figma Starter","free",0,"$","https://figma.com/"),e("Lunacy","free",0,"$","https://icons8.com/lunacy")]),
    s("sketch","Sketch","Design",9.00,[e("Figma Free","free",0,"$","https://figma.com/"),e("Penpot","free",0,"$","https://penpot.app/"),e("Lunacy","free",0,"$","https://icons8.com/lunacy")]),
    s("adobe-xd","Adobe XD","Design",9.99,[e("Penpot","free",0,"$","https://penpot.app/"),e("Figma","free",0,"$","https://figma.com/"),e("Framer","free",0,"$","https://framer.com/")]),
    s("adobe-lightroom","Adobe Lightroom","Design",9.99,[e("Darktable","free",0,"$","https://www.darktable.org/"),e("RawTherapee","free",0,"$","https://rawtherapee.com/"),e("Luminar Neo","one-time",79,"$","https://skylum.com/luminar")]),
    s("snagit","Snagit","Design",62.99,[e("ShareX","free",0,"$","https://getsharex.com/"),e("Flameshot","free",0,"$","https://flameshot.org/"),e("Greenshot","free",0,"$","https://getgreenshot.org/")]),
    s("picsart-gold","PicsArt Gold","Design",4.66,[e("GIMP","free",0,"$","https://www.gimp.org/"),e("Photopea","free",0,"$","https://www.photopea.com/"),e("Krita","free",0,"$","https://krita.org/")]),

    # ─── VIDEO ────────────────────────────────────────────────
    s("adobe-premiere","Adobe Premiere Pro","Video",22.99,[e("DaVinci Resolve","free",0,"$","https://www.blackmagicdesign.com/products/davinciresolve"),e("Kdenlive","free",0,"$","https://kdenlive.org/"),e("OpenShot","free",0,"$","https://www.openshot.org/"),e("CapCut","free",0,"$","https://www.capcut.com/")]),
    s("adobe-after-effects","Adobe After Effects","Video",22.99,[e("DaVinci Fusion","free",0,"$","https://www.blackmagicdesign.com/products/davinciresolve"),e("Natron","free",0,"$","https://natrongithub.github.io/"),e("Blender VSE","free",0,"$","https://www.blender.org/")]),
    s("screenflow","ScreenFlow","Video",12.00,[e("OBS Studio","free",0,"$","https://obsproject.com/"),e("Kdenlive","free",0,"$","https://kdenlive.org/"),e("Shotcut","free",0,"$","https://shotcut.org/")]),
    s("camtasia","Camtasia","Video",33.25,[e("OBS Studio","free",0,"$","https://obsproject.com/"),e("ShareX","free",0,"$","https://getsharex.com/"),e("Kdenlive","free",0,"$","https://kdenlive.org/")]),
    s("final-cut-pro-sub","Final Cut Pro","Video",4.99,[e("DaVinci Resolve","free",0,"$","https://www.blackmagicdesign.com/products/davinciresolve"),e("iMovie","free",0,"$","https://www.apple.com/imovie/"),e("Kdenlive","free",0,"$","https://kdenlive.org/")]),
    s("vimeo-pro","Vimeo Pro","Video",20.00,[e("YouTube","free",0,"$","https://youtube.com/"),e("PeerTube","free",0,"$","https://joinpeertube.org/"),e("Dailymotion","free",0,"$","https://www.dailymotion.com/")]),

    # ─── MUSIC ────────────────────────────────────────────────
    s("spotify","Spotify Premium","Music",11.99,[e("YouTube Music Free","free",0,"$","https://music.youtube.com/"),e("Deezer Free","free",0,"$","https://www.deezer.com/"),e("FreeTube","free",0,"$","https://freetubeapp.io/"),e("Tidal Free","free",0,"$","https://tidal.com/")]),
    s("apple-music","Apple Music","Music",10.99,[e("YouTube Music Free","free",0,"$","https://music.youtube.com/"),e("Spotify Free","free",0,"$","https://spotify.com/"),e("VLC + Local Files","free",0,"$","https://www.videolan.org/")]),
    s("tidal","Tidal HiFi","Music",11.00,[e("Spotify Free","free",0,"$","https://spotify.com/"),e("YouTube Music","free",0,"$","https://music.youtube.com/"),e("Deezer Free","free",0,"$","https://www.deezer.com/")]),
    s("soundcloud-go","SoundCloud Go+","Music",9.99,[e("SoundCloud Free","free",0,"$","https://soundcloud.com/"),e("Bandcamp","free",0,"$","https://bandcamp.com/"),e("YouTube Music","free",0,"$","https://music.youtube.com/")]),
    s("ableton-suite","Ableton Live Suite","Music",79.99,[e("LMMS","free",0,"$","https://lmms.io/"),e("Ardour","free",0,"$","https://ardour.org/"),e("Audacity","free",0,"$","https://www.audacityteam.org/"),e("Cakewalk","free",0,"$","https://www.bandlab.com/products/cakewalk")]),

    # ─── ENTERTAINMENT ────────────────────────────────────────
    s("netflix","Netflix Standard","Entertainment",15.49,[e("Stremio","free",0,"$","https://www.stremio.com/"),e("Tubi","free",0,"$","https://tubitv.com/"),e("Pluto TV","free",0,"$","https://pluto.tv/"),e("Crackle","free",0,"$","https://www.crackle.com/")]),
    s("disney-plus","Disney+","Entertainment",8.00,[e("Stremio","free",0,"$","https://www.stremio.com/"),e("Tubi","free",0,"$","https://tubitv.com/"),e("Plex","free",0,"$","https://www.plex.tv/")]),
    s("hbo-max","HBO Max","Entertainment",15.99,[e("Tubi","free",0,"$","https://tubitv.com/"),e("Stremio","free",0,"$","https://www.stremio.com/"),e("Crackle","free",0,"$","https://www.crackle.com/")]),
    s("hulu","Hulu","Entertainment",17.99,[e("Tubi","free",0,"$","https://tubitv.com/"),e("Pluto TV","free",0,"$","https://pluto.tv/"),e("Peacock Free","free",0,"$","https://www.peacocktv.com/")]),
    s("amazon-prime-video","Amazon Prime Video","Entertainment",8.99,[e("Tubi","free",0,"$","https://tubitv.com/"),e("Stremio","free",0,"$","https://www.stremio.com/"),e("Pluto TV","free",0,"$","https://pluto.tv/")]),
    s("youtube-premium","YouTube Premium","Entertainment",13.99,[e("FreeTube","free",0,"$","https://freetubeapp.io/"),e("NewPipe","free",0,"$","https://newpipe.net/"),e("uBlock Origin","free",0,"$","https://ublockorigin.com/")]),
    s("curiosity-stream","Curiosity Stream","Entertainment",4.99,[e("YouTube","free",0,"$","https://youtube.com/"),e("Documentary Heaven","free",0,"$","https://documentaryheaven.com/"),e("Tubi Documentaries","free",0,"$","https://tubitv.com/")]),
    s("crunchyroll","Crunchyroll Premium","Entertainment",9.99,[e("9anime","free",0,"$","https://9anime.to/"),e("Zoro.to","free",0,"$","https://zoro.to/"),e("Aniwatch","free",0,"$","https://aniwatch.to/")]),

    # ─── PRODUCTIVITY ─────────────────────────────────────────
    s("microsoft-365","Microsoft 365 Personal","Productivity",9.99,[e("LibreOffice","free",0,"$","https://www.libreoffice.org/"),e("Google Docs","free",0,"$","https://docs.google.com/"),e("OnlyOffice","free",0,"$","https://www.onlyoffice.com/"),e("WPS Office Free","free",0,"$","https://www.wps.com/")]),
    s("notion-plus","Notion Plus","Productivity",10.00,[e("Obsidian","free",0,"$","https://obsidian.md/"),e("AppFlowy","free",0,"$","https://www.appflowy.io/"),e("Logseq","free",0,"$","https://logseq.com/"),e("Joplin","free",0,"$","https://joplinapp.org/")]),
    s("evernote-pro","Evernote Professional","Productivity",14.99,[e("Joplin","free",0,"$","https://joplinapp.org/"),e("Obsidian","free",0,"$","https://obsidian.md/"),e("Standard Notes","free",0,"$","https://standardnotes.com/"),e("Notion Free","free",0,"$","https://notion.so/")]),
    s("jira","Jira Standard","Productivity",8.15,[e("Plane","free",0,"$","https://plane.so/"),e("Taiga","free",0,"$","https://taiga.io/"),e("Linear Free","free",0,"$","https://linear.app/"),e("Trello Free","free",0,"$","https://trello.com/")]),
    s("todoist-pro","Todoist Pro","Productivity",5.00,[e("TickTick Free","free",0,"$","https://ticktick.com/"),e("Tasks.org","free",0,"$","https://tasks.org/"),e("Microsoft To Do","free",0,"$","https://todo.microsoft.com/")]),
    s("monday","Monday.com Basic","Productivity",9.00,[e("Trello Free","free",0,"$","https://trello.com/"),e("Asana Free","free",0,"$","https://asana.com/"),e("Planka","free",0,"$","https://planka.app/"),e("Nextcloud","free",0,"$","https://nextcloud.com/")]),
    s("asana","Asana Premium","Productivity",13.49,[e("Trello Free","free",0,"$","https://trello.com/"),e("Plane","free",0,"$","https://plane.so/"),e("Basecamp Personal","free",0,"$","https://basecamp.com/")]),
    s("clickup","ClickUp Unlimited","Productivity",7.00,[e("Plane","free",0,"$","https://plane.so/"),e("Trello","free",0,"$","https://trello.com/"),e("Linear Free","free",0,"$","https://linear.app/")]),
    s("onenote-365","OneNote 365","Productivity",9.99,[e("Joplin","free",0,"$","https://joplinapp.org/"),e("Obsidian","free",0,"$","https://obsidian.md/"),e("Zettlr","free",0,"$","https://www.zettlr.com/")]),
    s("1password","1Password","Productivity",2.99,[e("Bitwarden","free",0,"$","https://bitwarden.com/"),e("KeePassXC","free",0,"$","https://keepassxc.org/"),e("Passbolt","free",0,"$","https://www.passbolt.com/")]),
    s("lastpass","LastPass Premium","Productivity",3.00,[e("Bitwarden","free",0,"$","https://bitwarden.com/"),e("KeePassXC","free",0,"$","https://keepassxc.org/"),e("Proton Pass","free",0,"$","https://proton.me/pass")]),
    s("dropbox-plus","Dropbox Plus","Productivity",11.99,[e("Nextcloud","free",0,"$","https://nextcloud.com/"),e("Syncthing","free",0,"$","https://syncthing.net/"),e("ProtonDrive","free",0,"$","https://proton.me/drive")]),
    s("google-one","Google One 100GB","Productivity",2.99,[e("Nextcloud (Self-host)","free",0,"$","https://nextcloud.com/"),e("Proton Drive","free",0,"$","https://proton.me/drive"),e("Mega 20GB Free","free",0,"$","https://mega.io/")]),

    # ─── AI ───────────────────────────────────────────────────
    s("chatgpt-plus","ChatGPT Plus","AI",20.00,[e("Claude Free","free",0,"$","https://claude.ai/"),e("Gemini Free","free",0,"$","https://gemini.google.com/"),e("LM Studio (Local)","free",0,"$","https://lmstudio.ai/"),e("Ollama","free",0,"$","https://ollama.ai/")]),
    s("github-copilot","GitHub Copilot","AI",10.00,[e("Codeium","free",0,"$","https://codeium.com/"),e("Supermaven","free",0,"$","https://supermaven.com/"),e("TabNine Free","free",0,"$","https://www.tabnine.com/"),e("Continue Dev","free",0,"$","https://continue.dev/")]),
    s("midjourney","Midjourney","AI",30.00,[e("Stable Diffusion (Local)","free",0,"$","https://stability.ai/"),e("Fooocus","free",0,"$","https://github.com/lllyasviel/Fooocus"),e("ComfyUI","free",0,"$","https://github.com/comfyanonymous/ComfyUI"),e("Automatic1111","free",0,"$","https://github.com/AUTOMATIC1111/stable-diffusion-webui")]),
    s("claude-pro","Claude Pro","AI",20.00,[e("ChatGPT Free","free",0,"$","https://chat.openai.com/"),e("Gemini Free","free",0,"$","https://gemini.google.com/"),e("LM Studio","free",0,"$","https://lmstudio.ai/")]),
    s("gemini-advanced","Gemini Advanced","AI",19.99,[e("ChatGPT Free","free",0,"$","https://chat.openai.com/"),e("Claude Free","free",0,"$","https://claude.ai/"),e("Mistral Le Chat","free",0,"$","https://chat.mistral.ai/")]),
    s("jasper-ai","Jasper AI","AI",49.00,[e("ChatGPT Free","free",0,"$","https://chat.openai.com/"),e("Claude Free","free",0,"$","https://claude.ai/"),e("Writesonic Free","free",0,"$","https://writesonic.com/")]),
    s("runway-ml","Runway ML","AI",15.00,[e("Stable Diffusion","free",0,"$","https://stability.ai/"),e("ComfyUI","free",0,"$","https://github.com/comfyanonymous/ComfyUI"),e("Deforum","free",0,"$","https://deforum.github.io/")]),
    s("adobe-firefly","Adobe Firefly","AI",9.99,[e("FLUX (Local)","free",0,"$","https://github.com/black-forest-labs/flux"),e("Stable Diffusion","free",0,"$","https://stability.ai/"),e("Ideogram Free","free",0,"$","https://ideogram.ai/")]),
    s("grammarly-premium","Grammarly Premium","AI",12.00,[e("LanguageTool Free","free",0,"$","https://languagetool.org/"),e("Hemingway Editor","free",0,"$","https://hemingwayapp.com/"),e("ProWritingAid Free","free",0,"$","https://prowritingaid.com/")]),
    s("notion-ai","Notion AI","AI",10.00,[e("Obsidian + Ollama","free",0,"$","https://obsidian.md/"),e("AppFlowy","free",0,"$","https://www.appflowy.io/"),e("Logseq","free",0,"$","https://logseq.com/")]),

    # ─── COMMUNICATION ────────────────────────────────────────
    s("zoom-pro","Zoom Pro","Communication",15.99,[e("Google Meet","free",0,"$","https://meet.google.com/"),e("Jitsi Meet","free",0,"$","https://meet.jit.si/"),e("BigBlueButton","free",0,"$","https://bigbluebutton.org/"),e("Element (Matrix)","free",0,"$","https://element.io/")]),
    s("slack-pro","Slack Pro","Communication",8.75,[e("Discord","free",0,"$","https://discord.com/"),e("Mattermost","free",0,"$","https://mattermost.com/"),e("Zulip","free",0,"$","https://zulip.com/"),e("Rocket.Chat","free",0,"$","https://rocket.chat/")]),
    s("microsoft-teams","Microsoft Teams Essentials","Communication",4.00,[e("Element / Matrix","free",0,"$","https://element.io/"),e("Jitsi Meet","free",0,"$","https://meet.jit.si/"),e("Rocket.Chat","free",0,"$","https://rocket.chat/")]),
    s("discord-nitro","Discord Nitro","Communication",9.99,[e("Discord Free","free",0,"$","https://discord.com/"),e("Revolt.chat","free",0,"$","https://revolt.chat/"),e("Guilded","free",0,"$","https://www.guilded.gg/")]),
    s("telegram-premium","Telegram Premium","Communication",4.99,[e("Telegram Free","free",0,"$","https://telegram.org/"),e("Signal","free",0,"$","https://signal.org/"),e("Element","free",0,"$","https://element.io/")]),

    # ─── CLOUD / STORAGE ──────────────────────────────────────
    s("icloud-plus","iCloud+ 50GB","Cloud",0.99,[e("Google Drive 15GB","free",0,"$","https://drive.google.com/"),e("Mega 20GB","free",0,"$","https://mega.io/"),e("Proton Drive","free",0,"$","https://proton.me/drive")]),
    s("backblaze","Backblaze Personal","Cloud",9.00,[e("Duplicati","free",0,"$","https://www.duplicati.com/"),e("Restic","free",0,"$","https://restic.net/"),e("Veeam Free","free",0,"$","https://www.veeam.com/")]),
    s("onedrive","OneDrive 100GB","Cloud",1.99,[e("Nextcloud Self-host","free",0,"$","https://nextcloud.com/"),e("Syncthing","free",0,"$","https://syncthing.net/"),e("Mega 20GB","free",0,"$","https://mega.io/")]),

    # ─── SECURITY / VPN ───────────────────────────────────────
    s("nordvpn","NordVPN","Security",4.49,[e("Proton VPN Free","free",0,"$","https://protonvpn.com/"),e("Windscribe 10GB","free",0,"$","https://windscribe.com/"),e("Mullvad","one-time",5,"€","https://mullvad.net/")]),
    s("expressvpn","ExpressVPN","Security",12.95,[e("Proton VPN Free","free",0,"$","https://protonvpn.com/"),e("Windscribe","free",0,"$","https://windscribe.com/"),e("Wireguard (Self)","free",0,"$","https://www.wireguard.com/")]),
    s("malwarebytes-premium","Malwarebytes Premium","Security",3.75,[e("Windows Defender","free",0,"$","https://www.microsoft.com/security"),e("ClamAV","free",0,"$","https://www.clamav.net/"),e("Malwarebytes Free","free",0,"$","https://www.malwarebytes.com/")]),
    s("bitwarden-premium","Bitwarden Premium","Security",0.83,[e("Bitwarden Free","free",0,"$","https://bitwarden.com/"),e("KeePassXC","free",0,"$","https://keepassxc.org/"),e("Proton Pass","free",0,"$","https://proton.me/pass")]),

    # ─── DEVELOPMENT ──────────────────────────────────────────
    s("github-team","GitHub Team","Development",4.00,[e("GitLab Free","free",0,"$","https://gitlab.com/"),e("Gitea","free",0,"$","https://about.gitea.com/"),e("Codeberg","free",0,"$","https://codeberg.org/")]),
    s("gitlab-premium","GitLab Premium","Development",29.00,[e("GitLab Free","free",0,"$","https://gitlab.com/"),e("Gitea","free",0,"$","https://about.gitea.com/"),e("Forgejo","free",0,"$","https://forgejo.org/")]),
    s("jetbrains-all","JetBrains All Products","Development",24.90,[e("VS Code","free",0,"$","https://code.visualstudio.com/"),e("Neovim","free",0,"$","https://neovim.io/"),e("Eclipse","free",0,"$","https://www.eclipse.org/")]),
    s("tower-git","Tower Git Client","Development",8.00,[e("GitKraken Free","free",0,"$","https://www.gitkraken.com/"),e("Sourcetree","free",0,"$","https://www.sourcetreeapp.com/"),e("Git CLI","free",0,"$","https://git-scm.com/")]),
    s("postman","Postman Pro","Development",14.00,[e("Insomnia Free","free",0,"$","https://insomnia.rest/"),e("Hoppscotch","free",0,"$","https://hoppscotch.io/"),e("Thunder Client","free",0,"$","https://www.thunderclient.com/")]),
    s("vercel-pro","Vercel Pro","Development",20.00,[e("Netlify Free","free",0,"$","https://www.netlify.com/"),e("Cloudflare Pages","free",0,"$","https://pages.cloudflare.com/"),e("GitHub Pages","free",0,"$","https://pages.github.com/")]),
    s("linear","Linear Standard","Development",8.00,[e("Plane","free",0,"$","https://plane.so/"),e("Taiga","free",0,"$","https://taiga.io/"),e("Trello Free","free",0,"$","https://trello.com/")]),

    # ─── EDUCATION ────────────────────────────────────────────
    s("skillshare","Skillshare Premium","Education",13.99,[e("YouTube Tutorials","free",0,"$","https://youtube.com/"),e("MIT OpenCourseWare","free",0,"$","https://ocw.mit.edu/"),e("freeCodeCamp","free",0,"$","https://www.freecodecamp.org/")]),
    s("udemy-subscription","Udemy Personal Plan","Education",19.99,[e("Coursera Audit","free",0,"$","https://www.coursera.org/"),e("edX Free","free",0,"$","https://www.edx.org/"),e("Khan Academy","free",0,"$","https://www.khanacademy.org/")]),
    s("duolingo-plus","Duolingo Plus","Education",6.99,[e("Duolingo Free","free",0,"$","https://www.duolingo.com/"),e("Anki","free",0,"$","https://apps.ankiweb.net/"),e("Clozemaster","free",0,"$","https://www.clozemaster.com/")]),
    s("masterclass","MasterClass","Education",15.00,[e("YouTube","free",0,"$","https://youtube.com/"),e("Coursera Free","free",0,"$","https://www.coursera.org/"),e("TED Talks","free",0,"$","https://www.ted.com/")]),
    s("brilliant","Brilliant Premium","Education",13.49,[e("Khan Academy","free",0,"$","https://www.khanacademy.org/"),e("3Blue1Brown","free",0,"$","https://youtube.com/@3blue1brown"),e("MIT OpenCourseWare","free",0,"$","https://ocw.mit.edu/")]),
    s("pluralsight","Pluralsight","Education",29.00,[e("freeCodeCamp","free",0,"$","https://www.freecodecamp.org/"),e("The Odin Project","free",0,"$","https://www.theodinproject.com/"),e("CS50 Harvard","free",0,"$","https://cs50.harvard.edu/")]),

    # ─── GAMING ───────────────────────────────────────────────
    s("xbox-game-pass","Xbox Game Pass Ultimate","Gaming",19.99,[e("Epic Free Games","free",0,"$","https://www.epicgames.com/store/"),e("Steam Free-to-Play","free",0,"$","https://store.steampowered.com/"),e("GOG Galaxy","free",0,"$","https://www.gog.com/")]),
    s("playstation-plus","PlayStation Plus Essential","Gaming",9.99,[e("Epic Free Games","free",0,"$","https://www.epicgames.com/store/"),e("PlayStation Free-to-Play","free",0,"$","https://www.playstation.com/"),e("Itch.io Free","free",0,"$","https://itch.io/")]),
    s("ea-play","EA Play","Gaming",5.99,[e("Epic Free Games","free",0,"$","https://www.epicgames.com/store/"),e("Steam Free-to-Play","free",0,"$","https://store.steampowered.com/"),e("Itch.io","free",0,"$","https://itch.io/")]),
    s("nintendo-online","Nintendo Switch Online","Gaming",3.99,[e("Itch.io Free","free",0,"$","https://itch.io/"),e("OpenEmu","free",0,"$","https://openemu.org/"),e("RetroArch","free",0,"$","https://www.retroarch.com/")]),

    # ─── READING / WRITING ────────────────────────────────────
    s("kindle-unlimited","Kindle Unlimited","Reading",11.99,[e("Open Library","free",0,"$","https://openlibrary.org/"),e("Project Gutenberg","free",0,"$","https://www.gutenberg.org/"),e("Standard Ebooks","free",0,"$","https://standardebooks.org/")]),
    s("scribd","Scribd","Reading",11.99,[e("Open Library","free",0,"$","https://openlibrary.org/"),e("Project Gutenberg","free",0,"$","https://www.gutenberg.org/"),e("Z-Library","free",0,"$","https://z-lib.org/")]),
    s("medium","Medium Membership","Reading",5.00,[e("Substack Free","free",0,"$","https://substack.com/"),e("Dev.to","free",0,"$","https://dev.to/"),e("Hashnode","free",0,"$","https://hashnode.com/")]),
    s("overleaf-pro","Overleaf Professional","Writing",21.00,[e("Overleaf Free","free",0,"$","https://www.overleaf.com/"),e("LaTeX + TexStudio","free",0,"$","https://www.texstudio.org/"),e("Typst","free",0,"$","https://typst.app/")]),

    # ─── FINANCE ──────────────────────────────────────────────
    s("quickbooks","QuickBooks Simple Start","Finance",30.00,[e("Wave","free",0,"$","https://www.waveapps.com/"),e("GNUCash","free",0,"$","https://www.gnucash.org/"),e("Akaunting","free",0,"$","https://akaunting.com/")]),
    s("mint","Mint Premium","Finance",4.99,[e("GNUCash","free",0,"$","https://www.gnucash.org/"),e("Firefly III","free",0,"$","https://www.firefly-iii.org/"),e("ActualBudget","free",0,"$","https://actualbudget.org/")]),
    s("ynab","YNAB","Finance",14.99,[e("ActualBudget","free",0,"$","https://actualbudget.org/"),e("Firefly III","free",0,"$","https://www.firefly-iii.org/"),e("GNUCash","free",0,"$","https://www.gnucash.org/")]),

    # ─── HOSTING / DEVOPS ─────────────────────────────────────
    s("heroku","Heroku Basic","Hosting",5.00,[e("Fly.io Free","free",0,"$","https://fly.io/"),e("Railway Free","free",0,"$","https://railway.app/"),e("Render Free","free",0,"$","https://render.com/")]),
    s("aws-lightsail","AWS Lightsail VPS","Hosting",5.00,[e("Oracle Free Tier VPS","free",0,"$","https://www.oracle.com/cloud/free/"),e("Google Cloud Free","free",0,"$","https://cloud.google.com/free"),e("Hetzner VPS","one-time",4,"€","https://www.hetzner.com/")]),
    s("netlify-pro","Netlify Pro","Hosting",19.00,[e("Netlify Free","free",0,"$","https://www.netlify.com/"),e("GitHub Pages","free",0,"$","https://pages.github.com/"),e("Cloudflare Pages","free",0,"$","https://pages.cloudflare.com/")]),

    # ─── EMAIL ────────────────────────────────────────────────
    s("gsuite","Google Workspace Starter","Email",6.00,[e("ProtonMail Free","free",0,"$","https://proton.me/mail"),e("Tutanota Free","free",0,"$","https://tuta.com/"),e("Zoho Mail Free","free",0,"$","https://www.zoho.com/mail/")]),
    s("proton-mail-plus","Proton Mail Plus","Email",4.99,[e("Proton Mail Free","free",0,"$","https://proton.me/mail"),e("Tutanota Free","free",0,"$","https://tuta.com/"),e("SimpleLogin Free","free",0,"$","https://simplelogin.io/")]),
    s("superhuman","Superhuman","Email",30.00,[e("Thunderbird","free",0,"$","https://www.thunderbird.net/"),e("Proton Mail","free",0,"$","https://proton.me/mail"),e("Mimestream (Mac)","one-time",49.99,"$","https://mimestream.com/")]),

    # ─── UTILITIES ────────────────────────────────────────────
    s("cleanmymac","CleanMyMac X","Utilities",9.99,[e("OnyX","free",0,"$","https://www.titanium-software.fr/"),e("BleachBit","free",0,"$","https://www.bleachbit.org/"),e("Monodraw","one-time",9.99,"$","https://monodraw.helftone.com/")]),
    s("alfred","Alfred Powerpack","Utilities",3.75,[e("Raycast Free","free",0,"$","https://www.raycast.com/"),e("ueli","free",0,"$","https://ueli.app/"),e("Launchy","free",0,"$","https://www.launchy.net/")]),
    s("bartender","Bartender 4","Utilities",3.50,[e("Ice Menu Bar","free",0,"$","https://github.com/jordanbaird/Ice"),e("Hidden Bar","free",0,"$","https://apps.apple.com/us/app/hidden-bar/id1452453066"),e("Dozer","free",0,"$","https://github.com/Mortennn/Dozer")]),
    s("pdf-expert","PDF Expert","Utilities",4.17,[e("Okular","free",0,"$","https://okular.kde.org/"),e("PDF24","free",0,"$","https://www.pdf24.org/"),e("LibreOffice Draw","free",0,"$","https://www.libreoffice.org/")]),
    s("fantastical","Fantastical Premium","Utilities",4.99,[e("Google Calendar","free",0,"$","https://calendar.google.com/"),e("Thunderbird Calendar","free",0,"$","https://www.thunderbird.net/"),e("Proton Calendar","free",0,"$","https://proton.me/calendar")]),
]

with open("c:/Users/Enes/Desktop/Enes/SubZero/data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"✅ data.json yazıldı. Toplam: {len(data)} uygulama.")
