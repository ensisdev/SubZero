import json

def e(name, t, cost, cur, link):
    return {"name": name, "type": t, "cost": cost, "currency": cur, "link": link}
def s(id_, name, cat, amount, alts, cur="$"):
    return {"id": id_, "name": name, "category": cat,
            "subscriptionCost": {"period": "monthly", "amount": amount, "currency": cur},
            "alternatives": alts}
FREE = "free"; ONE = "one-time"

data = [
  # ─── ENTERTAINMENT ───────────────────────────────────
  s("netflix","Netflix Standard","Entertainment",15.49,[e("Stremio",FREE,0,"$","https://www.stremio.com/"),e("Tubi",FREE,0,"$","https://tubitv.com/"),e("Pluto TV",FREE,0,"$","https://pluto.tv/"),e("Crackle",FREE,0,"$","https://www.crackle.com/")]),
  s("disney-plus","Disney+","Entertainment",8.00,[e("Stremio",FREE,0,"$","https://www.stremio.com/"),e("Tubi",FREE,0,"$","https://tubitv.com/"),e("Plex",FREE,0,"$","https://www.plex.tv/")]),
  s("hbo-max","HBO Max","Entertainment",15.99,[e("Tubi",FREE,0,"$","https://tubitv.com/"),e("Stremio",FREE,0,"$","https://www.stremio.com/"),e("Crackle",FREE,0,"$","https://www.crackle.com/")]),
  s("hulu","Hulu","Entertainment",17.99,[e("Tubi",FREE,0,"$","https://tubitv.com/"),e("Pluto TV",FREE,0,"$","https://pluto.tv/"),e("Peacock Free",FREE,0,"$","https://www.peacocktv.com/")]),
  s("amazon-prime","Amazon Prime Video","Entertainment",8.99,[e("Tubi",FREE,0,"$","https://tubitv.com/"),e("Stremio",FREE,0,"$","https://www.stremio.com/"),e("Pluto TV",FREE,0,"$","https://pluto.tv/")]),
  s("youtube-premium","YouTube Premium","Entertainment",13.99,[e("FreeTube",FREE,0,"$","https://freetubeapp.io/"),e("NewPipe",FREE,0,"$","https://newpipe.net/"),e("uBlock Origin",FREE,0,"$","https://ublockorigin.com/")]),
  s("crunchyroll","Crunchyroll Premium","Entertainment",9.99,[e("9anime",FREE,0,"$","https://9anime.to/"),e("Zoro.to",FREE,0,"$","https://zoro.to/"),e("Aniwatch",FREE,0,"$","https://aniwatch.to/")]),
  s("curiosity-stream","Curiosity Stream","Entertainment",4.99,[e("YouTube",FREE,0,"$","https://youtube.com/"),e("Documentary Heaven",FREE,0,"$","https://documentaryheaven.com/"),e("Tubi",FREE,0,"$","https://tubitv.com/")]),
  s("mubi","MUBI","Entertainment",12.99,[e("Tubi",FREE,0,"$","https://tubitv.com/"),e("Pluto TV",FREE,0,"$","https://pluto.tv/"),e("Documentary Heaven",FREE,0,"$","https://documentaryheaven.com/")]),
  s("apple-tv","Apple TV+","Entertainment",9.99,[e("Tubi",FREE,0,"$","https://tubitv.com/"),e("Stremio",FREE,0,"$","https://www.stremio.com/"),e("Plex",FREE,0,"$","https://www.plex.tv/")]),
  s("paramount-plus","Paramount+","Entertainment",5.99,[e("Pluto TV",FREE,0,"$","https://pluto.tv/"),e("Tubi",FREE,0,"$","https://tubitv.com/"),e("Peacock",FREE,0,"$","https://www.peacocktv.com/")]),
  s("peacock","Peacock Premium","Entertainment",7.99,[e("Tubi",FREE,0,"$","https://tubitv.com/"),e("Pluto TV",FREE,0,"$","https://pluto.tv/"),e("Crackle",FREE,0,"$","https://www.crackle.com/")]),
  s("showtime","Showtime","Entertainment",10.99,[e("Tubi",FREE,0,"$","https://tubitv.com/"),e("Stremio",FREE,0,"$","https://www.stremio.com/"),e("Crackle",FREE,0,"$","https://www.crackle.com/")]),
  s("discovery-plus","Discovery+","Entertainment",4.99,[e("YouTube",FREE,0,"$","https://youtube.com/"),e("Tubi",FREE,0,"$","https://tubitv.com/"),e("Documentary Heaven",FREE,0,"$","https://documentaryheaven.com/")]),
  s("fubo-tv","FuboTV","Entertainment",74.99,[e("Pluto TV",FREE,0,"$","https://pluto.tv/"),e("Stremio",FREE,0,"$","https://www.stremio.com/"),e("FreeCast",FREE,0,"$","https://www.freecast.com/")]),
  s("philo","Philo","Entertainment",25.00,[e("Pluto TV",FREE,0,"$","https://pluto.tv/"),e("Tubi",FREE,0,"$","https://tubitv.com/"),e("Stremio",FREE,0,"$","https://www.stremio.com/")]),
  s("sling-tv","Sling TV Blue","Entertainment",40.00,[e("Pluto TV",FREE,0,"$","https://pluto.tv/"),e("Tubi",FREE,0,"$","https://tubitv.com/"),e("FreeCast",FREE,0,"$","https://www.freecast.com/")]),
  # ─── PRODUCTIVITY ────────────────────────────────────
  s("microsoft-365","Microsoft 365","Productivity",9.99,[e("LibreOffice",FREE,0,"$","https://www.libreoffice.org/"),e("Google Docs",FREE,0,"$","https://docs.google.com/"),e("OnlyOffice",FREE,0,"$","https://www.onlyoffice.com/")]),
  s("notion-plus","Notion Plus","Productivity",10.00,[e("Obsidian",FREE,0,"$","https://obsidian.md/"),e("AppFlowy",FREE,0,"$","https://www.appflowy.io/"),e("Logseq",FREE,0,"$","https://logseq.com/")]),
  s("evernote","Evernote Professional","Productivity",14.99,[e("Joplin",FREE,0,"$","https://joplinapp.org/"),e("Obsidian",FREE,0,"$","https://obsidian.md/"),e("Standard Notes",FREE,0,"$","https://standardnotes.com/")]),
  s("jira","Jira Standard","Productivity",8.15,[e("Plane",FREE,0,"$","https://plane.so/"),e("Taiga",FREE,0,"$","https://taiga.io/"),e("Linear Free",FREE,0,"$","https://linear.app/")]),
  s("todoist","Todoist Pro","Productivity",5.00,[e("TickTick Free",FREE,0,"$","https://ticktick.com/"),e("Tasks.org",FREE,0,"$","https://tasks.org/"),e("Microsoft To Do",FREE,0,"$","https://todo.microsoft.com/")]),
  s("monday","Monday.com Basic","Productivity",9.00,[e("Trello",FREE,0,"$","https://trello.com/"),e("Asana Free",FREE,0,"$","https://asana.com/"),e("Planka",FREE,0,"$","https://planka.app/")]),
  s("asana","Asana Premium","Productivity",13.49,[e("Trello",FREE,0,"$","https://trello.com/"),e("Plane",FREE,0,"$","https://plane.so/"),e("Taiga",FREE,0,"$","https://taiga.io/")]),
  s("clickup","ClickUp Unlimited","Productivity",7.00,[e("Plane",FREE,0,"$","https://plane.so/"),e("Trello",FREE,0,"$","https://trello.com/"),e("Linear",FREE,0,"$","https://linear.app/")]),
  s("1password","1Password","Productivity",2.99,[e("Bitwarden",FREE,0,"$","https://bitwarden.com/"),e("KeePassXC",FREE,0,"$","https://keepassxc.org/"),e("Proton Pass",FREE,0,"$","https://proton.me/pass")]),
  s("lastpass","LastPass Premium","Productivity",3.00,[e("Bitwarden",FREE,0,"$","https://bitwarden.com/"),e("KeePassXC",FREE,0,"$","https://keepassxc.org/")]),
  s("dropbox","Dropbox Plus","Productivity",11.99,[e("Nextcloud",FREE,0,"$","https://nextcloud.com/"),e("Syncthing",FREE,0,"$","https://syncthing.net/"),e("Proton Drive",FREE,0,"$","https://proton.me/drive")]),
  s("google-one","Google One 100GB","Productivity",2.99,[e("Nextcloud",FREE,0,"$","https://nextcloud.com/"),e("Mega 20GB",FREE,0,"$","https://mega.io/")]),
  s("box","Box Personal Pro","Productivity",10.00,[e("Nextcloud",FREE,0,"$","https://nextcloud.com/"),e("Syncthing",FREE,0,"$","https://syncthing.net/"),e("Proton Drive",FREE,0,"$","https://proton.me/drive")]),
  s("airtable","Airtable Pro","Productivity",20.00,[e("NocoDB",FREE,0,"$","https://nocodb.com/"),e("Baserow",FREE,0,"$","https://baserow.io/"),e("Grist",FREE,0,"$","https://www.getgrist.com/")]),
  s("miro","Miro Team","Productivity",10.00,[e("Excalidraw",FREE,0,"$","https://excalidraw.com/"),e("tldraw",FREE,0,"$","https://www.tldraw.com/"),e("Miro Free",FREE,0,"$","https://miro.com/")]),
  s("confluence","Confluence Standard","Productivity",5.75,[e("BookStack",FREE,0,"$","https://www.bookstackapp.com/"),e("Wiki.js",FREE,0,"$","https://js.wiki/"),e("MediaWiki",FREE,0,"$","https://www.mediawiki.org/")]),
  s("trello-premium","Trello Premium","Productivity",5.00,[e("Trello Free",FREE,0,"$","https://trello.com/"),e("Planka",FREE,0,"$","https://planka.app/"),e("Kanboard",FREE,0,"$","https://kanboard.org/")]),
  s("hubspot-crm","HubSpot Starter","Productivity",45.00,[e("SuiteCRM",FREE,0,"$","https://suitecrm.com/"),e("Odoo Community",FREE,0,"$","https://www.odoo.com/"),e("EspoCRM",FREE,0,"$","https://www.espocrm.com/")]),
  s("zapier","Zapier Professional","Productivity",49.00,[e("n8n",FREE,0,"$","https://n8n.io/"),e("Make Free",FREE,0,"$","https://www.make.com/"),e("Huginn",FREE,0,"$","https://github.com/huginn/huginn")]),
  s("calendly","Calendly Standard","Productivity",10.00,[e("Cal.com",FREE,0,"$","https://cal.com/"),e("Calendso",FREE,0,"$","https://cal.com/"),e("SimplyBook Free",FREE,0,"$","https://simplybook.me/")]),
  s("otter-ai","Otter.ai Pro","Productivity",16.99,[e("oTranscribe",FREE,0,"$","https://otranscribe.com/"),e("Whisper (Local)",FREE,0,"$","https://github.com/openai/whisper"),e("Speeko Free",FREE,0,"$","https://www.speeko.co/")]),
  s("reclaim-ai","Reclaim.ai Starter","Productivity",8.00,[e("Cal.com",FREE,0,"$","https://cal.com/"),e("Fantastical Free",FREE,0,"$","https://flexibits.com/"),e("Google Calendar",FREE,0,"$","https://calendar.google.com/")]),
  # ─── AI ──────────────────────────────────────────────
  s("chatgpt-plus","ChatGPT Plus","AI",20.00,[e("Claude Free",FREE,0,"$","https://claude.ai/"),e("Gemini Free",FREE,0,"$","https://gemini.google.com/"),e("LM Studio",FREE,0,"$","https://lmstudio.ai/"),e("Ollama",FREE,0,"$","https://ollama.ai/")]),
  s("github-copilot","GitHub Copilot","AI",10.00,[e("Codeium",FREE,0,"$","https://codeium.com/"),e("Supermaven",FREE,0,"$","https://supermaven.com/"),e("Continue Dev",FREE,0,"$","https://continue.dev/")]),
  s("midjourney","Midjourney","AI",30.00,[e("Stable Diffusion",FREE,0,"$","https://stability.ai/"),e("Fooocus",FREE,0,"$","https://github.com/lllyasviel/Fooocus"),e("ComfyUI",FREE,0,"$","https://github.com/comfyanonymous/ComfyUI")]),
  s("claude-pro","Claude Pro","AI",20.00,[e("ChatGPT Free",FREE,0,"$","https://chat.openai.com/"),e("Gemini",FREE,0,"$","https://gemini.google.com/"),e("LM Studio",FREE,0,"$","https://lmstudio.ai/")]),
  s("gemini-advanced","Gemini Advanced","AI",19.99,[e("ChatGPT Free",FREE,0,"$","https://chat.openai.com/"),e("Claude Free",FREE,0,"$","https://claude.ai/"),e("Mistral",FREE,0,"$","https://chat.mistral.ai/")]),
  s("jasper","Jasper AI","AI",49.00,[e("Claude Free",FREE,0,"$","https://claude.ai/"),e("ChatGPT Free",FREE,0,"$","https://chat.openai.com/"),e("OpenHermes",FREE,0,"$","https://huggingface.co/")]),
  s("copy-ai","Copy.ai Pro","AI",36.00,[e("Claude Free",FREE,0,"$","https://claude.ai/"),e("ChatGPT Free",FREE,0,"$","https://chat.openai.com/"),e("Writesonic Free",FREE,0,"$","https://writesonic.com/")]),
  s("grammarly","Grammarly Premium","AI",12.00,[e("LanguageTool",FREE,0,"$","https://languagetool.org/"),e("Hemingway App",FREE,0,"$","https://hemingwayapp.com/"),e("ProWritingAid Free",FREE,0,"$","https://prowritingaid.com/")]),
  s("runway","Runway ML","AI",15.00,[e("Stable Diffusion",FREE,0,"$","https://stability.ai/"),e("ComfyUI",FREE,0,"$","https://github.com/comfyanonymous/ComfyUI"),e("Deforum",FREE,0,"$","https://deforum.github.io/")]),
  s("notion-ai","Notion AI","AI",10.00,[e("Obsidian+Ollama",FREE,0,"$","https://obsidian.md/"),e("AppFlowy",FREE,0,"$","https://www.appflowy.io/")]),
  s("adobe-firefly","Adobe Firefly","AI",9.99,[e("Stable Diffusion",FREE,0,"$","https://stability.ai/"),e("Fooocus",FREE,0,"$","https://github.com/lllyasviel/Fooocus"),e("Ideogram Free",FREE,0,"$","https://ideogram.ai/")]),
  s("synthesia","Synthesia Starter","AI",22.00,[e("D-ID Free",FREE,0,"$","https://www.d-id.com/"),e("HeyGen Free",FREE,0,"$","https://www.heygen.com/"),e("Stable Diffusion",FREE,0,"$","https://stability.ai/")]),
  s("elevenlabs","ElevenLabs Starter","AI",5.00,[e("Coqui TTS",FREE,0,"$","https://coqui.ai/"),e("Mozilla TTS",FREE,0,"$","https://github.com/mozilla/TTS"),e("Bark",FREE,0,"$","https://github.com/suno-ai/bark")]),
  s("perplexity-pro","Perplexity Pro","AI",20.00,[e("Phind",FREE,0,"$","https://www.phind.com/"),e("You.com",FREE,0,"$","https://you.com/"),e("Kagi Free",FREE,0,"$","https://kagi.com/")]),
  s("writesonic","Writesonic Professional","AI",16.00,[e("Claude Free",FREE,0,"$","https://claude.ai/"),e("ChatGPT Free",FREE,0,"$","https://chat.openai.com/"),e("OpenHermes",FREE,0,"$","https://huggingface.co/")]),
]

with open("part2.json","w",encoding="utf-8") as f:
    json.dump(data,f,ensure_ascii=False,indent=2)
print(f"Part 2: {len(data)} apps")
