import json

def e(name, t, cost, cur, link):
    return {"name": name, "type": t, "cost": cost, "currency": cur, "link": link}

def s(id_, name, cat, amount, alts, cur="$"):
    return {"id": id_, "name": name, "category": cat,
            "subscriptionCost": {"period": "monthly", "amount": amount, "currency": cur},
            "alternatives": alts}

FREE = "free"
ONE = "one-time"

data = [
  # ─── DESIGN ──────────────────────────────────────────
  s("adobe-ps","Adobe Photoshop","Design",22.99,[e("Affinity Photo",ONE,69.99,"$","https://affinity.serif.com/photo/"),e("GIMP",FREE,0,"$","https://www.gimp.org/"),e("Photopea",FREE,0,"$","https://www.photopea.com/"),e("Krita",FREE,0,"$","https://krita.org/")]),
  s("adobe-ai","Adobe Illustrator","Design",22.99,[e("Affinity Designer",ONE,69.99,"$","https://affinity.serif.com/designer/"),e("Inkscape",FREE,0,"$","https://inkscape.org/"),e("Vectornator",FREE,0,"$","https://www.vectornator.io/")]),
  s("adobe-id","Adobe InDesign","Design",22.99,[e("Affinity Publisher",ONE,69.99,"$","https://affinity.serif.com/publisher/"),e("Scribus",FREE,0,"$","https://www.scribus.net/")]),
  s("adobe-lr","Adobe Lightroom","Design",9.99,[e("Darktable",FREE,0,"$","https://www.darktable.org/"),e("RawTherapee",FREE,0,"$","https://rawtherapee.com/"),e("digiKam",FREE,0,"$","https://www.digikam.org/")]),
  s("adobe-lr-classic","Adobe Lightroom Classic","Design",9.99,[e("Darktable",FREE,0,"$","https://www.darktable.org/"),e("Shotwell",FREE,0,"$","https://wiki.gnome.org/Apps/Shotwell"),e("RawTherapee",FREE,0,"$","https://rawtherapee.com/")]),
  s("canva-pro","Canva Pro","Design",14.99,[e("Canva Free",FREE,0,"$","https://canva.com/"),e("Pixlr",FREE,0,"$","https://pixlr.com/"),e("Desygner",FREE,0,"$","https://desygner.com/")]),
  s("figma-pro","Figma Professional","Design",15.00,[e("Penpot",FREE,0,"$","https://penpot.app/"),e("Figma Free",FREE,0,"$","https://figma.com/"),e("Lunacy",FREE,0,"$","https://icons8.com/lunacy")]),
  s("sketch","Sketch","Design",9.00,[e("Figma Free",FREE,0,"$","https://figma.com/"),e("Penpot",FREE,0,"$","https://penpot.app/")]),
  s("adobe-xd","Adobe XD","Design",9.99,[e("Penpot",FREE,0,"$","https://penpot.app/"),e("Figma",FREE,0,"$","https://figma.com/"),e("Framer",FREE,0,"$","https://framer.com/")]),
  s("snagit","Snagit","Design",62.99,[e("ShareX",FREE,0,"$","https://getsharex.com/"),e("Flameshot",FREE,0,"$","https://flameshot.org/"),e("Greenshot",FREE,0,"$","https://getgreenshot.org/")]),
  s("picsart-gold","PicsArt Gold","Design",4.66,[e("GIMP",FREE,0,"$","https://www.gimp.org/"),e("Photopea",FREE,0,"$","https://www.photopea.com/")]),
  s("adobe-spark","Adobe Express","Design",9.99,[e("Canva Free",FREE,0,"$","https://canva.com/"),e("Desygner",FREE,0,"$","https://desygner.com/"),e("Pixlr",FREE,0,"$","https://pixlr.com/")]),
  s("coreldraw","CorelDRAW","Design",25.00,[e("Inkscape",FREE,0,"$","https://inkscape.org/"),e("Affinity Designer",ONE,69.99,"$","https://affinity.serif.com/designer/")]),
  s("clip-studio","Clip Studio Paint Pro","Design",4.49,[e("Krita",FREE,0,"$","https://krita.org/"),e("MediBang",FREE,0,"$","https://medibangpaint.com/"),e("FireAlpaca",FREE,0,"$","https://firealpaca.com/")]),
  s("procreate-dream","Procreate Dreams","Design",4.99,[e("Krita",FREE,0,"$","https://krita.org/"),e("OpenToonz",FREE,0,"$","https://opentoonz.github.io/"),e("Pencil2D",FREE,0,"$","https://www.pencil2d.org/")]),
  s("luminar-neo","Luminar Neo","Design",9.99,[e("Darktable",FREE,0,"$","https://www.darktable.org/"),e("RawTherapee",FREE,0,"$","https://rawtherapee.com/"),e("GIMP",FREE,0,"$","https://www.gimp.org/")]),
  s("photoroom","PhotoRoom Pro","Design",9.99,[e("Remove.bg Free",FREE,0,"$","https://www.remove.bg/"),e("GIMP",FREE,0,"$","https://www.gimp.org/"),e("Photopea",FREE,0,"$","https://www.photopea.com/")]),
  s("vectorize","Vectorize Pro","Design",14.99,[e("Inkscape",FREE,0,"$","https://inkscape.org/"),e("Vectorizer.io",FREE,0,"$","https://vectorizer.io/"),e("Vector Magic",ONE,295,"$","https://vectormagic.com/")]),
  s("marvelapp","Marvel Pro","Design",12.00,[e("Penpot",FREE,0,"$","https://penpot.app/"),e("Figma",FREE,0,"$","https://figma.com/"),e("Framer",FREE,0,"$","https://framer.com/")]),
  s("zeplin","Zeplin Professional","Design",12.00,[e("Penpot",FREE,0,"$","https://penpot.app/"),e("Figma Dev Mode",FREE,0,"$","https://figma.com/"),e("Avocode Free",FREE,0,"$","https://avocode.com/")]),
  s("invision","InVision Pro","Design",15.00,[e("Figma",FREE,0,"$","https://figma.com/"),e("Penpot",FREE,0,"$","https://penpot.app/"),e("Framer",FREE,0,"$","https://framer.com/")]),
  s("stencil","Stencil Pro","Design",9.00,[e("Canva Free",FREE,0,"$","https://canva.com/"),e("Crello",FREE,0,"$","https://crello.com/"),e("Pixlr",FREE,0,"$","https://pixlr.com/")]),
  # ─── VIDEO ───────────────────────────────────────────
  s("adobe-premiere","Adobe Premiere Pro","Video",22.99,[e("DaVinci Resolve",FREE,0,"$","https://www.blackmagicdesign.com/products/davinciresolve"),e("Kdenlive",FREE,0,"$","https://kdenlive.org/"),e("OpenShot",FREE,0,"$","https://www.openshot.org/"),e("CapCut",FREE,0,"$","https://www.capcut.com/")]),
  s("adobe-ae","Adobe After Effects","Video",22.99,[e("DaVinci Fusion",FREE,0,"$","https://www.blackmagicdesign.com/"),e("Natron",FREE,0,"$","https://natrongithub.github.io/"),e("Blender",FREE,0,"$","https://www.blender.org/")]),
  s("camtasia","Camtasia","Video",33.25,[e("OBS Studio",FREE,0,"$","https://obsproject.com/"),e("ShareX",FREE,0,"$","https://getsharex.com/"),e("Kdenlive",FREE,0,"$","https://kdenlive.org/")]),
  s("screenflow","ScreenFlow","Video",12.00,[e("OBS Studio",FREE,0,"$","https://obsproject.com/"),e("Kdenlive",FREE,0,"$","https://kdenlive.org/"),e("Shotcut",FREE,0,"$","https://shotcut.org/")]),
  s("vimeo-pro","Vimeo Pro","Video",20.00,[e("YouTube",FREE,0,"$","https://youtube.com/"),e("PeerTube",FREE,0,"$","https://joinpeertube.org/"),e("Dailymotion",FREE,0,"$","https://www.dailymotion.com/")]),
  s("animoto","Animoto Pro","Video",16.00,[e("Canva Video",FREE,0,"$","https://canva.com/"),e("CapCut",FREE,0,"$","https://www.capcut.com/"),e("Kdenlive",FREE,0,"$","https://kdenlive.org/")]),
  s("invideo","InVideo Pro","Video",30.00,[e("CapCut",FREE,0,"$","https://www.capcut.com/"),e("Canva Video",FREE,0,"$","https://canva.com/"),e("DaVinci Resolve",FREE,0,"$","https://www.blackmagicdesign.com/products/davinciresolve")]),
  s("descript","Descript Creator","Video",24.00,[e("Audacity",FREE,0,"$","https://www.audacityteam.org/"),e("Kdenlive",FREE,0,"$","https://kdenlive.org/"),e("OBS",FREE,0,"$","https://obsproject.com/")]),
  s("clipchamp","Clipchamp Premium","Video",13.00,[e("Kdenlive",FREE,0,"$","https://kdenlive.org/"),e("DaVinci Resolve",FREE,0,"$","https://www.blackmagicdesign.com/products/davinciresolve"),e("CapCut",FREE,0,"$","https://www.capcut.com/")]),
  s("sony-vegas","Sony Vegas Pro","Video",23.75,[e("DaVinci Resolve",FREE,0,"$","https://www.blackmagicdesign.com/products/davinciresolve"),e("Kdenlive",FREE,0,"$","https://kdenlive.org/"),e("Shotcut",FREE,0,"$","https://shotcut.org/")]),
  s("filmora","Filmora X","Video",9.99,[e("DaVinci Resolve",FREE,0,"$","https://www.blackmagicdesign.com/products/davinciresolve"),e("Kdenlive",FREE,0,"$","https://kdenlive.org/"),e("OpenShot",FREE,0,"$","https://www.openshot.org/")]),
  s("loom-pro","Loom Business","Video",15.00,[e("OBS Studio",FREE,0,"$","https://obsproject.com/"),e("ShareX",FREE,0,"$","https://getsharex.com/"),e("Screenity",FREE,0,"$","https://github.com/alyssaxuu/screenity")]),
  # ─── MUSIC ───────────────────────────────────────────
  s("spotify","Spotify Premium","Music",11.99,[e("YouTube Music",FREE,0,"$","https://music.youtube.com/"),e("Deezer Free",FREE,0,"$","https://www.deezer.com/"),e("FreeTube",FREE,0,"$","https://freetubeapp.io/")]),
  s("apple-music","Apple Music","Music",10.99,[e("YouTube Music",FREE,0,"$","https://music.youtube.com/"),e("Spotify Free",FREE,0,"$","https://spotify.com/"),e("VLC",FREE,0,"$","https://www.videolan.org/")]),
  s("tidal","Tidal HiFi","Music",11.00,[e("Spotify Free",FREE,0,"$","https://spotify.com/"),e("YouTube Music",FREE,0,"$","https://music.youtube.com/"),e("Deezer",FREE,0,"$","https://www.deezer.com/")]),
  s("soundcloud-go","SoundCloud Go+","Music",9.99,[e("SoundCloud Free",FREE,0,"$","https://soundcloud.com/"),e("Bandcamp",FREE,0,"$","https://bandcamp.com/")]),
  s("amazon-music","Amazon Music Unlimited","Music",9.99,[e("YouTube Music",FREE,0,"$","https://music.youtube.com/"),e("Spotify Free",FREE,0,"$","https://spotify.com/"),e("Deezer",FREE,0,"$","https://www.deezer.com/")]),
  s("ableton","Ableton Live Suite","Music",79.99,[e("LMMS",FREE,0,"$","https://lmms.io/"),e("Ardour",FREE,0,"$","https://ardour.org/"),e("Cakewalk",FREE,0,"$","https://www.bandlab.com/products/cakewalk")]),
  s("fl-studio","FL Studio All Plugins","Music",53.25,[e("LMMS",FREE,0,"$","https://lmms.io/"),e("Ardour",FREE,0,"$","https://ardour.org/"),e("GarageBand",FREE,0,"$","https://www.apple.com/garageband/")]),
  s("splice","Splice Sounds","Music",9.99,[e("Freesound",FREE,0,"$","https://freesound.org/"),e("Looperman",FREE,0,"$","https://www.looperman.com/"),e("ccMixter",FREE,0,"$","http://ccmixter.org/")]),
  s("epidemic-sound","Epidemic Sound","Music",15.00,[e("FreeMusicArchive",FREE,0,"$","https://freemusicarchive.org/"),e("ccMixter",FREE,0,"$","http://ccmixter.org/"),e("YouTube Audio Library",FREE,0,"$","https://studio.youtube.com/")]),
  s("distrokid","DistroKid","Music",22.99,[e("RouteNote Free",FREE,0,"$","https://routenote.com/"),e("Amuse Free",FREE,0,"$","https://amuse.io/"),e("SoundOn",FREE,0,"$","https://artists.tiktok.com/")]),
]

with open("part1.json","w",encoding="utf-8") as f:
    json.dump(data,f,ensure_ascii=False,indent=2)
print(f"Part 1: {len(data)} apps")
