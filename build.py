#!/usr/bin/env python3
"""Erzeugt die statischen Seiten von bannerfall-tinybattle.com (Englisch im Wurzelordner, Deutsch unter /de/).
Aufruf: python3 build.py  – danach committen und pushen (GitHub Pages)."""
import hashlib
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTACT = "ehmannjakob@gmail.com"
# Beta-Links: öffentlicher TestFlight-Link (iOS) und Beitrittsseite der Google Group (Android). Leer = Anmeldung per E-Mail.
TESTFLIGHT_URL = "https://testflight.apple.com/join/FJttqMWU"
TESTFLIGHT_APP_URL = "https://apps.apple.com/app/testflight/id899247664"
ANDROID_BETA_URL = "https://groups.google.com/g/bannerfall-tester"
# Android-Test: nach dem Gruppenbeitritt „Tester werden“ (eigene Play-Seite) und dann im Play Store installieren.
ANDROID_OPTIN_URL = "https://play.google.com/apps/testing/de.jakobehmann.bannerfall"
ANDROID_STORE_URL = "https://play.google.com/store/apps/details?id=de.jakobehmann.bannerfall"
# Launch-Tag: auf True setzen, dann zeigt die Startseite „Jetzt im App Store“ statt der iPhone-Beta (Android bleibt Beta).
LAUNCHED = True
APP_STORE_URL = "https://apps.apple.com/app/id6824882107"
# Discord-Server (Einladung läuft nie ab, landet in #welcome).
DISCORD_URL = "https://discord.gg/FheVjeFyn"
# Kennung der style.css im Link, damit Browser nach Änderungen nicht die alte Fassung aus dem Zwischenspeicher nehmen.
CSS_VERSION = hashlib.sha1(open(os.path.join(ROOT, "style.css"), "rb").read()).hexdigest()[:8]
# Eigene Stile nur für Bannerfall Idle (idle.css), damit die Seiten von Bannerfall: Tiny Battle gleich bleiben.
IDLE_CSS_VERSION = hashlib.sha1(open(os.path.join(ROOT, "idle.css"), "rb").read()).hexdigest()[:8]
UPDATED = {"en": "November 8, 2026", "de": "8. November 2026"}
UPDATED_IDLE = {"en": "December 14, 2026", "de": "14. Dezember 2026"}

T = {
    "en": {
        "nav": [("index.html", "Home"), ("idle/", "Bannerfall Idle"), ("support.html", "Support"), ("privacy.html", "Privacy"), ("imprint.html", "Imprint")],
        "switch": ("de/", "Deutsch"),
        "prefix": "",
        "footer": "© 2026 Jakob Ehmann · Bannerfall: Tiny Battle",
    },
    "de": {
        "nav": [("index.html", "Start"), ("idle/", "Bannerfall Idle"), ("support.html", "Support"), ("datenschutz.html", "Datenschutz"), ("impressum.html", "Impressum")],
        "switch": ("../", "English"),
        "prefix": "../",
        "footer": "© 2026 Jakob Ehmann · Bannerfall: Tiny Battle",
    },
}


def page(lang, file, title, body, description="", idle=False):
    """idle=True: Seite von Bannerfall Idle im Unterordner idle/ (eigenes Symbol, eigener Kopf, Links eine Ebene höher)."""
    t = T[lang]
    p = t["prefix"]
    current = ' aria-current="page"'
    nav_items = t["nav"]
    brand = f'<a class="brand" href="index.html"><img src="{p}img/icon.png" alt="">Bannerfall</a>'
    icons = (f"{p}favicon.png", f"{p}apple-touch-icon.png")
    footer = t["footer"]
    if idle:
        p += "../"
        nav_items = [(h if h.startswith("#") else "../" + h, l) for h, l in IDLE_NAV[lang]]
        brand = f'<a class="brand" href="./"><img src="{p}img/idle/icon.png" alt="">Bannerfall Idle</a>'
        icons = (f"{p}img/idle/favicon.png", f"{p}img/idle/apple-touch-icon.png")
        footer = "© 2026 Jakob Ehmann · Bannerfall Idle"
    nav = "".join(
        f'<a href="{href}"{current if href == file else ""}>{label}</a>' for href, label in nav_items
    )
    alt = "de/" + {"index.html": "index.html", "support.html": "support.html", "privacy.html": "datenschutz.html", "imprint.html": "impressum.html", "idle-privacy.html": "idle-datenschutz.html", "presskit.html": "presskit.html"}.get(file, "index.html") if lang == "en" else \
        "../" + {"index.html": "", "support.html": "support.html", "datenschutz.html": "privacy.html", "impressum.html": "imprint.html", "idle-datenschutz.html": "idle-privacy.html", "presskit.html": "presskit.html"}.get(file, "index.html")
    if idle:
        alt = ("../de/idle/" if lang == "en" else "../../idle/") + ("" if file == "index.html" else file)
    extra_css = f'\n<link rel="stylesheet" href="{p}idle.css?v={IDLE_CSS_VERSION}">' if idle else ""
    html = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Die Seite ist selbst dunkel gestaltet: Browser sollen sie im Darkmode nicht automatisch umfärben (Samsung Internet, Chrome). -->
<meta name="color-scheme" content="only light">
<meta name="supported-color-schemes" content="light only">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" href="{icons[0]}">
<link rel="apple-touch-icon" href="{icons[1]}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Afacad+Flux:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}style.css?v={CSS_VERSION}">{extra_css}
</head>
<body>
<div class="wrap">
<header class="top">
{brand}
<nav>{nav}<a href="{alt}" lang="{"de" if lang == "en" else "en"}">{t["switch"][1]}</a></nav>
</header>
{body}
</div>
<footer><div class="wrap"><span>{footer}</span><span>{" · ".join(f'<a href="{h}">{l}</a>' for h, l in nav_items[1:] + ([] if idle else [("presskit.html", "Press kit" if lang == "en" else "Presse"), (DISCORD_URL, "Discord")]))}</span></div></footer>
</body>
</html>
"""
    out = os.path.join(ROOT, "" if lang == "en" else "de", "idle" if idle else "", file)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(html)



# Einheiten-Vorstellung: (id, Name DE, Name EN, Seltenheit 0–4, Fernkampf, Text DE, Text EN, [(Fähigkeit DE, EN, Text DE, Text EN)])
RARITY = {"de": ["Normal", "Selten", "Episch", "Legendär", "Mystisch"], "en": ["Common", "Rare", "Epic", "Legendary", "Mythic"]}
UNITS = [
    ("peasant", "Bauer", "Peasant", 0, False,
     "Billig, schnell auf dem Feld und in der Masse gefährlich. Mit der Mistgabel gegen alles, was kommt.",
     "Cheap, quick on the field and dangerous in numbers. Pitchfork versus everything.",
     [("Zähe Bauern", "Tough Peasants", "+40 % Leben; Treffer setzen Gegner in Brand", "+40 % health; hits set enemies on fire"),
      ("Bauernaufstand", "Peasant Revolt", "Fällt ein Bauer, greifen Verbündete ringsum 4 s lang schneller an", "When a peasant falls, nearby allies attack faster for 4 s")]),
    ("knight", "Ritter", "Knight", 0, False,
     "Der verlässliche Frontkämpfer. Hält die Linie und schlägt zurück.",
     "The reliable front-liner. Holds the line and strikes back.",
     [("Kriegsbanner", "War Banner", "Verbündete in der Nähe machen 20 % mehr Schaden", "Nearby allies deal 20 % more damage"),
      ("Unbeugsam", "Unbreakable", "+25 % Leben; immun gegen Betäubung, Wurzeln und Rückstoß", "+25 % health; immune to stun, roots and knockback")]),
    ("archer", "Bogenschütze", "Archer", 0, True,
     "Schießt aus der zweiten Reihe und holt auch Flieger vom Himmel.",
     "Shoots from the back row and brings down flyers too.",
     [("Meisterschuss", "Master Shot", "Jeder 4. Schuss trifft kritisch: dreifacher Schaden", "Every 4th shot is a critical hit: triple damage"),
      ("Durchschuss", "Piercing Shot", "Jeder 3. Pfeil durchschlägt alle Gegner in einer Linie", "Every 3rd arrow pierces all enemies in a line")]),
    ("spearman", "Speerträger", "Spearman", 0, False,
     "Stürmt mit Anlauf in die Gegner und durchbohrt ganze Reihen.",
     "Charges into the enemy and skewers whole lines.",
     [("Speerwurf", "Spear Throw", "Erster und jeder 4. Angriff: wirft einen Speer auf einen fernen Gegner, doppelter Schaden", "First and every 4th attack: throws a spear at a distant enemy, double damage"),
      ("Festnageln", "Pin Down", "Erster und jeder 3. Stich nagelt das Ziel 2 s lang fest", "First and every 3rd thrust pins the target for 2 s")]),
    ("mage", "Magier", "Mage", 0, True,
     "Feuer, Eis oder Blitz – der Magier macht Flächenschaden und setzt ganze Gruppen in Brand.",
     "Fire, ice or lightning – the mage deals area damage and sets whole groups on fire.",
     [("Blizzard", "Blizzard", "Jeder 4. Zauber: Eissturm, der Gegner verlangsamt und Schaden macht", "Every 4th spell: an ice storm that slows and damages enemies"),
      ("Meteor", "Meteor", "Jeder 5. Zauber: ein Meteor schlägt ein – dreifacher Flächenschaden und Brand", "Every 5th spell: a meteor strikes – triple area damage and burning")]),
    ("monk", "Mönch", "Monk", 0, False,
     "Flink, zäh und schwer zu treffen. Heilt sich mitten im Kampf selbst.",
     "Quick, tough and hard to hit. Heals himself in the middle of the fight.",
     [("Ausweichen", "Evasion", "Weicht jedem 4. Nahkampfhieb aus", "Dodges every 4th melee blow"),
      ("Bebende Handfläche", "Quivering Palm", "Erster und jeder 3. Angriff betäubt den Gegner", "First and every 3rd attack stuns the enemy")]),
    ("priest", "Priester", "Priest", 0, True,
     "Hält deine Armee am Leben: Heilung, Schutzschilde und sogar Wiederauferstehung.",
     "Keeps your army alive: healing, shields and even resurrection.",
     [("Wiederauferstehung", "Resurrection", "Fällt ein Verbündeter in der Nähe, steht er mit 30 % Leben wieder auf (alle 30 s)", "When a nearby ally falls, they rise again with 30 % health (every 30 s)"),
      ("Göttliches Licht", "Divine Light", "Jeder 5. Zauber: Lichtsäule heilt Verbündete um 30 % und versengt Gegner", "Every 5th spell: a pillar of light heals allies by 30 % and scorches enemies")]),
    ("templar", "Grenzwächter", "Border Warden", 0, False,
     "Ein Schild auf zwei Beinen. Betäubt Gegner und schützt die Truppe vor Geschossen.",
     "A shield on two legs. Stuns enemies and protects the troops from projectiles.",
     [("Schildmauer", "Shield Wall", "Verbündete in der Nähe nehmen 40 % weniger Schaden von Geschossen", "Nearby allies take 40 % less damage from projectiles"),
      ("Letzte Bastion", "Last Bastion", "Einmal pro Leben bei wenig Leben: 3 s unverwundbar und heilt 25 %", "Once per life at low health: invulnerable for 3 s and heals 25 %")]),
    ("hoplite", "Hoplit", "Hoplite", 1, False,
     "Bronzeschild und Speer: im Verbund kaum zu brechen, angeschlagen am gefährlichsten.",
     "Bronze shield and spear: almost unbreakable in formation, most dangerous when wounded.",
     [("Phalanx", "Phalanx", "Mit zwei Verbündeten Seite an Seite: 30 % weniger Schaden", "Side by side with two allies: 30 % less damage"),
      ("Spartanischer Zorn", "Spartan Fury", "Greift umso schneller an, je weniger Leben er hat", "Attacks faster the less health he has")]),
    ("crossbow", "Armbrustschütze", "Crossbowman", 1, True,
     "Langsam, aber durchschlagend: schwere Bolzen über das halbe Feld, die auch Rüstungen knacken.",
     "Slow but devastating: heavy bolts across half the field that crack armor too.",
     [("Gnadenschuss", "Mercy Shot", "Dreifacher Schaden gegen angeschlagene Gegner", "Triple damage against wounded enemies"),
      ("Bolzenhagel", "Bolt Storm", "Jeder 4. Schuss lässt Bolzen auf ein ganzes Gebiet regnen", "Every 4th shot rains bolts on a whole area")]),
    ("dwarf", "Zwerg", "Dwarf", 1, False,
     "Klein, stur und mit einem Hammer, der den Boden beben lässt.",
     "Small, stubborn and armed with a hammer that shakes the ground.",
     [("Zwergenbräu", "Dwarven Brew", "Einmal pro Leben bei wenig Leben: trinkt und heilt 50 %", "Once per life at low health: drinks and heals 50 %"),
      ("Ambossschlag", "Anvil Strike", "Erster und jeder 4. Schlag: gewaltiger Hieb, dreifacher Schaden ringsum, betäubt", "First and every 4th blow: a mighty strike, triple damage around, stuns")]),
    ("assassin", "Assassine", "Assassin", 1, False,
     "Schlägt aus dem Schatten zu, vergiftet und erledigt angeschlagene Gegner.",
     "Strikes from the shadows, poisons and finishes off wounded enemies.",
     [("Todesstoß", "Killing Blow", "Dreifacher Schaden gegen angeschlagene Gegner", "Triple damage against wounded enemies"),
      ("Klingentanz", "Blade Dance", "Erster und jeder 3. Angriff ist eine Serie aus drei Stichen", "First and every 3rd attack is a series of three stabs")]),
    ("shaman", "Schamane", "Shaman", 1, True,
     "Ruft Geisterblitze und Ahnenheilung, verhext und verlangsamt Gegner.",
     "Calls spirit lightning and ancestral healing, hexes and slows enemies.",
     [("Heiltotem", "Healing Totem", "Jeder 4. Zauber: ein Totem heilt Verbündete ringsum 5 s lang", "Every 4th spell: a totem heals nearby allies for 5 s"),
      ("Gewittersturm", "Thunderstorm", "Jeder 5. Zauber: Blitze schlagen in bis zu vier Gegner ein", "Every 5th spell: lightning strikes up to four enemies")]),
    ("boar_rider", "Nashornreiter", "Rhino Rider", 1, False,
     "Stürmt auf dem Nashorn in die Gegner, lässt den Boden beben und zieht alle Angriffe auf sich.",
     "Charges in on a rhino, shakes the ground and draws every attack to itself.",
     [("Herausforderung", "Challenge", "Zieht die Angriffe aller Gegner in der Nähe auf sich", "Draws the attacks of all nearby enemies"),
      ("Unaufhaltsam", "Unstoppable", "+25 % Leben; immun gegen Betäubung, Wurzeln und Rückstoß", "+25 % health; immune to stun, roots and knockback")]),
    ("berserker", "Berserker", "Berserker", 1, False,
     "Je länger der Kampf, desto wilder. Heilt sich durch Schaden und gibt nicht auf.",
     "The longer the fight, the wilder he gets. Heals through damage and never gives up.",
     [("Blutrausch", "Blood Rush", "Jeder Sieg über einen Gegner: +10 % Angriffstempo (bis zu fünfmal)", "Each enemy defeated: +10 % attack speed (up to five times)"),
      ("Unsterbliche Wut", "Undying Rage", "Einmal pro Leben: überlebt einen tödlichen Treffer und wütet 3 s unverwundbar", "Once per life: survives a lethal hit and rages invulnerable for 3 s")]),
    ("alchemist", "Alchemist", "Alchemist", 1, True,
     "Wirft Tränke: Säure für die Gegner, Heilung und Stärkung für die eigene Truppe.",
     "Throws potions: acid for the enemy, healing and strength for your own troops.",
     [("Heilkessel", "Healing Cauldron", "Jeder 4. Wurf: ein Kessel heilt Verbündete ringsum 5 s lang", "Every 4th throw: a cauldron heals nearby allies for 5 s"),
      ("Schutztrank", "Protection Potion", "Jeder 4. Wurf legt Schutzschilde um Verbündete ringsum", "Every 4th throw shields nearby allies")]),
    ("necromancer", "Nekromant", "Necromancer", 2, True,
     "Lässt Skelette für dich kämpfen und wird mit jedem gefallenen Gegner stärker.",
     "Makes skeletons fight for you and grows stronger with every fallen enemy.",
     [("Seelenernte", "Soul Harvest", "Stirbt ein Gegner in der Nähe: heilt 5 % und +4 % Schaden (bis zu zehnmal)", "When a nearby enemy dies: heals 5 % and +4 % damage (up to ten times)"),
      ("Totenheer", "Army of the Dead", "Jeder 5. Zauber: zwei Skelette erheben sich", "Every 5th spell: two skeletons rise")]),
    ("paladin", "Paladin", "Paladin", 2, False,
     "Heiliger Krieger: betäubt, heilt seine Verbündeten und ist kaum totzukriegen.",
     "Holy warrior: stuns, heals his allies and is hard to bring down.",
     [("Gottesschild", "Divine Shield", "Einmal pro Leben bei wenig Leben: 3 s unverwundbar und heilt 25 %", "Once per life at low health: invulnerable for 3 s and heals 25 %"),
      ("Hammer des Gerichts", "Hammer of Judgment", "Erster und jeder 5. Schlag: ein Lichthammer fällt, Flächenschaden und Betäubung", "First and every 5th blow: a hammer of light falls, area damage and stun")]),
    ("seraph", "Seraph", "Seraph", 2, True,
     "Ein Engel über dem Schlachtfeld: Schutzschilde, Segen und Wiedergeburt für gefallene Verbündete.",
     "An angel above the battlefield: shields, blessings and rebirth for fallen allies.",
     [("Göttliches Licht", "Divine Light", "Jeder 5. Zauber: Lichtsäule heilt Verbündete um 30 % und versengt Gegner", "Every 5th spell: a pillar of light heals allies by 30 % and scorches enemies"),
      ("Engelsflügel", "Angel Wings", "Einmal pro Leben bei wenig Leben: 3 s unverwundbar und heilt 25 %", "Once per life at low health: invulnerable for 3 s and heals 25 %")]),
    ("druid", "Druidin", "Druid", 2, True,
     "Hält Gegner mit Wurzeln fest, ruft Mondfeuer und lässt Heilhaine wachsen.",
     "Holds enemies in place with roots, calls moonfire and grows healing groves.",
     [("Dornenhagel", "Thorn Hail", "Zaubert zwei Geschosse auf einmal", "Casts two projectiles at once"),
      ("Wildwuchs", "Wild Growth", "Jeder 4. Zauber: ein Blütenhain heilt Verbündete 5 s lang", "Every 4th spell: a blossom grove heals allies for 5 s")]),
    ("samurai", "Samurai", "Samurai", 2, False,
     "Der Klingenmeister: ein Hieb, der Reihen spaltet, und tödlich gegen Angeschlagene.",
     "The blade master: one strike splits lines, deadly against the wounded.",
     [("Konter", "Counter", "Wehrt jeden 3. Hieb ab und schlägt sofort zurück", "Parries every 3rd blow and strikes back at once"),
      ("Tausend Schnitte", "Thousand Cuts", "Erster und jeder 5. Hieb: blitzschnelle Schnitte durch bis zu fünf Gegner", "First and every 5th blow: lightning-fast cuts through up to five enemies")]),
    ("ent", "Uralter Ent", "Ancient Ent", 4, False,
     "Ein wandelnder Baumriese. Lässt den Boden beben, hält ganze Wellen mit Wurzeln fest und wächst nach.",
     "A walking giant tree. Shakes the ground, holds whole waves in place with roots and grows back.",
     [("Zorn des Waldes", "Wrath of the Forest", "Erster und jeder 4. Schlag: Wurzeln brechen weit ringsum hervor und halten fest", "First and every 4th blow: roots burst out far around and hold enemies"),
      ("Entwurzeln", "Uproot", "Erster und jeder 5. Schlag packt das Ziel und schleudert es weit zurück", "First and every 5th blow grabs the target and hurls it far back")]),
]

HOME = {
    "en": {
        "tag": "Beta now open · iPhone & Android",
        "lead": "Build your army, upgrade your heroes and storm the enemy castle. A cute but tactical lane battle game – easy to pick up, hard to master.",
        "cta": [("#features", "Discover the game", "ghost"), (DISCORD_URL, "Join our Discord", "ghost")],
        "beta_title": "Play the beta now",
        "beta_lead": "Bannerfall is in open testing. Pick your phone, install the beta and tell us what you think – your feedback shapes the game.",
        "beta_cards": [
            ("ios", "iPhone", [
                ("Install TestFlight", "testflight_app", "Apple’s free app for beta tests."),
                ("Open the beta", "testflight", "Opens Bannerfall in TestFlight – tap “Install” there."),
            ]),
            ("android", "Android", [
                ("Join the tester group", "group", "Sign in with the Google account you use on Google Play, tap “Join group”, then come back here."),
                ("Become a tester", "optin", "Tap “Become a tester” on the page that opens."),
                ("Install from Google Play", "store", "Please stay in the test for at least 14 days."),
            ]),
        ],
        "facts": [("22", "units to collect"), ("6", "worlds to conquer"), ("3", "spells to master"), ("1", "hero to lead them")],
        "how_title": "How a battle works",
        "how": [
            ("Pick your deck", "Choose up to six units before the battle – tanks up front, archers and mages behind."),
            ("Choose your cards", "Every level-up in battle offers three cards: new units, upgrades, abilities or spells. No two battles play the same."),
            ("Storm the castle", "Hold off the waves, break the enemy line and tear down their castle before yours falls."),
        ],
        "features_title": "What awaits you",
        "features": [
            ("battle", "Swarm battles", "Waves of goblins, orcs and the undead crash into your army. Hold the line, then break through when the battle frenzy begins and every castle takes extra damage."),
            ("spell", "Rain fire from the sky", "Time your spells: fire rain scorches whole groups, ice rain freezes waves in place, battle blessing drives your troops into a frenzy. Every spell grows stronger with you."),
            ("cards", "A new choice every level", "Each battle builds up differently. Do you bring in a new unit, make your samurai stronger or unlock a special ability? Rare epic choices can turn a lost battle around."),
            ("unit", "Collect, level up, ascend", "Find unit parts in battles and chests, level your units up and ascend them twice – they visibly transform and learn new abilities. From common to mythic, every unit plays differently."),
            ("talents", "Shape every unit with talents", "Each unit has two talent paths with three abilities each. Only abilities you have learned appear as purple cards in battle, so your choices decide how a unit fights. The last talents you reach are the strongest."),
            ("forge", "Forge your own gear", "Gather iron, wood, leather and elemental materials, then forge weapons, helmets, armor, rings and amulets in the smithy. Fire burns, ice slows, poison eats away, lightning jumps, light heals – equip your units and your hero and collect over 80 items."),
            ("home", "A long campaign", "Fight through six worlds from green meadows to the land of the undead and beyond. Each biome has its own rules: it weakens one effect and strengthens another, so a change of deck can win the day. Expand your village, beat a giant boss in the daily boss dungeon, raid the element dungeons for materials and climb the weekly tournament."),
            ("raid", "The Great Raid", "Eight bosses wait in the arena, and the ones you defeat stay down until Monday. Only the raid drops the legendary Shadow Set."),
            ("sets", "The Shadow Set", "Four legendary pieces in black, violet and gold. You can see them on your unit, every unit wears its own version, and a full set grants that unit its own special ability."),
            ("victory", "Rewards that matter", "Every win brings gold, unit parts and materials. Daily quests, the quest pass, chests, achievements, unit mastery and the leaderboard keep you coming back for one more battle."),
        ],
        "fair_title": "Fair to play",
        "fair": [
            ("Free to play", "The whole campaign can be played without paying."),
            ("No forced ads", "Videos only when you choose them – for example to double a reward. Or buy “Ad-free” once."),
            ("No energy system", "Play as many battles as you like, whenever you like."),
            ("Your progress is safe", "Cloud backup and a transfer code for your next phone."),
        ],
        "shots_title": "Screenshots",
        "units_title": "Meet your army",
        "units_lead": "22 units, each with its own abilities – and every one transforms twice as it ascends. Tap a form to see it.",
        "forms": ["Base", "Ascension I", "Ascension II"],
        "ranged": ("Ranged", "Melee"),
        "prev": "Previous", "next": "Next",
        "shots": ["battle", "spell", "cards", "unit", "talents", "forge", "sets", "raid", "units", "home", "victory"],
        "faq_title": "Questions",
        "faq": [
            ("When does Bannerfall come out?", "We're currently testing the game with players on iPhone (TestFlight) and Android (Google Play). The release in the App Store and on Google Play follows once the feedback is in – join the beta and help shape it."),
            ("Is there an Android version?", "Yes! The Android beta runs on Google Play – use the Android button at the top of this page."),
            ("Does the game cost anything?", "No. Bannerfall is free. There are optional purchases like gem packs, the quest pass and “Ad-free”, but everything can be reached by playing."),
            ("Which languages are supported?", "English and German. The game follows your device language and can be switched in the settings."),
            ("Who makes Bannerfall?", "Bannerfall is an indie game by Jakob Ehmann from Austria."),
        ],
        "end_title": "Want to play before everyone else?",
        "end_text": "Join the beta on iPhone or Android – it only takes a minute. Your feedback shapes the game.",
        "end_cta": "Join the beta",
    },
    "de": {
        "tag": "Betatest läuft · iPhone & Android",
        "lead": "Stell deine Armee zusammen, werte deine Helden auf und stürme die gegnerische Burg. Ein niedliches, aber taktisches Lane-Battle-Spiel – schnell gelernt, schwer gemeistert.",
        "cta": [("#features", "Spiel entdecken", "ghost"), (DISCORD_URL, "Zum Discord", "ghost")],
        "beta_title": "Jetzt die Beta spielen",
        "beta_lead": "Bannerfall ist im offenen Test. Wähl dein Handy, installier die Beta und sag uns, wie sie dir gefällt – dein Feedback formt das Spiel.",
        "beta_cards": [
            ("ios", "iPhone", [
                ("TestFlight installieren", "testflight_app", "Die kostenlose App von Apple für Betatests."),
                ("Beta öffnen", "testflight", "Öffnet Bannerfall in TestFlight – dort „Installieren“ tippen."),
            ]),
            ("android", "Android", [
                ("Der Testergruppe beitreten", "group", "Mit dem Google-Konto des Play Stores anmelden, „Gruppe beitreten“ tippen und hierher zurückkommen."),
                ("Tester werden", "optin", "Auf der Seite, die sich öffnet, „Tester werden“ tippen."),
                ("Bei Google Play installieren", "store", "Bitte mindestens 14 Tage im Test bleiben."),
            ]),
        ],
        "facts": [("22", "Einheiten zum Sammeln"), ("6", "Welten zum Erobern"), ("3", "Zauber zum Meistern"), ("1", "Held, der sie anführt")],
        "how_title": "So läuft ein Kampf",
        "how": [
            ("Deck wählen", "Nimm bis zu sechs Einheiten mit in den Kampf – vorne die Tanks, dahinter Bogenschützen und Magier."),
            ("Karten ziehen", "Bei jedem Stufenaufstieg im Kampf wählst du aus drei Karten: neue Einheiten, Verbesserungen, Fähigkeiten oder Zauber. Kein Kampf läuft gleich."),
            ("Burg stürmen", "Halte die Wellen auf, durchbrich die Linie des Gegners und reiß seine Burg nieder, bevor deine fällt."),
        ],
        "features_title": "Was dich erwartet",
        "features": [
            ("battle", "Schwarm-Schlachten", "Wellen aus Goblins, Orks und Untoten prallen auf deine Armee. Halte die Linie und brich durch, sobald der Kampfrausch beginnt und jede Burg mehr Schaden nimmt."),
            ("spell", "Feuer vom Himmel", "Setz deine Zauber im richtigen Moment: Feuerregen verbrennt ganze Gruppen, Eisregen friert Wellen ein, der Schlachtsegen treibt deine Truppen an. Jeder Zauber wächst mit dir."),
            ("cards", "Jede Stufe eine neue Wahl", "Jeder Kampf entwickelt sich anders. Holst du eine neue Einheit, machst du deinen Samurai stärker oder schaltest eine Spezialfähigkeit frei? Seltene epische Wahlen drehen auch verlorene Kämpfe."),
            ("unit", "Sammeln, aufwerten, aufsteigen", "Sammle Einheiten-Teile in Kämpfen und Truhen, werte deine Einheiten auf und lass sie zweimal aufsteigen – sie verwandeln sich sichtbar und lernen neue Fähigkeiten. Von normal bis mystisch spielt sich jede Einheit anders."),
            ("talents", "Forme jede Einheit mit Talenten", "Jede Einheit hat zwei Talentwege mit je drei Fähigkeiten. Im Kampf kommen nur gelernte Fähigkeiten als lila Karten, deine Wahl bestimmt also, wie eine Einheit kämpft. Die letzten Talente sind die stärksten."),
            ("forge", "Schmiede deine Ausrüstung", "Sammle Eisen, Holz, Leder und Element-Material und schmiede Waffen, Helme, Rüstungen, Ringe und Amulette. Feuer verbrennt, Eis verlangsamt, Gift zersetzt, Blitz springt über, Licht heilt – rüste Einheiten und Helden aus und sammle über 80 Gegenstände."),
            ("home", "Eine lange Kampagne", "Kämpf dich durch sechs Welten, von der grünen Wiese bis ins Land der Untoten und weiter. Jedes Biom hat eigene Regeln: Es schwächt eine Wirkung und verstärkt eine andere, also lohnt sich oft ein anderes Deck. Bau dein Dorf aus, besiege täglich den Riesenboss im Boss-Verlies, hol dir Material aus den Element-Verliesen und kämpf dich im wöchentlichen Turnier nach oben."),
            ("raid", "Der große Raid", "In der Arena warten acht Bosse, und wen du besiegst, bleibt bis Montag besiegt. Nur der Raid gibt das legendäre Schatten-Set."),
            ("sets", "Das Schatten-Set", "Vier legendäre Teile in Schwarz, Violett und Gold. Du siehst sie an der Einheit, jede Einheit trägt ihre eigene Form, und das volle Set gibt ihr eine eigene Spezialfähigkeit."),
            ("victory", "Belohnungen, die zählen", "Jeder Sieg bringt Gold, Einheiten-Teile und Material. Tägliche Aufgaben, der Quest-Pass, Truhen, Erfolge, Einheiten-Meisterschaft und die Rangliste sorgen für „nur noch einen Kampf“."),
        ],
        "fair_title": "Fair spielbar",
        "fair": [
            ("Kostenlos", "Die ganze Kampagne ist ohne Bezahlen spielbar."),
            ("Keine Zwangswerbung", "Videos nur, wenn du willst – etwa um eine Belohnung zu verdoppeln. Oder einmal „Werbefrei“ kaufen."),
            ("Kein Energiesystem", "Spiel so viele Kämpfe, wie du willst, wann du willst."),
            ("Dein Fortschritt ist sicher", "Sicherung in der Cloud und ein Übertragungscode fürs nächste Handy."),
        ],
        "shots_title": "Bilder aus dem Spiel",
        "units_title": "Deine Armee",
        "units_lead": "22 Einheiten mit eigenen Fähigkeiten – und jede verwandelt sich beim Aufstieg zweimal. Tippe auf eine Stufe, um sie zu sehen.",
        "forms": ["Basis", "Aufstieg I", "Aufstieg II"],
        "ranged": ("Fernkampf", "Nahkampf"),
        "prev": "Zurück", "next": "Weiter",
        "shots": ["battle", "spell", "cards", "unit", "talents", "forge", "sets", "raid", "units", "home", "victory"],
        "faq_title": "Fragen",
        "faq": [
            ("Wann erscheint Bannerfall?", "Gerade testen wir das Spiel auf dem iPhone (TestFlight) und unter Android (Google Play). Der Start im App Store und bei Google Play folgt, sobald das Feedback eingearbeitet ist – mach mit beim Betatest."),
            ("Gibt es eine Android-Version?", "Ja! Die Android-Beta läuft über Google Play – nimm einfach den Android-Knopf oben auf dieser Seite."),
            ("Kostet das Spiel etwas?", "Nein. Bannerfall ist kostenlos. Es gibt freiwillige Käufe wie Edelstein-Pakete, den Quest-Pass und „Werbefrei“, aber alles ist auch durchs Spielen erreichbar."),
            ("Welche Sprachen gibt es?", "Deutsch und Englisch. Das Spiel folgt der Sprache deines Geräts und lässt sich in den Einstellungen umstellen."),
            ("Wer steckt hinter Bannerfall?", "Bannerfall ist ein Indie-Spiel von Jakob Ehmann aus Österreich."),
        ],
        "end_title": "Willst du vor allen anderen spielen?",
        "end_text": "Mach beim Betatest mit, auf dem iPhone oder unter Android – das dauert nur eine Minute. Dein Feedback formt das Spiel.",
        "end_cta": "Beim Betatest mitmachen",
    },
}


# Startseite nach dem iOS-Launch (LAUNCHED = True): ersetzt die Beta-Texte, Android bleibt im offenen Test.
HOME_LAUNCHED = {
    "en": {
        "tag": "Out now on iPhone · Android in open test",
        "beta_title": "Play now",
        "beta_lead": "Bannerfall is out on iPhone and iPad – free. On Android it's in open testing on Google Play, the full release follows soon.",
        "ios_card": ("ios", "iPhone & iPad", [("Download on the App Store", "appstore", "Free – with optional purchases.")]),
        "faq_when": ("When does Bannerfall come out?", "Bannerfall is out now on iPhone and iPad. On Android it's in open testing on Google Play – the full release follows soon."),
        "faq_android": ("Is there an Android version?", "Yes! Android is in open testing on Google Play – use the Android card at the top of this page."),
        "end_title": "Ready to storm the castle?",
        "end_text": "Bannerfall is free on the App Store. On Android, join the open test on Google Play.",
        "end_cta": "Play now",
    },
    "de": {
        "tag": "Jetzt auf dem iPhone · Android im offenen Test",
        "beta_title": "Jetzt spielen",
        "beta_lead": "Bannerfall ist auf iPhone und iPad erschienen – kostenlos. Unter Android läuft der offene Test bei Google Play, der volle Start folgt bald.",
        "ios_card": ("ios", "iPhone & iPad", [("Im App Store laden", "appstore", "Kostenlos – mit freiwilligen Käufen.")]),
        "faq_when": ("Wann erscheint Bannerfall?", "Bannerfall ist jetzt auf iPhone und iPad erschienen. Unter Android läuft der offene Test bei Google Play – der volle Start folgt bald."),
        "faq_android": ("Gibt es eine Android-Version?", "Ja! Android läuft im offenen Test bei Google Play – nimm die Android-Karte oben auf dieser Seite."),
        "end_title": "Bereit, die Burg zu stürmen?",
        "end_text": "Bannerfall ist kostenlos im App Store. Unter Android machst du beim offenen Test bei Google Play mit.",
        "end_cta": "Jetzt spielen",
    },
}


def form_label(text):
    # Auf schmalen Bildschirmen nur „I“/„II“ zeigen, das Wort davor blendet die CSS aus.
    word, _, num = text.rpartition(" ")
    return f'<span class="long">{word} </span>{num}' if word else text


def gold_face(p, text):
    """Goldene Fläche als Bild mit dunkler Schrift als Bildtext: Der Samsung-Browser färbt im Darkmode
    CSS-Farben um (Gold wird braun), Bilder behalten ihren Farbton."""
    return f'<img class="face" src="{p}img/ui/gold.png" alt="" aria-hidden="true"><span class="ink">{text}</span>'


# Beta-Karte des eigenen Handys nach vorne holen und Bilder-Slider (Startseite und Idle-Seite).
PAGE_JS = """// Beta-Knopf des eigenen Handys hervorheben und nach vorne holen.
(function () {
  var ua = navigator.userAgent, mine = /android/i.test(ua) ? 'android' : (/iphone|ipad|ipod/i.test(ua) || (/macintosh/i.test(ua) && 'ontouchend' in document)) ? 'ios' : '';
  var b = mine && document.querySelector('.bcard.' + mine);
  if (b) { b.classList.add('mine'); b.parentNode.prepend(b); }
})();
document.querySelectorAll('.slider').forEach(function (s) {
  var g = s.querySelector('.gallery');
  var imgs = g.querySelectorAll('img');
  var dots = s.querySelectorAll('.dot');
  function current() {
    // Bild, dessen linke Kante am nächsten am Anfang des sichtbaren Bereichs liegt.
    var left = g.getBoundingClientRect().left + parseFloat(getComputedStyle(g).paddingLeft), best = 0, dist = 1e9;
    imgs.forEach(function (im, i) {
      var d = Math.abs(im.getBoundingClientRect().left - left);
      if (d < dist) { dist = d; best = i; }
    });
    return best;
  }
  // Eigene Animation statt scrollTo({behavior: 'smooth'}): das brechen manche Browser zusammen mit dem Einrasten ab.
  var anim = null;
  function go(i) {
    i = (i + imgs.length) % imgs.length;
    var from = g.scrollLeft, to = Math.min(imgs[i].offsetLeft - imgs[0].offsetLeft, g.scrollWidth - g.clientWidth), t0 = null;
    if (anim) cancelAnimationFrame(anim);
    g.style.scrollSnapType = 'none';
    function step(t) {
      if (t0 === null) t0 = t;
      var k = Math.min(1, (t - t0) / 350), e = 1 - Math.pow(1 - k, 3);
      g.scrollLeft = from + (to - from) * e;
      if (k < 1) anim = requestAnimationFrame(step);
      else { anim = null; g.style.scrollSnapType = ''; }
    }
    anim = requestAnimationFrame(step);
  }
  var tick = null;
  g.addEventListener('scroll', function () {
    if (tick) return;
    tick = requestAnimationFrame(function () {
      tick = null;
      var c = current();
      var atEnd = g.scrollLeft >= g.scrollWidth - g.clientWidth - 4;
      dots.forEach(function (d, i) { d.classList.toggle('on', atEnd ? i === dots.length - 1 : i === c); });
    });
  });
  dots.forEach(function (d, i) { d.addEventListener('click', function () { go(i); }); });
  s.querySelectorAll('.arrow').forEach(function (b) {
    b.addEventListener('click', function () {
      var atEnd = g.scrollLeft >= g.scrollWidth - g.clientWidth - 4;
      var dir = +b.dataset.dir;
      if (dir > 0 && atEnd) go(0); else go(current() + dir);
    });
  });
  // Mit der Maus ziehen (am Handy wischt der Browser selbst).
  var down = false, x0 = 0, l0 = 0;
  g.addEventListener('pointerdown', function (e) {
    if (e.pointerType !== 'mouse') return;
    down = true; x0 = e.clientX; l0 = g.scrollLeft; g.classList.add('drag');
  });
  window.addEventListener('pointermove', function (e) { if (down) g.scrollLeft = l0 - (e.clientX - x0); });
  window.addEventListener('pointerup', function () {
    if (!down) return;
    down = false; g.classList.remove('drag'); go(current());
  });
  g.addEventListener('dragstart', function (e) { e.preventDefault(); });
});
"""


def home(lang):
    p = T[lang]["prefix"]
    h = HOME[lang]
    if LAUNCHED:
        l = HOME_LAUNCHED[lang]
        h = {**h, **{k: l[k] for k in ("tag", "beta_title", "beta_lead", "end_title", "end_text", "end_cta")},
             "beta_cards": [l["ios_card"]] + [c for c in h["beta_cards"] if c[0] != "ios"],
             "faq": [l["faq_when"], l["faq_android"]] + h["faq"][2:]}
    img = lambda n: f"{p}img/{lang}/{n}.jpg"
    beta = f"mailto:{CONTACT}?subject=" + ("Bannerfall%20Beta" if lang == "en" else "Bannerfall%20Betatest")
    urls = {"testflight_app": TESTFLIGHT_APP_URL, "testflight": TESTFLIGHT_URL, "group": ANDROID_BETA_URL,
            "optin": ANDROID_OPTIN_URL, "store": ANDROID_STORE_URL, "appstore": APP_STORE_URL}
    # Je Handy eine Karte mit nummerierten Schritten; die Nummer steht als Kreis neben dem Knopf (nicht im Goldbild).
    beta_cards = "".join(
        f'<div class="bcard {cls}"><h3>{name}</h3><ol class="asteps">'
        + "".join(f'<li><span class="snum">{i + 1}</span><div><a class="btn gold" href="{urls[k]}" target="_blank" rel="noopener">{gold_face(p, t)}</a><p>{x}</p></div></li>'
                  for i, (t, k, x) in enumerate(steps))
        + '</ol></div>'
        for cls, name, steps in h["beta_cards"])
    ctas = "".join(f'<a class="btn {kind}" href="{href}">{gold_face(p, label) if kind == "gold" else label}</a>' for href, label, kind in h["cta"])
    facts = "".join(f'<div class="fact"><b>{n}</b><span>{t}</span></div>' for n, t in h["facts"])
    how = "".join(f'<li class="step"><span class="num">{gold_face(p, i + 1)}</span><h3>{t}</h3><p>{x}</p></li>' for i, (t, x) in enumerate(h["how"]))
    feats = "".join(
        f'<article class="row{" flip" if i % 2 else ""}"><div class="shot"><img src="{img(n)}" alt="{t}" loading="lazy" width="720" height="1280"></div>'
        f'<div class="copy"><h3>{t}</h3><p>{x}</p></div></article>'
        for i, (n, t, x) in enumerate(h["features"])
    )
    fair = "".join(f'<div class="feature"><h3>{t}</h3><p>{x}</p></div>' for t, x in h["fair"])
    shots = "".join(f'<img src="{img(n)}" alt="Bannerfall" loading="lazy" width="720" height="1280">' for n in h["shots"])
    dots = "".join(f'<button type="button" class="dot{" on" if i == 0 else ""}" aria-label="{i + 1}"></button>' for i in range(len(h["shots"])))
    lang_i = 0 if lang == "de" else 1
    cards = []
    for uid, n_de, n_en, rar, ranged, t_de, t_en, abil in UNITS:
        name = n_de if lang == "de" else n_en
        forms = "".join(
            f'<button type="button" class="form{" on" if t == 0 else ""}" data-src="{p}img/units/{uid}_{t}.png" aria-pressed="{"true" if t == 0 else "false"}">{form_label(h["forms"][t])}</button>'
            for t in range(3))
        abils = "".join(f'<li><b>{a[lang_i]}</b> <span>{a[2 + lang_i]}</span></li>' for a in abil)
        cards.append(
            f'<article class="unit r{rar}"><div class="pic"><img src="{p}img/units/{uid}_0.png" alt="{name}" loading="lazy" width="360" height="360"></div>'
            f'<div class="forms">{forms}</div>'
            f'<div class="meta"><span class="rar">{RARITY[lang][rar]}</span><span class="kind">{h["ranged"][0 if ranged else 1]}</span></div>'
            f'<h3>{name}</h3><p>{t_de if lang == "de" else t_en}</p><ul>{abils}</ul></article>')
    units = "".join(cards)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in h["faq"])
    body = f"""
<main>
<section class="hero">
<div>
<span class="tag">{gold_face(p, h["tag"])}</span>
<h1>Bannerfall</h1>
<p class="sub">Tiny Battle</p>
<p class="lead">{h["lead"]}</p>
<div class="cta">{ctas}</div>
</div>
<div class="phones">
<div class="phone back"><img src="{img("spell")}" alt="" width="720" height="1280"></div>
<div class="phone"><img src="{img("battle")}" alt="Bannerfall" width="720" height="1280"></div>
</div>
</section>
<section class="beta" id="beta"><h2>{h["beta_title"]}</h2><p class="section-lead">{h["beta_lead"]}</p><div class="bcards">{beta_cards}</div></section>
<section class="facts">{facts}</section>
<section class="slider"><div class="slider-head"><h2>{h["shots_title"]}</h2><div class="arrows"><button type="button" class="arrow" data-dir="-1" aria-label="{h["prev"]}">{gold_face(p, "‹")}</button><button type="button" class="arrow" data-dir="1" aria-label="{h["next"]}">{gold_face(p, "›")}</button></div></div><div class="gallery">{shots}</div><div class="dots">{dots}</div></section>
<section><h2>{h["how_title"]}</h2><ol class="steps">{how}</ol></section>
<section id="features"><h2>{h["features_title"]}</h2><div class="rows">{feats}</div></section>
<section id="units"><h2>{h["units_title"]}</h2><p class="section-lead">{h["units_lead"]}</p><div class="units">{units}</div></section>
<section><h2>{h["fair_title"]}</h2><div class="features four">{fair}</div></section>
<section class="faq"><h2>{h["faq_title"]}</h2>{faq}</section>
<section class="final"><h2>{h["end_title"]}</h2><p>{h["end_text"]}</p><div class="cta"><a class="btn gold" href="#beta">{gold_face(p, h["end_cta"])}</a><a class="btn ghost" href="{DISCORD_URL}" target="_blank" rel="noopener">Discord</a></div></section>
</main>"""
    # Slider: Pfeile blättern eine Bildbreite weiter, mit der Maus lässt er sich ziehen.
    # Einheiten: Klick auf eine Stufe tauscht das Bild.
    body += "<script>\n" + PAGE_JS + """document.querySelectorAll('.unit').forEach(function (u) {
  var img = u.querySelector('.pic img');
  u.querySelectorAll('.form').forEach(function (b) {
    b.addEventListener('click', function () {
      u.querySelectorAll('.form').forEach(function (o) { o.classList.remove('on'); o.setAttribute('aria-pressed', 'false'); });
      b.classList.add('on'); b.setAttribute('aria-pressed', 'true');
      img.src = b.dataset.src;
    });
  });
});
</script>"""
    page(lang, "index.html", "Bannerfall: Tiny Battle", body, h["lead"])


def support(lang):
    if lang == "en":
        body = f"""<main class="doc">
<h1>Support</h1>
<p>Questions, feedback, a bug or a purchase problem? Write to <a href="mailto:{CONTACT}?subject=Bannerfall">{CONTACT}</a>. Please include your <strong>player ID</strong> (Settings in the game, shown at the bottom) and your device model.</p>
<p>You can also report bugs, share decks and ask questions in our <a href="{DISCORD_URL}">Discord</a>.</p>
<h2>Frequently asked questions</h2>
<p><strong>I bought something but didn't receive it.</strong><br>Open Settings in the game and tap “Restore purchases”. If that doesn't help, email us with your player ID and the date of purchase.</p>
<p><strong>How do I move my progress to a new phone?</strong><br>On the old phone: Settings → “Transfer progress” → create a code. Enter the code on the new phone within 24 hours.</p>
<p><strong>How do I delete my data?</strong><br>Email us with your player ID and we'll delete your save, leaderboard entry and statistics. See also the <a href="privacy.html">privacy policy</a>.</p>
<p><strong>Can I join the beta?</strong><br>Yes! iPhone: install TestFlight, then open <a href="{TESTFLIGHT_URL}">the beta link</a>. Android: join the <a href="{ANDROID_BETA_URL}">tester group</a>, open <a href="https://play.google.com/apps/testing/de.jakobehmann.bannerfall">this link</a>, tap “Become a tester” and <a href="{ANDROID_STORE_URL}">install from Google Play</a>.</p>
</main>"""
        title = "Support – Bannerfall"
    else:
        body = f"""<main class="doc">
<h1>Support</h1>
<p>Fragen, Feedback, ein Fehler oder ein Problem mit einem Kauf? Schreib an <a href="mailto:{CONTACT}?subject=Bannerfall">{CONTACT}</a>. Bitte gib deine <strong>Spieler-ID</strong> an (in den Einstellungen des Spiels ganz unten) und dein Gerätemodell.</p>
<p>Fehler melden, Decks zeigen und Fragen stellen kannst du auch in unserem <a href="{DISCORD_URL}">Discord</a> (dort gibt es einen deutschen Kanal).</p>
<h2>Häufige Fragen</h2>
<p><strong>Ich habe etwas gekauft, aber nicht erhalten.</strong><br>Öffne im Spiel die Einstellungen und tippe auf „Käufe wiederherstellen“. Hilft das nicht, schreib uns mit Spieler-ID und Kaufdatum.</p>
<p><strong>Wie nehme ich meinen Spielstand aufs neue Handy mit?</strong><br>Auf dem alten Handy: Einstellungen → „Spielstand übertragen“ → Code erstellen. Den Code innerhalb von 24 Stunden auf dem neuen Handy eingeben.</p>
<p><strong>Wie lösche ich meine Daten?</strong><br>Schreib uns mit deiner Spieler-ID, dann löschen wir Spielstand, Ranglisten-Eintrag und Statistik. Siehe auch die <a href="datenschutz.html">Datenschutzerklärung</a>.</p>
<p><strong>Kann ich beim Betatest mitmachen?</strong><br>Ja! iPhone: TestFlight installieren, dann <a href="{TESTFLIGHT_URL}">den Beta-Link</a> öffnen. Android: der <a href="{ANDROID_BETA_URL}">Testergruppe</a> beitreten, <a href="https://play.google.com/apps/testing/de.jakobehmann.bannerfall">diesen Link</a> öffnen, „Tester werden“ tippen und <a href="{ANDROID_STORE_URL}">über Google Play installieren</a>.</p>
</main>"""
        title = "Support – Bannerfall"
    page(lang, "support.html", title, body)


ADDRESS = "Jakob Ehmann<br>Am Wald 7<br>8071 Hausmannstätten<br>Österreich / Austria"


def imprint(lang):
    if lang == "en":
        body = f"""<main class="doc">
<h1>Imprint</h1>
<p class="note">Information according to § 5 E-Commerce Act (ECG) and disclosure according to § 25 Media Act (MedienG), Austria.</p>
<h2>Provider</h2>
<p>{ADDRESS}</p>
<p>Email: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
<h2>Business purpose</h2>
<p>Development and distribution of software (game “Bannerfall: Tiny Battle” for iOS and Android).</p>
<h2>Editorial line (§ 25 MedienG)</h2>
<p>This website provides information about the game “Bannerfall: Tiny Battle” as well as the related legal texts and support contact.</p>
<h2>Online dispute resolution</h2>
<p>Consumers can submit complaints to the EU online dispute resolution platform: <a href="https://ec.europa.eu/consumers/odr">ec.europa.eu/consumers/odr</a>. You can also send complaints to the email address above.</p>
<h2>Copyright</h2>
<p>The contents of this website and the game (texts, graphics, design) are protected by copyright. Third-party graphics are used under license.</p>
</main>"""
        page(lang, "imprint.html", "Imprint – Bannerfall", body)
    else:
        body = f"""<main class="doc">
<h1>Impressum</h1>
<p class="note">Informationspflicht laut § 5 E-Commerce-Gesetz (ECG) und Offenlegung laut § 25 Mediengesetz (MedienG).</p>
<h2>Diensteanbieter</h2>
<p>{ADDRESS.replace(" / Austria", "")}</p>
<p>E-Mail: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
<h2>Unternehmensgegenstand</h2>
<p>Entwicklung und Vertrieb von Software (Spiel „Bannerfall: Tiny Battle“ für iOS und Android).</p>
<h2>Blattlinie / Offenlegung (§ 25 MedienG)</h2>
<p>Diese Website informiert über das Spiel „Bannerfall: Tiny Battle“ und stellt die zugehörigen Rechtstexte sowie Support-Kontaktmöglichkeiten bereit.</p>
<h2>Online-Streitbeilegung</h2>
<p>Verbraucher haben die Möglichkeit, Beschwerden an die Online-Streitbeilegungsplattform der EU zu richten: <a href="https://ec.europa.eu/consumers/odr">ec.europa.eu/consumers/odr</a>. Du kannst allfällige Beschwerden auch an die oben angegebene E-Mail-Adresse richten.</p>
<h2>Urheberrecht</h2>
<p>Die Inhalte dieser Website und des Spiels (Texte, Grafiken, Design) sind urheberrechtlich geschützt. Grafiken Dritter werden unter Lizenz verwendet.</p>
</main>"""
        page(lang, "impressum.html", "Impressum – Bannerfall", body)


def privacy(lang):
    if lang == "en":
        rows = [
            ("Random anonymous player ID (created by Firebase Authentication)", "Assigning your save game, protection against access by others", "Art. 6(1)(b) GDPR (providing the game)"),
            ("Save game (progress, units, resources, purchases in the game), chosen language", "Cloud backup, transfer to a new device", "Art. 6(1)(b) GDPR"),
            ("Game Center identifiers (iPhone only, if you are signed in to Game Center: game-specific identifiers from Apple, passed to Firebase Authentication)", "Restoring your save game on a new device or after reinstalling", "Art. 6(1)(b) GDPR"),
            ("Player name you choose, avatar and number of cleared stages", "Display in the public leaderboard and in your friends' lists", "Art. 6(1)(b) GDPR"),
            ("Friends: your friend list (in your save game), daily greetings (your player ID, player name and the day) and invite codes you enter (your player ID and name, the inviting player's ID, whether chapter 1 was cleared)", "Friends, greetings and invite rewards", "Art. 6(1)(b) GDPR"),
            ("Game events (e.g. battle won/lost, stage, unit levels, spells used, purchases made yes/no), platform, app version", "Improving difficulty and game balance", "Art. 6(1)(f) GDPR (legitimate interest in a fair, balanced game)"),
            ("Advertising data processed by Google AdMob (see section 4)", "Showing optional reward videos", "Art. 6(1)(a) GDPR (consent) for personalized ads; otherwise Art. 6(1)(f) GDPR"),
        ]
        table = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
        body = f"""<main class="doc">
<h1>Privacy Policy</h1>
<p class="note">For the game “Bannerfall: Tiny Battle” (iOS and Android) and this website. Last updated: {UPDATED['en']}.</p>
<h2>1. Controller</h2>
<p>{ADDRESS}<br>Email: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
<h2>2. Data processed by the game</h2>
<div class="table-scroll"><table><tr><th>Data</th><th>Purpose</th><th>Legal basis</th></tr>{table}</table></div>
<p>The game does <strong>not</strong> collect your real name, email address, phone number, contacts or precise location. On iOS the game does not ask for permission to track you across apps (App Tracking Transparency); the advertising identifier (IDFA) is therefore not available to the game or to AdMob. On Android, AdMob may use the Android advertising ID (see section 4); you can reset or delete it at any time in your device settings. <strong>Visible to other players</strong> are your player name, avatar and cleared stages; your friends also see your greetings. On iOS your player ID and sign-in token are also kept in your device's keychain so your save game comes back after reinstalling; this data stays on your device. Please don't use your real name as player name.</p>
<h2>3. Google Firebase</h2>
<p>Save games, leaderboard entries, greetings, invitations and game events are stored with Google Firebase (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Ireland) in the data center <strong>Frankfurt am Main (europe-west3)</strong>. Google acts as processor. A transfer to third countries cannot be completely ruled out for Google services; Google relies on the EU-US Data Privacy Framework and standard contractual clauses.</p>
<h2>4. Advertising (Google AdMob)</h2>
<p>The game offers optional reward videos (e.g. to double the reward after a battle). These are provided by Google AdMob (Google Ireland Limited). When an ad is requested or shown, Google processes data such as your IP address, device and app information, the app-specific vendor identifier (iOS) or the Android advertising ID (Android) and your interactions with the ad, to deliver ads, measure them and prevent fraud. In the EU/EEA, the UK and Switzerland the game asks for your <strong>consent</strong> before personalized ads are shown (consent dialog by Google). Without consent, only non-personalized ads are shown. You can change your choice at any time under Settings → “Privacy settings” in the game. If you buy “Ad-free”, no ad videos are shown. More: <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from apps that use its services</a>.</p>
<h2>5. In-app purchases</h2>
<p>Purchases are processed exclusively by Apple (App Store) or Google (Google Play). We do not receive your payment details; we only receive confirmation of which product was bought, to credit it in the game.</p>
<h2>6. Retention</h2>
<p>Save game, leaderboard entry and game events are stored as long as the player ID is used and deleted no later than 24 months after the last use. Transfer codes expire after 24 hours.</p>
<h2>7. Your rights</h2>
<p>You have the right to access, rectification, erasure, restriction of processing, data portability and objection (Art. 15–21 GDPR), and to withdraw your consent at any time with effect for the future. To delete your data, an email with your player ID (shown in the game's settings) to <a href="mailto:{CONTACT}">{CONTACT}</a> is enough. You also have the right to lodge a complaint with a supervisory authority, in Austria the Datenschutzbehörde (<a href="https://www.dsb.gv.at">dsb.gv.at</a>).</p>
<h2>8. Children</h2>
<p>The game is not directed at children under 13. In the EU, personalized advertising requires the consent of a parent or guardian for users under 16; younger players should not consent to personalized ads.</p>
<h2>9. This website</h2>
<p>This website is hosted by GitHub Pages (GitHub Inc., USA). When you visit it, GitHub processes technical access data (e.g. IP address) to deliver the page and for security. Fonts are loaded from Google Fonts (Google Ireland Limited), which also receives your IP address. The website does not use cookies or tracking.</p>
<h2>10. Changes</h2>
<p>We will update this privacy policy when the game or the law changes. The current version is always available on this page.</p>
</main>"""
        page(lang, "privacy.html", "Privacy Policy – Bannerfall", body)
    else:
        rows = [
            ("Zufällige, anonyme Spieler-Kennung (von Firebase Authentication erzeugt)", "Zuordnung des Spielstands, Schutz vor fremdem Zugriff", "Art. 6 Abs. 1 lit. b DSGVO (Bereitstellung des Spiels)"),
            ("Spielstand (Fortschritt, Einheiten, Ressourcen, Käufe im Spiel), gewählte Sprache", "Sicherung in der Cloud, Übertragung auf ein neues Gerät", "Art. 6 Abs. 1 lit. b DSGVO"),
            ("Game-Center-Kennungen (nur iPhone, wenn du in Game Center angemeldet bist: spielbezogene Kennungen von Apple, an Firebase Authentication übermittelt)", "Wiederherstellen des Spielstands auf einem neuen Gerät oder nach Neuinstallation", "Art. 6 Abs. 1 lit. b DSGVO"),
            ("Selbst gewählter Spielername, Profilbild und Anzahl geschaffter Stufen", "Anzeige in der öffentlichen Rangliste und in den Freundeslisten anderer Spieler", "Art. 6 Abs. 1 lit. b DSGVO"),
            ("Freunde: deine Freundesliste (im Spielstand), tägliche Grüße (deine Spieler-Kennung, dein Spielername und der Tag) und eingegebene Einladungs-Codes (deine Spieler-Kennung und dein Name, die Kennung des Einladenden, ob Kapitel 1 geschafft ist)", "Freunde, Grüße und Einladungs-Belohnungen", "Art. 6 Abs. 1 lit. b DSGVO"),
            ("Spielereignisse (z. B. Kampf gewonnen/verloren, Stufe, Einheiten-Level, genutzte Zauber, schon gekauft ja/nein), Plattform, App-Version", "Verbesserung von Schwierigkeit und Spielbalance", "Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einem fairen, ausgewogenen Spiel)"),
            ("Werbedaten, verarbeitet von Google AdMob (siehe Abschnitt 4)", "Anzeige freiwilliger Belohnungs-Videos", "Art. 6 Abs. 1 lit. a DSGVO (Einwilligung) für personalisierte Werbung, sonst Art. 6 Abs. 1 lit. f DSGVO"),
        ]
        table = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
        body = f"""<main class="doc">
<h1>Datenschutzerklärung</h1>
<p class="note">Für das Spiel „Bannerfall: Tiny Battle“ (iOS und Android) und diese Website. Stand: {UPDATED['de']}.</p>
<h2>1. Verantwortlicher</h2>
<p>{ADDRESS.replace(" / Austria", "")}<br>E-Mail: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
<h2>2. Welche Daten das Spiel verarbeitet</h2>
<div class="table-scroll"><table><tr><th>Daten</th><th>Zweck</th><th>Rechtsgrundlage</th></tr>{table}</table></div>
<p>Das Spiel erhebt <strong>keine</strong> echten Namen, E-Mail-Adressen, Telefonnummern, Kontakte oder genauen Standortdaten. Unter iOS fragt das Spiel nicht nach der Erlaubnis, dich app-übergreifend zu verfolgen (App Tracking Transparency); die Werbe-ID (IDFA) steht dem Spiel und AdMob daher nicht zur Verfügung. Unter Android kann AdMob die Android-Werbe-ID verwenden (siehe Abschnitt 4); du kannst sie jederzeit in den Geräteeinstellungen zurücksetzen oder löschen. <strong>Für andere Spieler sichtbar</strong> sind dein Spielername, dein Profilbild und deine geschafften Stufen; deine Freunde sehen außerdem deine Grüße. Unter iOS liegen Spieler-Kennung und Anmelde-Token zusätzlich im Schlüsselbund deines Geräts, damit der Spielstand nach dem Neuinstallieren zurückkommt; diese Daten bleiben auf deinem Gerät. Bitte verwende keinen echten Namen als Spielernamen.</p>
<h2>3. Google Firebase</h2>
<p>Spielstände, Ranglisten-Einträge, Grüße, Einladungen und Spielereignisse werden bei Google Firebase (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland) im Rechenzentrum <strong>Frankfurt am Main (europe-west3)</strong> gespeichert. Google ist Auftragsverarbeiter. Eine Übermittlung in Drittländer kann bei Google-Diensten nicht vollständig ausgeschlossen werden; Google stützt sich dafür auf das EU-US Data Privacy Framework und Standardvertragsklauseln.</p>
<h2>4. Werbung (Google AdMob)</h2>
<p>Das Spiel bietet freiwillige Belohnungs-Videos an (z. B. um die Belohnung nach einem Kampf zu verdoppeln). Diese stammen von Google AdMob (Google Ireland Limited). Beim Anfordern und Anzeigen einer Anzeige verarbeitet Google Daten wie IP-Adresse, Geräte- und App-Informationen, die app-spezifische Hersteller-Kennung (iOS) bzw. die Android-Werbe-ID (Android) und deine Interaktionen mit der Anzeige, um Anzeigen auszuliefern, zu messen und Betrug zu verhindern. In der EU/im EWR, im Vereinigten Königreich und in der Schweiz fragt das Spiel vor personalisierter Werbung nach deiner <strong>Einwilligung</strong> (Einwilligungsdialog von Google). Ohne Einwilligung werden nur nicht personalisierte Anzeigen gezeigt. Deine Auswahl kannst du jederzeit im Spiel unter Einstellungen → „Datenschutz-Einstellungen“ ändern. Mit „Werbefrei“ werden keine Werbevideos angezeigt. Mehr dazu: <a href="https://policies.google.com/technologies/partner-sites?hl=de">Wie Google Daten aus Apps verwendet</a>.</p>
<h2>5. Käufe im Spiel</h2>
<p>Käufe werden ausschließlich von Apple (App Store) bzw. Google (Google Play) abgewickelt. Wir erhalten keine Zahlungsdaten, sondern nur die Bestätigung, welches Produkt gekauft wurde, um es im Spiel gutzuschreiben.</p>
<h2>6. Speicherdauer</h2>
<p>Spielstand, Ranglisten-Eintrag und Spielereignisse werden gespeichert, solange die Spieler-Kennung genutzt wird, und spätestens 24 Monate nach der letzten Nutzung gelöscht. Übertragungscodes verfallen nach 24 Stunden.</p>
<h2>7. Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch (Art. 15–21 DSGVO) sowie das Recht, eine Einwilligung jederzeit mit Wirkung für die Zukunft zu widerrufen. Für eine Löschung genügt eine E-Mail mit deiner Spieler-Kennung (in den Einstellungen des Spiels) an <a href="mailto:{CONTACT}">{CONTACT}</a>. Außerdem kannst du dich bei einer Aufsichtsbehörde beschweren, in Österreich bei der Datenschutzbehörde (<a href="https://www.dsb.gv.at">dsb.gv.at</a>).</p>
<h2>8. Kinder</h2>
<p>Das Spiel richtet sich nicht an Kinder unter 13 Jahren. In der EU braucht personalisierte Werbung bei Nutzern unter 16 Jahren die Zustimmung eines Elternteils oder Erziehungsberechtigten; jüngere Spieler sollten personalisierter Werbung nicht zustimmen.</p>
<h2>9. Diese Website</h2>
<p>Diese Website wird von GitHub Pages (GitHub Inc., USA) bereitgestellt. Beim Aufruf verarbeitet GitHub technische Zugriffsdaten (z. B. IP-Adresse), um die Seite auszuliefern und zur Sicherheit. Schriftarten werden von Google Fonts (Google Ireland Limited) geladen; dabei wird ebenfalls deine IP-Adresse übertragen. Die Website verwendet keine Cookies und kein Tracking.</p>
<h2>10. Änderungen</h2>
<p>Wir passen diese Datenschutzerklärung an, wenn sich das Spiel oder die Rechtslage ändert. Die aktuelle Fassung findest du immer auf dieser Seite.</p>
</main>"""
        page(lang, "datenschutz.html", "Datenschutzerklärung – Bannerfall", body)


def privacy_idle(lang):
    """Datenschutzerklärung für das zweite Spiel „Bannerfall Idle“ (eigenes Firebase-Projekt bannerfall-idle, Frankfurt).
    Stand 11.12.2026: Cloud-Speicher, Spielername, Ranglisten, Wochen-Wettbewerb, Gilden, Freunde, Markthalle mit
    Kaufgesuchen, Arena, Gruppendungeons mit Gruppensuche, Chat (Gilde und gegenseitige Freunde, Meldungen, Sperren),
    Postfach mit Geschenk-Post, Mitsprache, Push-Nachrichten (APNs/FCM), Spielerprüfung gegen Schummeln (alles Firestore
    bzw. Cloud Functions), freiwillige Belohnungs-Videos (AdMob mit UMP-Einwilligung, kein ATT), Einmalkauf „Unterstützer“.
    Statistik nur lokal auf dem Gerät (nicht übertragen). Spieler-Kennung/Token auf iOS im iCloud-Schlüsselbund (synchronisiert, 14.12.2026). Der Weltboss ist seit 14.11.2026 weg. Kommt etwas dazu, hier ergänzen."""
    if lang == "en":
        rows = [
            ("Random anonymous player ID and sign-in token (created by Firebase Authentication). On iPhone both are also kept in your iCloud Keychain (end-to-end encrypted by Apple), so every device with the same Apple ID uses the same save game", "Assigning your save game and online entries, protection against access by others, finding your save game again after reinstalling or on a new iPhone", "Art. 6(1)(b) GDPR (providing the game)"),
            ("Save game (skills, items, gold, progress, settings, friends list) and one backup copy per day (the last 10)", "Cloud backup, restoring after reinstalling, playing on several devices", "Art. 6(1)(b) GDPR"),
            ("Link code from “Link device” (valid for 15 minutes)", "Connecting another device to your save game", "Art. 6(1)(b) GDPR"),
            ("Player name you choose, player number (shown as “Player ID” in the game, derived from the anonymous player ID), experience per skill, defeated enemies, quest points, current activity, guild", "Public rankings, weekly contest, finding and adding friends", "Art. 6(1)(b) GDPR"),
            ("Guild data: guild name, members and their roles, invitations and join requests, contributions to weekly goal, guild boss and raid, guild news (e.g. level 99 reached) and congratulations", "Playing together in a guild", "Art. 6(1)(b) GDPR"),
            ("Hourly summary for this website: the 10 players with the highest total level (player name, guild name, total level), the 5 best guilds of the week (guild name, points), the latest guild news (player name, e.g. “level 99 in Fishing”), and counts without names (how many players are active, what is being trained, experience per skill this week)", "Showing on bannerfall-tinybattle.com/idle what is happening in the game", "Art. 6(1)(f) GDPR (legitimate interest in presenting the game)"),
            ("Cheers between friends (who, day), your votes in polls (“Have your say”), messages and gifts from us in your mailbox", "Social features of the game", "Art. 6(1)(b) GDPR"),
            ("Market hall: your sell and buy orders (item, quantity, price, your player name), sales and purchases, and a market log per day (gold earned and spent, items bought) for 30 days", "Trading items with other players", "Art. 6(1)(b) GDPR"),
            ("Arena and group dungeons: a copy of your levels and gear for others to fight against, your arena rating, your group sign-ups (player name, role, combat level, dungeon) and the course of the group run", "Fights against and together with other players", "Art. 6(1)(b) GDPR"),
            ("Chat in your guild and with friends who added each other: messages (text, player name, time), your list of blocked players, unread markers; reports of messages (who reported which message) and chat blocks", "Chatting with your guild and friends, protection against abuse", "Art. 6(1)(b) GDPR; reports and blocks Art. 6(1)(f) GDPR (legitimate interest in a safe chat)"),
            ("Push token of your device, platform, language and time zone, and which kinds of notifications you turned off (only if you allow notifications)", "Notifications, e.g. when something sold, a friend wrote to you or the guild boss is coming up", "Art. 6(1)(a) GDPR (consent via your device's notification permission)"),
            ("Automatic check of your save game and market activity for progress that isn't possible by playing (experience, gold and items over time, trades between accounts); suspected cases and blocks", "Fair rankings and a fair market, protection against cheating", "Art. 6(1)(f) GDPR (legitimate interest in fair play)"),
            ("Advertising data processed by Google AdMob (see section 4)", "Showing optional reward videos", "Art. 6(1)(a) GDPR (consent) for personalized ads; otherwise Art. 6(1)(f) GDPR"),
        ]
        table = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
        body = f"""<main class="doc">
<h1>Privacy Policy – Bannerfall Idle</h1>
<p class="note">For the game “Bannerfall Idle” (iOS and Android). Last updated: {UPDATED_IDLE['en']}. For “Bannerfall: Tiny Battle” see <a href="privacy.html">this privacy policy</a>.</p>
<h2>1. Controller</h2>
<p>{ADDRESS}<br>Email: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
<h2>2. Data processed by the game</h2>
<div class="table-scroll"><table><tr><th>Data</th><th>Purpose</th><th>Legal basis</th></tr>{table}</table></div>
<p>The game does <strong>not</strong> collect your real name, email address, phone number, contacts or location. The chat only works within your guild and between friends who added each other; there is no open chat with strangers. Links and long numbers can't be sent, and please don't share personal details in the chat. You can report and block messages and turn the chat off in the settings. Reported messages are read by us to protect other players, and we can block someone from the chat. <strong>Visible to other players</strong> are your player name, your player number, your rankings and experience, your current activity (for friends), your guild and its news, your market orders, your levels and gear (in the arena and in group dungeons), and your chat messages (to your guild or the friend you write to). The top of the rankings, the best guilds and guild news can also appear on this website. Please don't use your real name as player name or guild name. The game contains <strong>no analytics or tracking</strong>: a few game events (e.g. video watched, purchase) are only counted on your device and are not transmitted. On iOS the game does not ask for permission to track you across apps (App Tracking Transparency); the advertising identifier (IDFA) is therefore not available to the game or to AdMob. On Android, AdMob may use the Android advertising ID (see section 4); you can reset or delete it at any time in your device settings. On iOS the player ID and sign-in token are additionally stored in your device's keychain, so your save game can be restored after reinstalling the app; this data stays on your device.</p>
<h2>3. Google Firebase</h2>
<p>Save games, link codes, rankings, guild, friend, chat, group and market data are stored with Google Firebase (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Ireland) in the data center <strong>Frankfurt am Main (europe-west3)</strong>; some server functions (e.g. arena and guild boss fights) run in Belgium (europe-west1). Push notifications are delivered by Apple Push Notification service (Apple Distribution International Ltd., Ireland) on iOS and Firebase Cloud Messaging (Google) on Android; they receive the push token and the text of the notification. Google acts as processor. A transfer to third countries cannot be completely ruled out for Google services; Google relies on the EU-US Data Privacy Framework and standard contractual clauses.</p>
<h2>4. Advertising (Google AdMob)</h2>
<p>The game offers optional reward videos (e.g. to make a garden bed ripe right away). Nobody has to watch them, and everything in the game can also be reached without videos. The videos are provided by Google AdMob (Google Ireland Limited). When an ad is requested or shown, Google processes data such as your IP address, device and app information, the app-specific vendor identifier (iOS) or the Android advertising ID (Android) and your interactions with the ad, to deliver ads, measure them and prevent fraud. In the EU/EEA, the UK and Switzerland the game asks for your <strong>consent</strong> before personalized ads are shown (consent dialog by Google). Without consent, only non-personalized ads are shown. You can change your choice at any time under Settings → “Privacy settings (ads)” in the game. With the “Supporter” purchase no ad videos are shown. More: <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from apps that use its services</a>.</p>
<h2>5. In-app purchases</h2>
<p>Purchases are processed exclusively by Apple (App Store) or Google (Google Play). We do not receive your payment details; we only receive confirmation of which product was bought, to credit it in the game.</p>
<h2>6. Retention</h2>
<p>Your save game and the online data linked to your player ID (rankings, guild, friend and market entries) are stored as long as the player ID is used and deleted no later than 24 months after the last use. Of the daily backup copies only the last 10 are kept. Link codes expire after 15 minutes and are deleted when used. Market offers expire after 3 days, the market log after 30 days, group sign-ups after 7 days. Chat messages can be deleted by their sender (and in a guild by its leaders and officers); otherwise they are kept like the other online data. Reports, suspected cases and blocks are kept as long as needed to protect the chat and fair play, and no longer than the rest of your data. The push token is deleted when you turn notifications off.</p>
<h2>7. Your rights</h2>
<p>You have the right to access, rectification, erasure, restriction of processing, data portability and objection (Art. 15–21 GDPR), and to withdraw your consent at any time with effect for the future. To delete your data, send an email to <a href="mailto:{CONTACT}">{CONTACT}</a>. So we can find your data, please include your player number (“Player ID” on the “Competition” page, e.g. #K7Q2-9F4M) or a code from Settings → “Link device” (you don't need to redeem it). You also have the right to lodge a complaint with a supervisory authority, in Austria the Datenschutzbehörde (<a href="https://www.dsb.gv.at">dsb.gv.at</a>).</p>
<h2>8. Children</h2>
<p>The game is not directed at children under 13. In the EU, personalized advertising requires the consent of a parent or guardian for users under 16; younger players should not consent to personalized ads.</p>
<h2>9. This website</h2>
<p>This website is hosted by GitHub Pages (GitHub Inc., USA). When you visit it, GitHub processes technical access data (e.g. IP address) to deliver the page and for security. Fonts are loaded from Google Fonts (Google Ireland Limited), which also receives your IP address. The website does not use cookies or tracking.</p>
<h2>10. Changes</h2>
<p>We will update this privacy policy when the game or the law changes. The current version is always available on this page.</p>
</main>"""
        page(lang, "idle-privacy.html", "Privacy Policy – Bannerfall Idle", body)
    else:
        rows = [
            ("Zufällige, anonyme Spieler-Kennung und Anmelde-Token (von Firebase Authentication erzeugt). Auf dem iPhone liegen beide auch in deinem iCloud-Schlüsselbund (von Apple Ende-zu-Ende verschlüsselt), alle Geräte mit derselben Apple-ID nutzen daher denselben Spielstand", "Zuordnung des Spielstands und der Online-Einträge, Schutz vor fremdem Zugriff, Wiederfinden des Spielstands nach dem Neuinstallieren oder auf einem neuen iPhone", "Art. 6 Abs. 1 lit. b DSGVO (Bereitstellung des Spiels)"),
            ("Spielstand (Fertigkeiten, Gegenstände, Gold, Fortschritt, Einstellungen, Freundesliste) und eine Sicherungskopie pro Tag (die letzten 10)", "Sicherung in der Cloud, Wiederherstellen nach dem Neuinstallieren, Spielen auf mehreren Geräten", "Art. 6 Abs. 1 lit. b DSGVO"),
            ("Code aus „Gerät verbinden“ (15 Minuten gültig)", "Verbinden eines weiteren Geräts mit deinem Spielstand", "Art. 6 Abs. 1 lit. b DSGVO"),
            ("Selbst gewählter Spielername, Spieler-Nr. (aus der Spieler-Kennung abgeleitet), Erfahrung je Fertigkeit, besiegte Gegner, Abenteuer-Punkte, aktuelle Tätigkeit, Gilde", "Öffentliche Ranglisten, Wochen-Wettbewerb, Freunde finden und hinzufügen", "Art. 6 Abs. 1 lit. b DSGVO"),
            ("Gilden-Daten: Gildenname, Mitglieder und ihre Rollen, Einladungen und Beitrittsanfragen, Beiträge zu Wochenziel, Gildenboss und Raid, Gilden-Meldungen (z. B. Stufe 99 erreicht) und Glückwünsche", "Gemeinsames Spielen in einer Gilde", "Art. 6 Abs. 1 lit. b DSGVO"),
            ("Stündliche Zusammenfassung für diese Website: die 10 Spieler mit der höchsten Gesamtstufe (Spielername, Gildenname, Gesamtstufe), die 5 besten Gilden der Woche (Gildenname, Punkte), die neuesten Gilden-Meldungen (Spielername, z. B. „Stufe 99 in Fischen“) sowie Zahlen ohne Namen (wie viele Spieler aktiv sind, was trainiert wird, Erfahrung je Fertigkeit in dieser Woche)", "Auf bannerfall-tinybattle.com/idle zeigen, was im Spiel los ist", "Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse, das Spiel vorzustellen)"),
            ("Anfeuern unter Freunden (wer, an welchem Tag), deine Stimmen bei Abstimmungen („Mitsprache“), Nachrichten und Geschenke von uns in deinem Postfach", "Gemeinsame Funktionen des Spiels", "Art. 6 Abs. 1 lit. b DSGVO"),
            ("Markthalle: deine Angebote und Kaufgesuche (Gegenstand, Menge, Preis, dein Spielername), Verkäufe und Käufe sowie ein Markt-Tagebuch je Tag (eingenommenes und ausgegebenes Gold, gekaufte Waren) für 30 Tage", "Handel mit anderen Spielern", "Art. 6 Abs. 1 lit. b DSGVO"),
            ("Arena und Gruppendungeons: eine Kopie deiner Stufen und Ausrüstung, gegen die andere kämpfen, deine Arena-Wertung, deine Anmeldungen zu Gruppen (Spielername, Rolle, Kampfstufe, Dungeon) und der Verlauf des Gruppenlaufs", "Kämpfe gegen und mit anderen Spielern", "Art. 6 Abs. 1 lit. b DSGVO"),
            ("Chat in deiner Gilde und mit Freunden, die sich gegenseitig eingetragen haben: Nachrichten (Text, Spielername, Zeit), deine Liste blockierter Spieler, Hinweise auf Ungelesenes; Meldungen von Nachrichten (wer welche Nachricht gemeldet hat) und Chat-Sperren", "Schreiben mit Gilde und Freunden, Schutz vor Missbrauch", "Art. 6 Abs. 1 lit. b DSGVO; Meldungen und Sperren Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einem sicheren Chat)"),
            ("Push-Kennung deines Geräts, Plattform, Sprache und Zeitzone sowie die Arten von Mitteilungen, die du ausgeschaltet hast (nur wenn du Mitteilungen erlaubst)", "Mitteilungen, z. B. wenn etwas verkauft ist, ein Freund dir schreibt oder der Gildenboss ansteht", "Art. 6 Abs. 1 lit. a DSGVO (Einwilligung über die Mitteilungs-Erlaubnis deines Geräts)"),
            ("Automatische Prüfung deines Spielstands und deiner Markthallen-Geschäfte auf Fortschritt, der durch Spielen nicht möglich ist (Erfahrung, Gold und Gegenstände im Lauf der Zeit, Handel zwischen Konten); Verdachtsfälle und Sperren", "Faire Ranglisten und ein fairer Markt, Schutz vor Schummeln", "Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an fairem Spiel)"),
            ("Werbedaten, verarbeitet von Google AdMob (siehe Abschnitt 4)", "Anzeige freiwilliger Belohnungs-Videos", "Art. 6 Abs. 1 lit. a DSGVO (Einwilligung) für personalisierte Werbung, sonst Art. 6 Abs. 1 lit. f DSGVO"),
        ]
        table = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
        body = f"""<main class="doc">
<h1>Datenschutzerklärung – Bannerfall Idle</h1>
<p class="note">Für das Spiel „Bannerfall Idle“ (iOS und Android). Stand: {UPDATED_IDLE['de']}. Für „Bannerfall: Tiny Battle“ gilt <a href="datenschutz.html">diese Datenschutzerklärung</a>.</p>
<h2>1. Verantwortlicher</h2>
<p>{ADDRESS.replace(" / Austria", "")}<br>E-Mail: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
<h2>2. Welche Daten das Spiel verarbeitet</h2>
<div class="table-scroll"><table><tr><th>Daten</th><th>Zweck</th><th>Rechtsgrundlage</th></tr>{table}</table></div>
<p>Das Spiel erhebt <strong>keine</strong> echten Namen, E-Mail-Adressen, Telefonnummern, Kontakte oder Standortdaten. Der Chat funktioniert nur in deiner Gilde und zwischen Freunden, die sich gegenseitig eingetragen haben; einen offenen Chat mit Fremden gibt es nicht. Links und lange Zahlen lassen sich nicht senden, und bitte gib im Chat keine persönlichen Daten weiter. Du kannst Nachrichten melden und blockieren und den Chat in den Einstellungen ausschalten. Gemeldete Nachrichten lesen wir, um andere Spieler zu schützen, und wir können jemanden für den Chat sperren. <strong>Für andere Spieler sichtbar</strong> sind dein Spielername, deine Spieler-Nr., deine Ranglisten-Plätze und Erfahrung, deine aktuelle Tätigkeit (für Freunde), deine Gilde und ihre Meldungen, deine Angebote und Kaufgesuche in der Markthalle, deine Stufen und Ausrüstung (in der Arena und in Gruppendungeons) sowie deine Chat-Nachrichten (an deine Gilde bzw. den Freund, dem du schreibst). Die Spitze der Rangliste, die besten Gilden und Gilden-Meldungen können auch auf dieser Website erscheinen. Bitte verwende keinen echten Namen als Spieler- oder Gildennamen. Das Spiel enthält <strong>keine Statistik oder Nachverfolgung</strong>: Einige Spielereignisse (z. B. Video angesehen, Kauf) werden nur auf deinem Gerät gezählt und nicht übertragen. Unter iOS fragt das Spiel nicht nach der Erlaubnis, dich app-übergreifend zu verfolgen (App Tracking Transparency); die Werbe-ID (IDFA) steht dem Spiel und AdMob daher nicht zur Verfügung. Unter Android kann AdMob die Android-Werbe-ID verwenden (siehe Abschnitt 4); du kannst sie jederzeit in den Geräteeinstellungen zurücksetzen oder löschen. Unter iOS liegen Spieler-Kennung und Anmelde-Token zusätzlich im Schlüsselbund deines Geräts, damit der Spielstand nach dem Neuinstallieren zurückkommt; diese Daten bleiben auf deinem Gerät.</p>
<h2>3. Google Firebase</h2>
<p>Spielstände, Verbindungscodes, Ranglisten-, Gilden-, Freundes-, Chat-, Gruppen- und Markthallen-Daten werden bei Google Firebase (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland) im Rechenzentrum <strong>Frankfurt am Main (europe-west3)</strong> gespeichert; einige Server-Funktionen (z. B. Arena- und Gildenboss-Kämpfe) laufen in Belgien (europe-west1). Mitteilungen werden unter iOS über den Apple Push Notification Service (Apple Distribution International Ltd., Irland) und unter Android über Firebase Cloud Messaging (Google) zugestellt; diese erhalten die Push-Kennung und den Text der Mitteilung. Google ist Auftragsverarbeiter. Eine Übermittlung in Drittländer kann bei Google-Diensten nicht vollständig ausgeschlossen werden; Google stützt sich dafür auf das EU-US Data Privacy Framework und Standardvertragsklauseln.</p>
<h2>4. Werbung (Google AdMob)</h2>
<p>Das Spiel bietet freiwillige Belohnungs-Videos an (z. B. um ein Beet sofort reif zu machen). Niemand muss sie ansehen, alles im Spiel ist auch ohne Videos erreichbar. Die Videos stammen von Google AdMob (Google Ireland Limited). Beim Anfordern und Anzeigen einer Anzeige verarbeitet Google Daten wie IP-Adresse, Geräte- und App-Informationen, die app-spezifische Hersteller-Kennung (iOS) bzw. die Android-Werbe-ID (Android) und deine Interaktionen mit der Anzeige, um Anzeigen auszuliefern, zu messen und Betrug zu verhindern. In der EU/im EWR, im Vereinigten Königreich und in der Schweiz fragt das Spiel vor personalisierter Werbung nach deiner <strong>Einwilligung</strong> (Einwilligungsdialog von Google). Ohne Einwilligung werden nur nicht personalisierte Anzeigen gezeigt. Deine Auswahl kannst du jederzeit im Spiel unter Einstellungen → „Datenschutz-Einstellungen (Werbung)“ ändern. Mit dem Kauf „Unterstützer“ werden keine Werbevideos mehr angezeigt. Mehr dazu: <a href="https://policies.google.com/technologies/partner-sites?hl=de">Wie Google Daten aus Apps verwendet</a>.</p>
<h2>5. Käufe im Spiel</h2>
<p>Käufe werden ausschließlich von Apple (App Store) bzw. Google (Google Play) abgewickelt. Wir erhalten keine Zahlungsdaten, sondern nur die Bestätigung, welches Produkt gekauft wurde, um es im Spiel gutzuschreiben.</p>
<h2>6. Speicherdauer</h2>
<p>Der Spielstand und die Online-Daten zu deiner Spieler-Kennung (Ranglisten-, Gilden-, Freundes- und Markthallen-Einträge) werden gespeichert, solange die Spieler-Kennung genutzt wird, und spätestens 24 Monate nach der letzten Nutzung gelöscht. Von den täglichen Sicherungskopien bleiben nur die letzten 10. Verbindungscodes verfallen nach 15 Minuten und werden beim Einlösen gelöscht. Angebote in der Markthalle laufen nach 3 Tagen ab, das Markt-Tagebuch nach 30 Tagen, Anmeldungen zu Gruppen nach 7 Tagen. Chat-Nachrichten kann der Absender löschen (in einer Gilde auch Anführer und Offiziere); sonst bleiben sie wie die übrigen Online-Daten gespeichert. Meldungen, Verdachtsfälle und Sperren bewahren wir auf, solange es für den Schutz des Chats und fairen Spiels nötig ist, und nicht länger als deine übrigen Daten. Die Push-Kennung wird gelöscht, wenn du Mitteilungen ausschaltest.</p>
<h2>7. Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch (Art. 15–21 DSGVO) sowie das Recht, eine Einwilligung jederzeit mit Wirkung für die Zukunft zu widerrufen. Für eine Löschung genügt eine E-Mail an <a href="mailto:{CONTACT}">{CONTACT}</a>. Damit wir deine Daten finden, schick bitte deine Spieler-Nr. mit (steht auf der Seite „Wettbewerb“, z. B. #K7Q2-9F4M) oder einen Code aus Einstellungen → „Gerät verbinden“ (du musst ihn nicht einlösen). Außerdem kannst du dich bei einer Aufsichtsbehörde beschweren, in Österreich bei der Datenschutzbehörde (<a href="https://www.dsb.gv.at">dsb.gv.at</a>).</p>
<h2>8. Kinder</h2>
<p>Das Spiel richtet sich nicht an Kinder unter 13 Jahren. In der EU braucht personalisierte Werbung bei Nutzern unter 16 Jahren die Zustimmung eines Elternteils oder Erziehungsberechtigten; jüngere Spieler sollten personalisierter Werbung nicht zustimmen.</p>
<h2>9. Diese Website</h2>
<p>Diese Website wird von GitHub Pages (GitHub Inc., USA) bereitgestellt. Beim Aufruf verarbeitet GitHub technische Zugriffsdaten (z. B. IP-Adresse), um die Seite auszuliefern und zur Sicherheit. Schriftarten werden von Google Fonts (Google Ireland Limited) geladen; dabei wird ebenfalls deine IP-Adresse übertragen. Die Website verwendet keine Cookies und kein Tracking.</p>
<h2>10. Änderungen</h2>
<p>Wir passen diese Datenschutzerklärung an, wenn sich das Spiel oder die Rechtslage ändert. Die aktuelle Fassung findest du immer auf dieser Seite.</p>
</main>"""
        page(lang, "idle-datenschutz.html", "Datenschutzerklärung – Bannerfall Idle", body)


# --- Bannerfall Idle: Startseite unter /idle/ (Englisch) und /de/idle/ (Deutsch) ---
# Beta-Links: leer bzw. False = „folgt in Kürze“ mit Knopf „Bescheid geben“ (E-Mail). Eintragen, sobald es sie gibt:
# öffentlicher Link der externen TestFlight-Gruppe; True, sobald der geschlossene Test bei Google Play läuft.
IDLE_TESTFLIGHT_URL = "https://testflight.apple.com/join/ukbr8v5b"
IDLE_ANDROID_OPEN = True
IDLE_ANDROID_OPTIN_URL = "https://play.google.com/apps/testing/de.jakobehmann.bannerfallidle"
IDLE_ANDROID_STORE_URL = "https://play.google.com/store/apps/details?id=de.jakobehmann.bannerfallidle"
# Navigation der Idle-Seiten (Pfade wie von der Wurzel bzw. /de/ aus; page() setzt „../“ davor). Die Wiki (idle/wiki/)
# erzeugt /Users/jakob/idle/tools/wiki/build_wiki.py aus den Spieldaten; sie liest IDLE_NAV und die CSS-Kennungen von hier.
IDLE_NAV = {
    "en": [("idle/", "Home"), ("idle/wiki/", "Wiki"), ("index.html", "Bannerfall: Tiny Battle"), ("idle/presskit.html", "Press kit"), ("idle-privacy.html", "Privacy"), ("imprint.html", "Imprint")],
    "de": [("idle/", "Start"), ("idle/wiki/", "Wiki"), ("index.html", "Bannerfall: Tiny Battle"), ("idle/presskit.html", "Presse"), ("idle-datenschutz.html", "Datenschutz"), ("impressum.html", "Impressum")],
}
# Bilder: img/idle/<lang>/<name>.jpg, aus den Spielbildern des Idle-Projekts
# (STORE=1 SHOT_WIDTH=720 SHOT_DIR=… WINDOW=1 sh tools/tests/run.sh shots, Englisch mit BI_LANG=en).
IDLE = {
    "en": {
        "tag_open": "Beta now open · iPhone & Android",
        "tag_soon": "Beta starting soon · iPhone & Android",
        "tag_ios": "Beta open on iPhone · Android soon",
        "beta_lead_ios": "The iPhone beta is open, Android follows soon. If something breaks or feels slow, write me. Most fixes go into the next build.",
        "faq_when_ios": ("When does Bannerfall Idle come out?", "Right now it's in beta on iPhone (TestFlight), Android follows soon. I haven't set a release date yet. The first hour has to feel right before I do."),
        "beta_lead_all": "The beta is open on iPhone and Android. If something breaks or feels slow, write me. Most fixes go into the next build.",
        "faq_when_all": ("When does Bannerfall Idle come out?", "Right now it's in beta on iPhone (TestFlight) and Android (Google Play). I haven't set a release date yet. The first hour has to feel right before I do."),
        "sub": "Idle RPG",
        "lead": "Your hero chops trees, mines ore, forges swords and fights monsters, and keeps at it while your phone is in your pocket. I'm making the game on my own, in Austria.",
        "cta": "Discover the game",
        "beta_title": "Join the beta",
        "beta_lead": "Testing on iPhone and Android starts soon. Pick your phone below.",
        "soon": "Coming soon",
        "notify": "Notify me",
        "notify_ios": "The public TestFlight link is on its way. Send a short email and you'll get it first.",
        "ios_steps": [
            ("Install TestFlight", "testflight_app", "Apple’s free app for beta tests."),
            ("Open the beta", "testflight", "Opens Bannerfall Idle in TestFlight. Tap “Install” there."),
        ],
        "android_steps": [
            ("Join the tester group", "group", "Sign in with the Google account you use on Google Play and tap “Join group”. Already in the Bannerfall group? Then you're set."),
            ("Become a tester", "optin", "Tap “Become a tester” on the page that opens."),
            ("Install from Google Play", "store", "Please stay in the test for at least 14 days. Google wants that before I'm allowed to release the game."),
        ],
        "facts": [("25", "skills to level 99"), ("49", "monsters and bosses"), ("577", "items to collect"), ("35", "rare pets")],
        "how_title": "How it works",
        "how": [
            ("Pick an activity", "Woodcutting, fishing, smithing or a fight. One tap and your hero starts."),
            ("Put your phone away", "Your hero keeps going while the game is closed: up to 8 hours, 12 with Supporter."),
            ("Come back", "You see what your hero got done, collect it and pick the next thing."),
        ],
        # Neu im Betatest (Stand 11.12.2026): Gruppendungeons, Skillbosse (vier, seit 9.12. auch im Store-Build), Kämpfe auf
        # der Karte (nur in Testversionen). Die Geschichte ist seit 30.11.2026 zurückgezogen, der Goldwurm (Diebstahl) nur Entwurf.
        "new_title": "New in the beta",
        "new_lead": "These parts are new. You can already play them in the beta, and I keep changing them based on what testers tell me.",
        "new_badge": "In the beta",
        "new": [
            ("group", "Group dungeons: tank, healer, damage", "Four heroes, one dungeon: a tank holds the enemy, a healer keeps everyone alive and two damage dealers bring it down. Your off-hand picks your role: a shield, a healing book, or a dagger, quiver or orb. Start a group or join an open one. You need at least two real players, mercenaries fill the free spots, and the group keeps fighting while you're offline. Six dungeons and, at combat level 85, the raid Ash Throne with three bosses in a row."),
            ("skillboss", "Bosses you can't beat with a sword", "Fishing, Woodcutting, Mining and Farming each have their own boss, and every fight plays differently. You lure Mudbeard out of the pond and reel him in, fell Gnarlroot notch by notch, hit the Crystal Golem inside the golden ring and pull the Tuber King out of his field with help from the village. From level 40 you find their tracks and challenge them in Bronze, Silver and Gold."),
            ("raid", "Boss fights you steer yourself", "In the guild boss fights you run across the map with your thumb, dodge the red circles and switch between melee, ranged and magic. There are eight bosses, and your guildmates fight along even when they're offline."),
        ],
        "features_title": "What's in the game",
        "features": [
            ("offline", "Keeps playing while you're away", "Pick an activity and close the game. When you come back, a screen shows what your hero did: logs, XP, new levels and once in a while a pet."),
            ("drawer2", "25 skills to level 99", "Woodcutting, Mining, Fishing, Hunting, Thieving, Agility and Farming bring in resources. Smithing, Cooking, Woodworking, Runecarving, Crafting and Alchemy turn them into gear, food, arrows, runes and potions, Enchanting makes your gear stronger, and Healing keeps your group alive. Every tree, rock and recipe has its own mastery, so the one you work on longest gets fastest."),
            ("smithing", "Forge your own gear", "Ore becomes bars, bars become swords, helmets and armor. There are nine metals from bronze up, and higher mastery saves you bars."),
            ("slayer_combat", "Melee, ranged and magic", "Each style beats one of the others. Fight 49 monsters and bosses across twelve areas, charge special attacks and take on bounties. From Bounty Hunting 60, wanted posters lead into vaults of random rooms with the wanted target at the end. Pack food and potions and your hero keeps fighting offline."),
            ("dungeon", "Dungeons and bosses", "Five dungeons with a boss and a chest at the end. Eleven more bosses wait in the Boss Lair, and with the wrong combat style they can knock your hero out. Each of them can drop its own pet."),
            ("expeditions", "Send out expeditions", "Send an expedition to an area you've already been to, for 1 to 8 hours. Pick a leader, for example one of your pets, and pack provisions. It runs next to everything else and comes back with gold, loot, chests and odd finds for your collection."),
            ("farming3", "Crops and animals", "Grow herbs and vegetables and keep animals: chickens at the start, later bees, cows, sheep and truffle pigs, and at level 80 a dragon nest. Harvest whenever you drop by."),
            ("pet", "Find rare pets", "35 pets, each with its own bonus. They turn up while you chop, fish or fight, offline too. The woodpecker, for example, is a 1 in 252,000 find."),
            ("construction2", "Build your stronghold", "Nine buildings, from the sawmill to the storehouse, with ten levels each. Every level gives a bonus that stays."),
            ("quests", "Help the village", "59 errands from the people in the village, orders to fill, 42 achievements and a collection book with 577 items."),
            ("guild_boss", "Guilds", "Found a guild or join one. Together you work toward a weekly goal, fill the treasury, upgrade the Guild Hall and talk in the guild chat. On Sundays your guild takes on a guild boss. The server runs that fight, so nobody has to be online for it."),
            ("market", "Trade in the Market Hall", "Put your goods up for other players at your own price, or place a buy order for what you need. When two orders match, they trade right away, and the gold waits for you."),
            ("arena", "Weekly competition and arena", "Every week there's a new goal for everyone, with rewards and a leaderboard. In the arena you fight copies of other players and climb the leagues. New in the beta is the battleground: you run across the map yourself, aim and switch between your three gear sets."),
        ],
        "fair_title": "Fair to play",
        "fair": [
            ("Free to play", "Every skill, area and boss can be reached without paying."),
            ("Ads only if you want", "A video only plays when you start one, for example to make a garden bed ripe right away."),
            ("No energy system", "Play as long as you like, or leave it alone for a week."),
            ("Your progress is safe", "Cloud backup, plus a code to move your progress to a new phone."),
        ],
        "shots_title": "Screenshots",
        "prev": "Previous", "next": "Next",
        "faq_title": "Questions",
        "faq": [
            ("What is an idle game?", "A game that keeps going without you. You pick what your hero does, and they keep doing it while the app is closed. A minute between other things works, an hour on the couch too."),
            ("When does Bannerfall Idle come out?", "Right now it's in beta on iPhone (TestFlight) and Android (Google Play). I haven't set a release date yet. The first hour has to feel right before I do."),
            ("What can I only play in the beta?", "Right now the whole game is in beta. The boss fights on the map and the battleground are only in test builds for now and may still change a lot. The story is out of the game for now while I rewrite it."),
            ("Is it related to Bannerfall: Tiny Battle?", "Same developer and the same look, but it's a separate game with its own progress. You don't need Bannerfall to play it."),
            ("Does the game cost anything?", "No. Bannerfall Idle is free and not pay-to-win. Your hero keeps going for 8 hours while the app is closed. The optional one-time “Supporter” purchase raises that to 12 hours and adds a few extras like more bank space and a 7-day history. Everything that makes your hero stronger comes from playing."),
            ("Do you use AI?", "Yes, I use AI tools to help with development. Bannerfall Idle is a solo project, and what goes into the game is my decision."),
            ("Which languages are supported?", "English and German. The game follows your device language and can be switched in the settings."),
            ("Who makes Bannerfall Idle?", "I do, Jakob Ehmann. I'm a solo developer from Austria, and this is my second game after Bannerfall: Tiny Battle."),
        ],
        "end_title": "Want to play it now?",
        "end_text": "The beta is open on iPhone and Android.",
        "end_cta": "Join the beta",
        "other": "Also by me: <a href=\"../index.html\">Bannerfall: Tiny Battle</a>, a lane battle game with 22 units.",
        "title": "Bannerfall Idle: Idle RPG for iPhone & Android",
    },
    "de": {
        "tag_open": "Betatest läuft · iPhone & Android",
        "tag_soon": "Betatest startet bald · iPhone & Android",
        "tag_ios": "Betatest läuft auf dem iPhone · Android folgt",
        "beta_lead_ios": "Der Betatest auf dem iPhone läuft, Android folgt bald. Wenn etwas hakt oder zu langsam ist, schreib mir. Die meisten Korrekturen kommen mit dem nächsten Build.",
        "faq_when_ios": ("Wann erscheint Bannerfall Idle?", "Gerade läuft der Betatest auf dem iPhone (TestFlight), Android folgt bald. Einen Starttermin gibt es noch nicht. Vorher soll die erste Stunde richtig sitzen."),
        "beta_lead_all": "Der Betatest läuft auf dem iPhone und unter Android. Wenn etwas hakt oder zu langsam ist, schreib mir. Die meisten Korrekturen kommen mit dem nächsten Build.",
        "faq_when_all": ("Wann erscheint Bannerfall Idle?", "Gerade läuft der Betatest auf dem iPhone (TestFlight) und unter Android (Google Play). Einen Starttermin gibt es noch nicht. Vorher soll die erste Stunde richtig sitzen."),
        "sub": "Idle-Rollenspiel",
        "lead": "Dein Held fällt Bäume, schürft Erz, schmiedet Schwerter und kämpft gegen Monster, und er macht weiter, wenn das Handy in der Tasche ist. Ich entwickle das Spiel allein, in Österreich.",
        "cta": "Spiel entdecken",
        "beta_title": "Beim Betatest mitmachen",
        "beta_lead": "Der Test auf dem iPhone und unter Android startet bald. Wähl unten dein Handy.",
        "soon": "Folgt in Kürze",
        "notify": "Bescheid geben",
        "notify_ios": "Der öffentliche TestFlight-Link ist unterwegs. Schreib eine kurze E-Mail, dann bekommst du ihn als Erstes.",
        "ios_steps": [
            ("TestFlight installieren", "testflight_app", "Die kostenlose App von Apple für Betatests."),
            ("Beta öffnen", "testflight", "Öffnet Bannerfall Idle in TestFlight. Dort „Installieren“ tippen."),
        ],
        "android_steps": [
            ("Der Testergruppe beitreten", "group", "Mit dem Google-Konto des Play Stores anmelden und „Gruppe beitreten“ tippen. Schon in der Bannerfall-Gruppe? Dann passt es schon."),
            ("Tester werden", "optin", "Auf der Seite, die sich öffnet, „Tester werden“ tippen."),
            ("Bei Google Play installieren", "store", "Bitte mindestens 14 Tage im Test bleiben. Das verlangt Google, bevor ich das Spiel veröffentlichen darf."),
        ],
        "facts": [("25", "Fertigkeiten bis Stufe 99"), ("49", "Gegner und Bosse"), ("577", "Gegenstände zum Sammeln"), ("35", "seltene Begleittiere")],
        "how_title": "So funktioniert es",
        "how": [
            ("Tätigkeit wählen", "Holzfällen, Fischen, Schmieden oder ein Kampf. Ein Tipp, und dein Held legt los."),
            ("Handy weglegen", "Dein Held macht weiter, während das Spiel zu ist: bis zu 8 Stunden, mit Unterstützer 12."),
            ("Zurückkommen", "Du siehst, was dein Held geschafft hat, sammelst es ein und suchst dir das Nächste aus."),
        ],
        "new_title": "Neu im Betatest",
        "new_lead": "Diese Teile sind neu. Im Betatest kannst du sie schon spielen, und ich ändere sie noch, je nachdem, was die Tester sagen.",
        "new_badge": "Im Betatest",
        "new": [
            ("group", "Gruppendungeons: Tank, Heiler, Angreifer", "Vier Helden, ein Dungeon: Ein Tank hält den Gegner, ein Heiler hält alle am Leben, und zwei Angreifer machen Schaden. Deine Zweithand bestimmt deine Rolle: ein Schild, ein Heilbuch oder ein Dolch, Köcher oder eine Zauberkugel. Gründe eine Gruppe oder tritt einer offenen bei. Ihr braucht mindestens zwei echte Spieler, freie Plätze füllen Söldner, und die Gruppe kämpft weiter, während du offline bist. Sechs Dungeons und ab Kampfstufe 85 der Schlachtzug Aschenthron mit drei Bossen hintereinander."),
            ("skillboss", "Bosse, die du nicht mit dem Schwert besiegst", "Fischen, Holzfällen, Bergbau und Landwirtschaft haben eigene Bosse, und jeder Kampf spielt sich anders. Schlammbart lockst du aus dem Weiher und holst ihn im Drill an Land, Knorrwurz fällst du Kerbe für Kerbe, beim Kristallgolem schlägst du im goldenen Ring zu, und den Knollenkönig ziehst du mit Leuten aus dem Dorf aus dem Acker. Ab Stufe 40 findest du ihre Spuren und forderst sie in Bronze, Silber und Gold heraus."),
            ("raid", "Bosskämpfe, die du selbst steuerst", "Bei den Gildenbossen läufst du mit dem Daumen über die Karte, weichst den roten Kreisen aus und wechselst zwischen Nahkampf, Fernkampf und Magie. Es gibt acht Bosse, und deine Gildenmitglieder kämpfen mit, auch wenn sie offline sind."),
        ],
        "features_title": "Was im Spiel steckt",
        "features": [
            ("offline", "Spielt weiter, während du weg bist", "Wähl eine Tätigkeit und mach das Spiel zu. Wenn du zurückkommst, zeigt dir ein Fenster, was dein Held geschafft hat: Holz, Erfahrung, neue Stufen und ab und zu ein Begleittier."),
            ("drawer2", "25 Fertigkeiten bis Stufe 99", "Holzfällen, Bergbau, Fischen, Jagd, Diebstahl, Gewandtheit und Landwirtschaft bringen Rohstoffe. Schmieden, Kochen, Holzarbeit, Runenfertigung, Handwerk und Alchemie machen daraus Ausrüstung, Essen, Pfeile, Runen und Tränke, mit Verzaubern wird deine Ausrüstung stärker, und mit Heilkunst hältst du deine Gruppe am Leben. Jeder Baum, jedes Erz und jedes Rezept hat eine eigene Meisterschaft, also wird das am schnellsten, woran du am längsten arbeitest."),
            ("smithing", "Schmiede deine Ausrüstung", "Aus Erz werden Barren, aus Barren Schwerter, Helme und Rüstungen. Es gibt neun Metalle ab Bronze, und mit höherer Meisterschaft sparst du Barren."),
            ("slayer_combat", "Nahkampf, Fernkampf und Magie", "Jeder Stil schlägt einen der anderen. Kämpf gegen 49 Gegner und Bosse in zwölf Gebieten, lade Spezialangriffe auf und nimm Kopfgeld-Aufträge an. Ab Kopfgeldjagd 60 führen Steckbriefe in Gewölbe mit zufälligen Räumen, und am Ende wartet der Gesuchte. Leg Essen und Tränke ein, dann kämpft dein Held auch offline weiter."),
            ("dungeon", "Dungeons und Bosse", "Fünf Dungeons mit einem Boss und einer Truhe am Ende. Im Hort warten elf weitere Bosse, und mit dem falschen Kampfstil können sie deinen Helden zu Boden schicken. Jeder von ihnen kann ein eigenes Begleittier fallen lassen."),
            ("expeditions", "Schick Expeditionen los", "Schick eine Expedition in ein Gebiet, in dem du schon warst, für 1 bis 8 Stunden. Wähl einen Anführer, etwa eines deiner Begleittiere, und pack Proviant ein. Sie läuft neben allem anderen und bringt Gold, Beute, Truhen und seltsame Fundstücke für deine Sammlung."),
            ("farming3", "Beete und Tiere", "Pflanz Kräuter und Gemüse und halte Tiere: am Anfang Hühner, später Bienen, Kühe, Schafe und Trüffelschweine, ab Stufe 80 ein Drachennest. Ernten kannst du, wann immer du vorbeischaust."),
            ("pet", "Finde seltene Begleittiere", "35 Begleittiere, jedes mit eigenem Bonus. Sie tauchen beim Holzfällen, Fischen oder im Kampf auf, auch offline. Den Specht zum Beispiel findest du mit einer Chance von 1 zu 252.000."),
            ("construction2", "Bau deine Feste", "Neun Gebäude, vom Sägewerk bis zum Lagerhaus, mit je zehn Stufen. Jede Stufe gibt einen Bonus, der bleibt."),
            ("quests", "Hilf dem Dorf", "59 Aufträge von den Leuten im Dorf, Bestellungen, 42 Erfolge und ein Sammelbuch mit 577 Gegenständen."),
            ("guild_boss", "Gilden", "Gründe eine Gilde oder tritt einer bei. Gemeinsam arbeitet ihr auf ein Wochenziel hin, füllt die Gildenkasse, baut die Gildenhalle aus und schreibt euch im Gilden-Chat. Sonntags stellt sich eure Gilde einem Gildenboss. Den Kampf rechnet der Server, niemand muss dafür online sein."),
            ("market", "Handel in der Markthalle", "Biete deine Waren anderen Spielern zu deinem eigenen Preis an, oder stell ein Kaufgesuch für das, was du brauchst. Passen zwei Aufträge zusammen, wird sofort gehandelt, und das Gold wartet auf dich."),
            ("arena", "Wettbewerb und Arena", "Jede Woche gibt es ein neues Ziel für alle, mit Belohnungen und Rangliste. In der Arena kämpfst du gegen die Abbilder anderer Spieler und steigst in Ligen auf. Neu im Betatest ist der Kampfplatz: Dort läufst du selbst über die Karte, zielst und wechselst zwischen deinen drei Sets."),
        ],
        "fair_title": "Fair spielbar",
        "fair": [
            ("Kostenlos", "Jede Fertigkeit, jedes Gebiet und jeder Boss ist ohne Bezahlen erreichbar."),
            ("Werbung nur, wenn du willst", "Ein Video läuft nur, wenn du es startest, etwa um ein Beet sofort reif zu machen."),
            ("Kein Energiesystem", "Spiel, so lange du willst, oder lass es eine Woche liegen."),
            ("Dein Fortschritt ist sicher", "Sicherung in der Cloud und ein Code, mit dem du den Spielstand aufs neue Handy mitnimmst."),
        ],
        "shots_title": "Bilder aus dem Spiel",
        "prev": "Zurück", "next": "Weiter",
        "faq_title": "Fragen",
        "faq": [
            ("Was ist ein Idle-Spiel?", "Ein Spiel, das ohne dich weiterläuft. Du bestimmst, was dein Held tut, und er macht weiter, auch wenn die App zu ist. Eine Minute zwischendurch passt, eine Stunde auf dem Sofa auch."),
            ("Wann erscheint Bannerfall Idle?", "Gerade läuft der Betatest auf dem iPhone (TestFlight) und unter Android (Google Play). Einen Starttermin gibt es noch nicht. Vorher soll die erste Stunde richtig sitzen."),
            ("Was gibt es nur im Betatest?", "Gerade ist das ganze Spiel im Betatest. Die Bosskämpfe auf der Karte und der Kampfplatz gibt es vorerst nur in Testversionen, und sie können sich noch stark ändern. Die Geschichte ist vorerst nicht im Spiel, ich schreibe sie neu."),
            ("Hat das etwas mit Bannerfall: Tiny Battle zu tun?", "Derselbe Entwickler und derselbe Look, aber ein eigenes Spiel mit eigenem Spielstand. Du brauchst Bannerfall nicht, um es zu spielen."),
            ("Kostet das Spiel etwas?", "Nein. Bannerfall Idle ist kostenlos und nicht Pay-to-win. Dein Held macht 8 Stunden weiter, während die App zu ist. Der freiwillige Einmalkauf „Unterstützer“ verlängert das auf 12 Stunden und bringt ein paar Extras wie mehr Platz in der Bank und einen Verlauf der letzten 7 Tage. Alles, was deinen Helden stärker macht, bekommst du durchs Spielen."),
            ("Wird KI verwendet?", "Ja, KI-Werkzeuge unterstützen mich beim Entwickeln. Bannerfall Idle ist ein Ein-Personen-Projekt, und was ins Spiel kommt, entscheide ich."),
            ("Welche Sprachen gibt es?", "Deutsch und Englisch. Das Spiel folgt der Sprache deines Geräts und lässt sich in den Einstellungen umstellen."),
            ("Wer steckt hinter Bannerfall Idle?", "Ich, Jakob Ehmann. Ich entwickle allein, in Österreich, und das ist nach Bannerfall: Tiny Battle mein zweites Spiel."),
        ],
        "end_title": "Willst du gleich spielen?",
        "end_text": "Der Betatest läuft auf dem iPhone und unter Android.",
        "end_cta": "Beim Betatest mitmachen",
        "other": "Auch von mir: <a href=\"../index.html\">Bannerfall: Tiny Battle</a>, ein Lane-Battle-Spiel mit 22 Einheiten.",
        "title": "Bannerfall Idle: Idle-Rollenspiel für iPhone & Android",
    },
}
IDLE_SHOTS = ["overview", "group", "sb_grove", "sb_cave", "sb_field", "raid_pick", "fishing", "bank",
              "collection", "exp_result", "boss_fight", "ranking", "friends"]
# Figuren aus dem Spiel (eigene Bilder des Idle-Projekts, tools/icons/ai/monsters und …/pets, mit sips -Z verkleinert und
# mit cwebp nach img/idle/art/*.webp). Bosse: (Datei, Deutsch, Englisch, Art 0 = Hort, 1 = Gildenboss).
IDLE_BOSSES = [
    ("boss_warlord", "Grollzahn, der Kriegsfürst", "Grudgefang, the Warlord", 0),
    ("boss_bastion", "Die Wandelnde Bastion", "The Walking Bastion", 0),
    ("boss_eye", "Das Auge der Leere", "The Eye of the Void", 0),
    ("boss_thorn", "Die Dornenmutter", "The Thorn Mother", 0),
    ("boss_slag", "Der Schlackenkoloss", "The Slag Colossus", 0),
    ("boss_wyrm", "Der Frostwyrm", "The Frost Wyrm", 0),
    ("boss_harpy", "Die Sturmharpyie", "The Storm Harpy", 0),
    ("boss_warden", "Der Gruftwächter", "The Crypt Warden", 0),
    ("boss_huntress", "Die Eisjägerin", "The Ice Huntress", 0),
    ("boss_paladin", "Der Gefallene Paladin", "The Fallen Paladin", 0),
    ("boss_lich", "Der Runenlich", "The Rune Lich", 0),
    ("gb_butcher", "Schlächter Grimmzahn", "Grimtooth the Butcher", 1),
    ("gb_swamp_king", "Sumpfkönig Quorr", "Bog King Quorr", 1),
    ("gb_ore_giant", "Erzriese Gorm", "Gorm the Ore Giant", 1),
    ("gb_bone_wing", "Die Knochenschwinge", "The Bonewing", 1),
    ("gb_ember_lord", "Glutfürst Brazor", "Ember Lord Brazor", 1),
    ("gb_ice_empress", "Eiskaiserin Nivara", "Ice Empress Nivara", 1),
    ("gb_nightblood", "Graf Nachtblut", "Count Nightblood", 1),
    ("gb_void_maw", "Der Schlund der Leere", "The Void Maw", 1),
]
IDLE_PETS = [
    ("pet_woodcutting", "Specht", "Woodpecker"), ("pet_fishing", "Fischotter", "Otter"), ("pet_mining", "Maulwurf", "Mole"),
    ("pet_smithing", "Feuersalamander", "Fire Salamander"), ("pet_cooking", "Küchenmaus", "Kitchen Mouse"),
    ("pet_boss_wyrm", "Frostwürmchen", "Frost Wyrmling"), ("pet_attack", "Wolfswelpe", "Wolf Pup"),
    ("pet_strength", "Bärenjunges", "Bear Cub"), ("pet_defence", "Schildkröte", "Tortoise"), ("pet_hitpoints", "Hamster", "Hamster"),
    ("pet_ranged", "Falke", "Falcon"), ("pet_magic", "Eule", "Owl"), ("pet_boss_harpy", "Sturmküken", "Storm Chick"),
    ("pet_fletching", "Gans", "Goose"), ("pet_runecrafting", "Rabe", "Raven"), ("pet_enchanting", "Glühwürmchen", "Firefly"),
    ("pet_firemaking", "Rotfuchs", "Red Fox"), ("pet_boss_eye", "Leerenäuglein", "Little Void Eye"), ("pet_prayer", "Taube", "Dove"),
    ("pet_thieving", "Elster", "Magpie"), ("pet_hunting", "Luchs", "Lynx"), ("pet_agility", "Eichhörnchen", "Squirrel"),
    ("pet_boss_slag", "Schlackenbröckchen", "Slag Pebble"), ("pet_crafting", "Waschbär", "Raccoon"),
    ("pet_construction", "Biber", "Beaver"), ("pet_farming", "Kaninchen", "Rabbit"), ("pet_herblore", "Laubfrosch", "Tree Frog"),
    ("pet_boss_warlord", "Grollzähnchen", "Little Grudgefang"), ("pet_slayer", "Spürhund", "Bloodhound"),
    ("pet_boss_bastion", "Wandelndes Türmchen", "Walking Turret"), ("pet_boss_thorn", "Dornenspinnchen", "Little Thornling"),
    ("pet_boss_warden", "Knöchelchen", "Little Bones"), ("pet_boss_huntress", "Eisfüchschen", "Frost Kit"),
    ("pet_boss_paladin", "Eidschildchen", "Oath Shieldling"), ("pet_boss_lich", "Runenschädelchen", "Rune Skullet"),
]
IDLE_EXTRA = {
    "en": {
        "explore_hint": "Tap a topic to see it in the game.",
        "bosses_title": "Who's waiting for you",
        "bosses_lead": "Eleven bosses live in the Boss Lair, and each one wants a different combat style. On Sundays your guild takes on one of eight guild bosses together.",
        "kinds": ["Boss Lair", "Guild boss"],
        "pets_title": "35 pets to find",
        "pets_lead": "Each pet has its own bonus. They turn up while you chop, fish or fight, offline too. The woodpecker is a 1 in 252,000 find.",
        "live_title": "Live from the game",
        "live_lead": "Updated every hour from the game server.",
        "live_players": "{p} players · {a} active in the last hour",
        "live_ago": ["updated just now", "updated {m} min ago", "updated {h} h ago"],
        "live_top": "Highest total level", "live_guilds": "Guilds this week", "live_now": "Being trained right now",
        "live_wxp": "XP this week, by skill", "live_feed": "Latest achievements", "live_lv": "Level {n}",
        "live_pts": "{n} points", "live_none": "Not enough players online yet.",
        "feed": {"lv99": "{n} reached level 99 in {x}", "cape": "{n} earned the {x} cape", "pet": "{n} found a pet: {x}", "unique": "{n} got {x}"},
        "ago": ["just now", "{m} min ago", "{h} h ago", "{d} d ago"],
    },
    "de": {
        "explore_hint": "Tipp auf ein Thema, dann siehst du es im Spiel.",
        "bosses_title": "Wer auf dich wartet",
        "bosses_lead": "Im Hort warten elf Bosse, und jeder will einen anderen Kampfstil. Sonntags stellt sich deine Gilde gemeinsam einem von acht Gildenbossen.",
        "kinds": ["Hort der Bosse", "Gildenboss"],
        "pets_title": "35 Begleittiere zum Finden",
        "pets_lead": "Jedes Begleittier hat seinen eigenen Bonus. Sie tauchen beim Holzfällen, Fischen oder im Kampf auf, auch offline. Den Specht findest du mit einer Chance von 1 zu 252.000.",
        "live_title": "Live aus dem Spiel",
        "live_lead": "Jede Stunde neu vom Spielserver.",
        "live_players": "{p} Spieler · {a} in der letzten Stunde aktiv",
        "live_ago": ["gerade aktualisiert", "vor {m} Min. aktualisiert", "vor {h} Std. aktualisiert"],
        "live_top": "Höchste Gesamtstufe", "live_guilds": "Gilden dieser Woche", "live_now": "Wird gerade trainiert",
        "live_wxp": "Erfahrung dieser Woche je Fertigkeit", "live_feed": "Neueste Erfolge", "live_lv": "Stufe {n}",
        "live_pts": "{n} Punkte", "live_none": "Noch zu wenige Spieler online.",
        "feed": {"lv99": "{n} erreicht Stufe 99 in {x}", "cape": "{n} trägt jetzt den Umhang für {x}", "pet": "{n} hat ein Begleittier gefunden: {x}", "unique": "{n} hat {x} erbeutet"},
        "ago": ["gerade eben", "vor {m} Min.", "vor {h} Std.", "vor {d} Tagen"],
    },
}
# Seitenwechsel der Funktionen (Bild im Handy wechselt mit dem gewählten Thema), dazu sanftes Weiterschalten,
# solange niemand selbst tippt.
IDLE_JS = """document.querySelectorAll('.xp').forEach(function (x) {
  var items = x.querySelectorAll('.xp-item'), pics = x.querySelectorAll('.xp-phone img'), text = x.querySelector('.xp-text');
  var cur = 0, touched = false, seen = false;
  function show(i, user) {
    cur = i;
    items.forEach(function (b, k) { b.classList.toggle('on', k === i); b.setAttribute('aria-selected', k === i ? 'true' : 'false'); });
    pics.forEach(function (im, k) { im.classList.toggle('on', k === i); });
    if (text) text.textContent = items[i].querySelector('span').textContent;
    if (user) {
      touched = true;
      // Am Handy liegt die Themenleiste waagrecht: das gewählte Thema in die Mitte holen.
      var list = items[i].parentNode;
      if (list.scrollWidth > list.clientWidth + 4) list.scrollTo({ left: items[i].offsetLeft - (list.clientWidth - items[i].offsetWidth) / 2, behavior: 'smooth' });
    }
  }
  items.forEach(function (b, i) { b.addEventListener('click', function () { show(i, true); }); });
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
  new IntersectionObserver(function (e) { seen = e[0].isIntersecting; }, { threshold: 0.4 }).observe(x);
  setInterval(function () { if (seen && !touched && !document.hidden) show((cur + 1) % items.length, false); }, 6000);
});
"""

# Live aus dem Spiel: liest site/live (schreibt die Cloud Function siteHourly des Idle-Projekts jede Stunde, öffentlich
# lesbar). Sichtbar, wenn IDLE_LIVE an ist oder die Adresse ?live=1 enthält (zum Ansehen vor dem Store-Start).
# Keine Anmeldung, kein Schlüssel: Firestore erlaubt das Lesen dieses einen Dokuments ohne Konto. Alles nur als Text.
IDLE_LIVE = False
IDLE_LIVE_URL = "https://firestore.googleapis.com/v1/projects/bannerfall-idle/databases/(default)/documents/site/live"
LIVE_JS = """(function () {
  var box = document.getElementById('live');
  if (!box || !window.fetch) return;
  if (box.getAttribute('data-show') !== '1' && !/[?&]live=1/.test(location.search)) return;
  var T = JSON.parse(document.getElementById('live-t').textContent), de = box.getAttribute('data-lang') === 'de';
  var fmt = function (n) { return Number(n).toLocaleString(de ? 'de-DE' : 'en-GB'); };
  var fill = function (t, o) { return t.replace(/\\{(\\w)\\}/g, function (_, k) { return o[k]; }); };
  function val(v) {
    if (!v) return null;
    if ('mapValue' in v) { var o = {}, f = v.mapValue.fields || {}; for (var k in f) o[k] = val(f[k]); return o; }
    if ('arrayValue' in v) return (v.arrayValue.values || []).map(val);
    if ('integerValue' in v) return Number(v.integerValue);
    if ('doubleValue' in v) return v.doubleValue;
    if ('stringValue' in v) return v.stringValue;
    if ('booleanValue' in v) return v.booleanValue;
    return null;
  }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
  function ago(ms, t) {
    var m = Math.max(0, Math.round((Date.now() - ms) / 60000));
    if (m < 2) return t[0];
    if (m < 60) return fill(t[1], { m: m });
    if (m < 2880 || t.length < 4) return fill(t[2], { h: Math.round(m / 60) });
    return fill(t[3], { d: Math.round(m / 1440) });
  }
  function name(d, id) { var n = (d.names || {})[id]; return n ? n[de ? 0 : 1] : id; }
  function bars(list, d, value, label) {
    var ul = el('ul', 'bars'), max = list.reduce(function (a, r) { return Math.max(a, value(r)); }, 1);
    list.forEach(function (r) {
      var li = el('li'), bar = el('span', 'bar');
      li.appendChild(el('span', 'bl', name(d, r.id)));
      bar.style.setProperty('--w', (100 * value(r) / max).toFixed(1) + '%');
      li.appendChild(bar);
      li.appendChild(el('span', 'bv', label(r)));
      ul.appendChild(li);
    });
    return ul;
  }
  function card(id, node) { var c = document.getElementById(id); c.appendChild(node); c.hidden = false; }
  fetch('""" + IDLE_LIVE_URL + r"""', { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : Promise.reject(r.status); }).then(function (doc) {
    var d = val({ mapValue: { fields: doc.fields || {} } });
    if (!d.at || Date.now() - d.at > 3 * 86400000) return;
    document.getElementById('live-meta').textContent = fill(T.players, { p: fmt(d.players || 0), a: fmt(d.active || 0) }) + ' · ' + ago(d.at, T.upd);
    if ((d.top || []).length) {
      var ol = el('ol', 'rank');
      d.top.forEach(function (r) {
        var li = el('li'), who = el('span', 'who');
        who.appendChild(el('b', '', r.n || '?'));
        if (r.g) who.appendChild(el('small', '', r.g));
        li.appendChild(who);
        li.appendChild(el('span', 'val', fill(T.lv, { n: fmt(r.lv) })));
        ol.appendChild(li);
      });
      card('live-top', ol);
    }
    if ((d.guilds || []).length) {
      var og = el('ol', 'rank');
      d.guilds.forEach(function (g) { var li = el('li'); li.appendChild(el('b', 'who', g.n || '?')); li.appendChild(el('span', 'val', fill(T.pts, { n: fmt(g.s) }))); og.appendChild(li); });
      card('live-guilds', og);
    }
    card('live-now', (d.acts || []).length ? bars(d.acts.slice(0, 8), d, function (r) { return r.n; }, function (r) { return fmt(r.n); }) : el('p', 'none', T.none));
    if ((d.wxp || []).length) card('live-wxp', bars(d.wxp, d, function (r) { return r.xp; }, function (r) { return fmt(r.xp); }));
    if ((d.feed || []).length) {
      var uf = el('ul', 'feed');
      d.feed.forEach(function (f) {
        var t = T.feed[f.k];
        if (!t) return;
        var li = el('li');
        li.appendChild(el('span', '', fill(t, { n: f.n || '?', x: de ? f.de : f.en })));
        li.appendChild(el('small', '', ago(f.at, T.ago)));
        uf.appendChild(li);
      });
      card('live-feed', uf);
    }
    box.hidden = false;
  }).catch(function () {});
})();
"""


def idle(lang):
    p = T[lang]["prefix"] + "../"
    h = IDLE[lang]
    img = lambda n: f"{p}img/idle/{lang}/{n}.jpg"
    is_open = bool(IDLE_TESTFLIGHT_URL) or IDLE_ANDROID_OPEN
    # Nur das iPhone offen: Hinweis, Einleitung und FAQ-Antwort sagen, dass Android noch folgt.
    ios_only = bool(IDLE_TESTFLIGHT_URL) and not IDLE_ANDROID_OPEN
    if ios_only:
        when = h["faq_when_ios"]
        h = {**h, "tag_open": h["tag_ios"], "beta_lead": h["beta_lead_ios"],
             "faq": [when if q == when[0] else (q, a) for q, a in h["faq"]]}
    elif IDLE_TESTFLIGHT_URL and IDLE_ANDROID_OPEN:
        # Beide offen: Einleitung und FAQ-Antwort sagen, dass der Test läuft (nicht „startet bald“).
        when = h["faq_when_all"]
        h = {**h, "beta_lead": h["beta_lead_all"],
             "faq": [when if q == when[0] else (q, a) for q, a in h["faq"]]}
    mail = lambda dev: f"mailto:{CONTACT}?subject=Bannerfall%20Idle%20Beta%20({dev})"
    urls = {"testflight_app": TESTFLIGHT_APP_URL, "testflight": IDLE_TESTFLIGHT_URL, "group": ANDROID_BETA_URL,
            "optin": IDLE_ANDROID_OPTIN_URL, "store": IDLE_ANDROID_STORE_URL}

    def step(i, t, k, x, live):
        # Noch nicht verfügbare Schritte als graue Fläche ohne Link.
        if live:
            btn = f'<a class="btn gold" href="{urls[k]}" target="_blank" rel="noopener">{gold_face(p, t)}</a>'
        else:
            btn = f'<span class="btn off">{t}<small>{h["soon"]}</small></span>'
        return f'<li><span class="snum">{i + 1}</span><div>{btn}<p>{x}</p></div></li>'

    if IDLE_TESTFLIGHT_URL:
        ios = "".join(step(i, t, k, x, True) for i, (t, k, x) in enumerate(h["ios_steps"]))
    else:
        ios = (f'<li><span class="snum">1</span><div><a class="btn gold" href="{mail("iPhone")}">{gold_face(p, h["notify"])}</a>'
               f'<p>{h["notify_ios"]}</p></div></li>')
    android = "".join(step(i, t, k, x, IDLE_ANDROID_OPEN or k == "group") for i, (t, k, x) in enumerate(h["android_steps"]))
    beta_cards = (f'<div class="bcard ios"><h3>iPhone</h3><ol class="asteps">{ios}</ol></div>'
                  f'<div class="bcard android"><h3>Android</h3><ol class="asteps">{android}</ol></div>')
    facts = "".join(f'<div class="fact"><b>{n}</b><span>{t}</span></div>' for n, t in h["facts"])
    how = "".join(f'<li class="step"><span class="num">{gold_face(p, i + 1)}</span><h3>{t}</h3><p>{x}</p></li>' for i, (t, x) in enumerate(h["how"]))
    # Funktionen als Themenliste mit einem Handy: das gewählte Thema zeigt sein Bild (Begleittiere haben einen eigenen Abschnitt).
    x = IDLE_EXTRA[lang]
    fl = [f for f in h["features"] if f[0] != "pet"]
    xp_pics = "".join(f'<img src="{img(n)}" alt="{t}"{"" if i == 0 else " loading=\"lazy\""} width="720" height="1280"{" class=\"on\"" if i == 0 else ""}>'
                      for i, (n, t, _) in enumerate(fl))
    xp_items = "".join(f'<button type="button" role="tab" class="xp-item{" on" if i == 0 else ""}" aria-selected="{"true" if i == 0 else "false"}"><b>{t}</b><span>{d}</span></button>'
                       for i, (_, t, d) in enumerate(fl))
    feats = (f'<div class="xp"><div class="xp-phone"><div class="phone">{xp_pics}</div></div>'
             f'<div class="xp-side"><p class="xp-hint">{x["explore_hint"]}</p><div class="xp-list" role="tablist">{xp_items}</div>'
             f'<p class="xp-text">{fl[0][2]}</p></div></div>')
    k = 1 if lang == "en" else 0
    bosses = "".join(f'<figure class="boss k{b[3]}"><img src="{p}img/idle/art/{b[0]}.webp" alt="" loading="lazy" width="220" height="220">'
                     f'<figcaption><b>{b[1 + k]}</b><span>{x["kinds"][b[3]]}</span></figcaption></figure>' for b in IDLE_BOSSES)
    pet_one = "".join(f'<li><img src="{p}img/idle/art/{a}.webp" alt="{(de, en)[k]}" title="{(de, en)[k]}" loading="lazy" width="160" height="160"></li>'
                      for a, de, en in IDLE_PETS)
    # Zweimal hintereinander, damit das Band nahtlos durchläuft (zweite Hälfte für Vorleseprogramme ausgeblendet).
    pets = f'<ul class="pet-band">{pet_one}</ul><ul class="pet-band" aria-hidden="true">{pet_one}</ul>'
    # Live aus dem Spiel: leere Karten, das Skript (LIVE_JS) füllt sie und blendet den Abschnitt erst mit Daten ein.
    live_t = json.dumps({"players": x["live_players"], "upd": x["live_ago"], "lv": x["live_lv"], "pts": x["live_pts"],
                         "none": x["live_none"], "feed": x["feed"], "ago": x["ago"]}, ensure_ascii=False).replace("</", "<\\/")
    lcard = lambda i, t, wide="": f'<div class="lcard{wide}" id="live-{i}" hidden><h3>{t}</h3></div>'
    live = (f'<section class="live" id="live" hidden data-show="{1 if IDLE_LIVE else 0}" data-lang="{lang}"><h2>{x["live_title"]}</h2>'
            f'<p class="section-lead">{x["live_lead"]} <span id="live-meta"></span></p><div class="live-grid">'
            + lcard("top", x["live_top"]) + '<div class="lcol">' + lcard("now", x["live_now"]) + lcard("guilds", x["live_guilds"]) + '</div>'
            + lcard("wxp", x["live_wxp"], " wide") + lcard("feed", x["live_feed"], " wide")
            + f'</div><script type="application/json" id="live-t">{live_t}</script></section>')
    # Neu im Betatest: wie die Zeilen oben, mit Hinweis „Im Betatest“ über der Überschrift.
    news = "".join(
        f'<article class="row{" flip" if i % 2 else ""}"><div class="shot"><img src="{img(n)}" alt="{t}" loading="lazy" width="720" height="1280"></div>'
        f'<div class="copy"><span class="badge">{h["new_badge"]}</span><h3>{t}</h3><p>{x}</p></div></article>'
        for i, (n, t, x) in enumerate(h["new"])
    )
    fair = "".join(f'<div class="feature"><h3>{t}</h3><p>{x}</p></div>' for t, x in h["fair"])
    shots = "".join(f'<img src="{img(n)}" alt="Bannerfall Idle" loading="lazy" width="720" height="1280">' for n in IDLE_SHOTS)
    dots = "".join(f'<button type="button" class="dot{" on" if i == 0 else ""}" aria-label="{i + 1}"></button>' for i in range(len(IDLE_SHOTS)))
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in h["faq"])
    body = f"""
<main class="idle">
<section class="hero">
<div>
<span class="tag">{gold_face(p, h["tag_open" if is_open else "tag_soon"])}</span>
<h1>Bannerfall Idle</h1>
<p class="sub">{h["sub"]}</p>
<p class="lead">{h["lead"]}</p>
<div class="cta"><a class="btn gold" href="#beta">{gold_face(p, h["end_cta"])}</a><a class="btn ghost" href="#features">{h["cta"]}</a></div>
</div>
<div class="phones">
<img class="float f1" src="{p}img/idle/art/boss_wyrm.webp" alt="" width="220" height="220">
<img class="float f2" src="{p}img/idle/art/sb_golem.webp" alt="" width="220" height="220">
<img class="float f3" src="{p}img/idle/art/pet_fishing.webp" alt="" width="160" height="160">
<div class="phone back"><img src="{img("drawer2")}" alt="" width="720" height="1280"></div>
<div class="phone"><img src="{img("slayer_combat")}" alt="Bannerfall Idle" width="720" height="1280"></div>
</div>
</section>
<section class="facts">{facts}</section>
<section><h2>{h["how_title"]}</h2><ol class="steps">{how}</ol></section>
<section id="new" class="new"><h2>{h["new_title"]}</h2><p class="section-lead">{h["new_lead"]}</p><div class="rows">{news}</div></section>
<section id="features" class="explore"><h2>{h["features_title"]}</h2>{feats}</section>
<section class="bosses"><h2>{x["bosses_title"]}</h2><p class="section-lead">{x["bosses_lead"]}</p><div class="boss-grid">{bosses}</div></section>
<section class="pets"><h2>{x["pets_title"]}</h2><p class="section-lead">{x["pets_lead"]}</p><div class="pet-strip">{pets}</div></section>
{live}
<section class="slider"><div class="slider-head"><h2>{h["shots_title"]}</h2><div class="arrows"><button type="button" class="arrow" data-dir="-1" aria-label="{h["prev"]}">{gold_face(p, "‹")}</button><button type="button" class="arrow" data-dir="1" aria-label="{h["next"]}">{gold_face(p, "›")}</button></div></div><div class="gallery">{shots}</div><div class="dots">{dots}</div></section>
<section><h2>{h["fair_title"]}</h2><div class="features four">{fair}</div></section>
<section class="beta" id="beta"><h2>{h["beta_title"]}</h2><p class="section-lead">{h["beta_lead"]}</p><div class="bcards">{beta_cards}</div></section>
<section class="faq"><h2>{h["faq_title"]}</h2>{faq}</section>
<section class="final"><h2>{h["end_title"]}</h2><p>{h["end_text"]}</p><a class="btn gold" href="#beta">{gold_face(p, h["end_cta"])}</a><p class="other">{h["other"]}</p></section>
</main>"""
    body += "<script>\n" + PAGE_JS + IDLE_JS + LIVE_JS + "</script>"
    page(lang, "index.html", h["title"], body, h["lead"], idle=True)


# Pressekit (presskit.html, de/presskit.html). Bilder, Logo und Trailer als ZIP unter presskit/ (aus game/social_media/launch_outreach/presskit).
RELEASE = {"en": "November 2026 (iOS) · Android: open test, release coming soon", "de": "November 2026 (iOS) · Android: offener Test, Start folgt bald"}
PRESS = {
    "en": {
        "title": "Press kit – Bannerfall",
        "lead": "Everything you need to write about Bannerfall: Tiny Battle. Screenshots, logo and trailer are free to use for coverage.",
        "facts_title": "Fact sheet",
        "facts": [
            ("Title", "Bannerfall: Tiny Battle"),
            ("Developer", "Jakob Ehmann, solo indie developer from Hausmannstätten near Graz, Austria"),
            ("Release", None),
            ("Platforms", "iPhone and iPad (iOS) · Android"),
            ("Price", "Free to play, optional in-app purchases, optional reward videos, no energy system"),
            ("Genre", "Lane battle strategy / army builder"),
            ("Languages", "English, German"),
            ("Engine", "Godot 4"),
            ("Contact", None),
        ],
        "about_title": "About the game",
        "about": [
            "Bannerfall is a cute but tactical lane battle game: build your army, rain fire on the enemy and storm their castle before your own falls.",
            "Every battle plays differently: each level-up offers three cards – new units, upgrades, abilities or spells. Between battles, players collect and ascend 22 units, forge gear with elemental effects, pick talent paths and take on a raid with eight bosses.",
            "The game is fair to play: the whole campaign is free, there is no energy system, and videos are only shown when the player chooses one.",
        ],
        "features_title": "Key features",
        "features": ["22 units, each transforming twice when ascended", "3 spells and a hero that can turn a battle", "A new card choice at every level-up", "Forge with fire, ice, poison, lightning and light", "Talent paths for every class", "Raid with 8 bosses and a visible set armour", "6 worlds with boss stages", "Tournaments, leaderboard, friends and invite codes"],
        "dev_title": "About the developer",
        "dev": "Bannerfall is made by Jakob Ehmann, a solo developer from Styria, Austria. Development started at the end of September 2026; about six weeks later the game launched on the App Store, with a public beta on iPhone and Android in between.",
        "dl_title": "Downloads",
        "dl": [("presskit/bannerfall_presskit.zip", "Everything as ZIP (screenshots EN/DE, logo, app icon, gameplay stills, launch trailer)")],
        "links_title": "Links",
        "store": "App Store",
        "site": "Website",
        "shots_title": "Screenshots",
    },
    "de": {
        "title": "Presse – Bannerfall",
        "lead": "Alles, was du für einen Bericht über Bannerfall: Tiny Battle brauchst. Screenshots, Logo und Trailer dürfen für die Berichterstattung frei verwendet werden.",
        "facts_title": "Steckbrief",
        "facts": [
            ("Titel", "Bannerfall: Tiny Battle"),
            ("Entwickler", "Jakob Ehmann, Solo-Indie-Entwickler aus Hausmannstätten bei Graz, Österreich"),
            ("Erscheinen", None),
            ("Plattformen", "iPhone und iPad (iOS) · Android"),
            ("Preis", "Kostenlos spielbar, freiwillige Käufe, freiwillige Belohnungsvideos, kein Energiesystem"),
            ("Genre", "Lane-Battle-Strategie / Armee aufbauen"),
            ("Sprachen", "Deutsch, Englisch"),
            ("Engine", "Godot 4"),
            ("Kontakt", None),
        ],
        "about_title": "Über das Spiel",
        "about": [
            "Bannerfall ist ein niedliches, aber taktisches Lane-Battle-Spiel: Armee aufstellen, Feuer regnen lassen und die gegnerische Burg stürmen, bevor die eigene fällt.",
            "Jeder Kampf läuft anders: Bei jedem Stufenaufstieg gibt es drei Karten zur Wahl – neue Einheiten, Verbesserungen, Fähigkeiten oder Zauber. Zwischen den Kämpfen sammeln Spieler 22 Einheiten und lassen sie aufsteigen, schmieden Ausrüstung mit Element-Wirkungen, wählen Talentwege und stellen sich einem Raid mit acht Bossen.",
            "Das Spiel ist fair: Die ganze Kampagne ist kostenlos, es gibt kein Energiesystem, und Videos laufen nur, wenn man selbst eines wählt.",
        ],
        "features_title": "Das Wichtigste",
        "features": ["22 Einheiten, jede verwandelt sich beim Aufstieg zweimal", "3 Zauber und ein Held, der Kämpfe dreht", "Bei jedem Stufenaufstieg eine neue Kartenwahl", "Schmiede mit Feuer, Eis, Gift, Blitz und Licht", "Talentwege für jede Klasse", "Raid mit 8 Bossen und sichtbarer Set-Rüstung", "6 Welten mit Boss-Stufen", "Turniere, Rangliste, Freunde und Einladungs-Codes"],
        "dev_title": "Über den Entwickler",
        "dev": "Bannerfall stammt von Jakob Ehmann, einem Solo-Entwickler aus der Steiermark. Die Entwicklung begann Ende September 2026; rund sechs Wochen später erschien das Spiel im App Store, dazwischen lief ein öffentlicher Betatest auf iPhone und Android.",
        "dl_title": "Downloads",
        "dl": [("presskit/bannerfall_presskit.zip", "Alles als ZIP (Screenshots DE/EN, Logo, App-Symbol, Spielszenen, Launch-Trailer)")],
        "links_title": "Links",
        "store": "App Store",
        "site": "Website",
        "shots_title": "Screenshots",
    },
}


def presskit(lang):
    t = PRESS[lang]
    p = T[lang]["prefix"]
    rows = "".join(
        f"<tr><th>{k}</th><td>{v if v is not None else (RELEASE[lang] if i == 2 else f'<a href=\"mailto:{CONTACT}?subject=Bannerfall%20Press\">{CONTACT}</a>')}</td></tr>"
        for i, (k, v) in enumerate(t["facts"]))
    about = "".join(f"<p>{x}</p>" for x in t["about"])
    feats = "".join(f"<li>{x}</li>" for x in t["features"])
    dl = "".join(f'<li><a href="{p}{h}">{x}</a></li>' for h, x in t["dl"])
    shots = "".join(f'<a href="{p}img/{lang}/{n}.jpg"><img src="{p}img/{lang}/{n}.jpg" alt="Bannerfall" loading="lazy" width="720" height="1280" style="width:31%;height:auto;margin:1%;border-radius:12px"></a>'
                    for n in ["battle", "spell", "cards", "unit", "raid", "victory"])
    body = f"""<main class="doc">
<h1>{t["title"].split(" – ")[0]}</h1>
<p>{t["lead"]}</p>
<h2>{t["facts_title"]}</h2>
<table>{rows}</table>
<h2>{t["about_title"]}</h2>
{about}
<h2>{t["features_title"]}</h2>
<ul>{feats}</ul>
<h2>{t["dev_title"]}</h2>
<p>{t["dev"]}</p>
<h2>{t["dl_title"]}</h2>
<ul>{dl}</ul>
<h2>{t["shots_title"]}</h2>
<div>{shots}</div>
<h2>{t["links_title"]}</h2>
<ul><li><a href="{APP_STORE_URL}">{t["store"]}</a></li><li><a href="{p}index.html">{t["site"]}</a></li></ul>
</main>"""
    page(lang, "presskit.html", t["title"], body, t["lead"])


# Pressekit von Bannerfall Idle (idle/presskit.html, de/idle/presskit.html). ZIP unter presskit/bannerfall_idle_presskit.zip
# (Bildschirmfotos EN/DE aus dem Spiel, Logo, App-Symbol, Steckbrief; Trailer seit 30.11.2026 entfernt, zeigte die Geschichte); Ablauf in /Users/jakob/idle/docs/marketing.md.
IDLE_RELEASE = {"en": "Open beta on iPhone (TestFlight) and Android (closed test) · release date to be announced",
                "de": "Offener Betatest auf dem iPhone (TestFlight) und unter Android (geschlossener Test) · Starttermin folgt"}
IDLE_PRESS_SHOTS = ["group", "skillboss", "raid", "arena", "offline", "drawer2", "slayer_combat", "boss_fight", "expeditions"]
IDLE_PRESS = {
    "en": {
        "title": "Press kit: Bannerfall Idle",
        "lead": "Everything you need to write about Bannerfall Idle. Screenshots and logo are free to use for coverage.",
        "facts_title": "Fact sheet",
        "facts": [
            ("Title", "Bannerfall Idle"),
            ("Developer", "Jakob Ehmann, solo indie developer from Hausmannstätten near Graz, Austria"),
            ("Release", None),
            ("Platforms", "iPhone and iPad (iOS) · Android"),
            ("Price", "Free to play, optional one-time Supporter purchase, optional reward videos, no energy system"),
            ("Genre", "Idle RPG / skilling RPG"),
            ("Languages", "English, German"),
            ("Engine", "Godot 4"),
            ("Contact", None),
        ],
        "about_title": "About the game",
        "about": [
            "Bannerfall Idle is a relaxed idle RPG for phones. Players pick an activity like chopping trees, mining, fishing, smithing or fighting, and their hero keeps at it, even while the app is closed.",
            "25 skills go all the way to level 99, every target has its own mastery, and what one skill gathers, another turns into gear, food, potions and runes. Heroes fight 49 monsters and bosses with melee, ranged or magic, clear dungeons, send out expeditions and collect 35 rare pets.",
            "New in the beta: group dungeons for four players with tank, healer and damage roles, where mercenaries fill the free spots and the group keeps fighting offline; skill bosses for fishing, woodcutting, mining and farming, each beaten in its own arena with the skill instead of a sword; and boss fights on a map that players steer themselves, together with their guild. Guild members and friends can talk in a chat.",
            "The game is fair to play: every skill, area and boss can be reached for free, there is no energy system, and videos only play when the player starts one.",
        ],
        "features_title": "Key features",
        "features": [
            "25 skills to level 99, each target with its own mastery",
            "Offline progress: up to 8 hours, 12 with the optional Supporter purchase",
            "Melee, ranged and magic: 49 monsters and bosses, five dungeons and a boss lair with eleven bosses",
            "Group dungeons with tank, healer and damage roles, a group finder and the raid Ash Throne (beta)",
            "Skill bosses with their own arenas for fishing, woodcutting, mining and farming (beta)",
            "Guilds with a weekly guild boss and boss fights on the map (beta)",
            "Market hall with sell and buy orders, arena, weekly competition, leaderboards, guild and friend chat",
            "35 pets, 577 items in the collection book, expeditions",
        ],
        "dev_title": "About the developer",
        "dev": "Bannerfall Idle is made by Jakob Ehmann, a solo developer from Styria, Austria, who also made the lane battle game Bannerfall: Tiny Battle. Development started on July 3, 2026; the beta has been open on iPhone and Android since November.",
        "dl_title": "Downloads",
        "dl": [("presskit/bannerfall_idle_presskit.zip", "Everything as ZIP (screenshots EN/DE, logo, app icon, fact sheet)")],
        "links_title": "Links",
        "links": [("idle/", "Website"), ("idle/#beta", "Join the beta (iPhone & Android)"), ("index.html", "Bannerfall: Tiny Battle")],
        "shots_title": "Screenshots",
    },
    "de": {
        "title": "Presse: Bannerfall Idle",
        "lead": "Alles, was du für einen Bericht über Bannerfall Idle brauchst. Screenshots und Logo dürfen für die Berichterstattung frei verwendet werden.",
        "facts_title": "Steckbrief",
        "facts": [
            ("Titel", "Bannerfall Idle"),
            ("Entwickler", "Jakob Ehmann, Solo-Indie-Entwickler aus Hausmannstätten bei Graz, Österreich"),
            ("Erscheinen", None),
            ("Plattformen", "iPhone und iPad (iOS) · Android"),
            ("Preis", "Kostenlos spielbar, freiwilliger Einmalkauf „Unterstützer“, freiwillige Belohnungsvideos, kein Energiesystem"),
            ("Genre", "Idle-Rollenspiel / Fertigkeiten-Rollenspiel"),
            ("Sprachen", "Deutsch, Englisch"),
            ("Engine", "Godot 4"),
            ("Kontakt", None),
        ],
        "about_title": "Über das Spiel",
        "about": [
            "Bannerfall Idle ist ein entspanntes Idle-Rollenspiel fürs Handy. Man wählt eine Tätigkeit wie Holzfällen, Bergbau, Fischen, Schmieden oder Kämpfen, und der Held macht weiter, auch wenn die App zu ist.",
            "25 Fertigkeiten gehen bis Stufe 99, jedes Ziel hat seine eigene Meisterschaft, und was eine Fertigkeit sammelt, macht eine andere zu Ausrüstung, Essen, Tränken und Runen. Der Held kämpft im Nahkampf, Fernkampf oder mit Magie gegen 49 Gegner und Bosse, räumt Dungeons, schickt Expeditionen los und sammelt 35 seltene Begleittiere.",
            "Neu im Betatest: Gruppendungeons für vier Spieler mit den Rollen Tank, Heiler und Angreifer, in denen Söldner freie Plätze füllen und die Gruppe auch offline weiterkämpft; Skillbosse für Fischen, Holzfällen, Bergbau und Landwirtschaft, die man jeweils in einer eigenen Arena mit der Fertigkeit statt mit dem Schwert besiegt; und Bosskämpfe auf einer Karte, die man selbst steuert, zusammen mit der eigenen Gilde. Gildenmitglieder und Freunde können sich im Chat schreiben.",
            "Das Spiel ist fair: Jede Fertigkeit, jedes Gebiet und jeder Boss ist kostenlos erreichbar, es gibt kein Energiesystem, und Videos laufen nur, wenn man selbst eines startet.",
        ],
        "features_title": "Das Wichtigste",
        "features": [
            "25 Fertigkeiten bis Stufe 99, jedes Ziel mit eigener Meisterschaft",
            "Offline-Fortschritt: bis zu 8 Stunden, mit dem freiwilligen Unterstützer-Kauf 12",
            "Nahkampf, Fernkampf und Magie: 49 Gegner und Bosse, fünf Dungeons und ein Hort mit elf Bossen",
            "Gruppendungeons mit Tank, Heiler und Angreifer, Gruppensuche und dem Schlachtzug Aschenthron (Betatest)",
            "Skillbosse mit eigenen Arenen für Fischen, Holzfällen, Bergbau und Landwirtschaft (Betatest)",
            "Gilden mit wöchentlichem Gildenboss und Bosskämpfen auf der Karte (Betatest)",
            "Markthalle mit Angeboten und Kaufgesuchen, Arena, Wochen-Wettbewerb, Ranglisten, Chat für Gilde und Freunde",
            "35 Begleittiere, 577 Gegenstände im Sammelbuch, Expeditionen",
        ],
        "dev_title": "Über den Entwickler",
        "dev": "Bannerfall Idle macht Jakob Ehmann, ein Solo-Entwickler aus der Steiermark, Österreich, von dem auch das Lane-Battle-Spiel Bannerfall: Tiny Battle stammt. Die Entwicklung begann am 3. Juli 2026; seit November läuft der Betatest auf dem iPhone und unter Android.",
        "dl_title": "Downloads",
        "dl": [("presskit/bannerfall_idle_presskit.zip", "Alles als ZIP (Screenshots DE/EN, Logo, App-Symbol, Steckbrief)")],
        "links_title": "Links",
        "links": [("idle/", "Website"), ("idle/#beta", "Beim Betatest mitmachen (iPhone & Android)"), ("index.html", "Bannerfall: Tiny Battle")],
        "shots_title": "Screenshots",
    },
}


def idle_presskit(lang):
    t = IDLE_PRESS[lang]
    p = T[lang]["prefix"] + "../"
    rows = "".join(
        f"<tr><th>{k}</th><td>{v if v is not None else (IDLE_RELEASE[lang] if i == 2 else f'<a href=\"mailto:{CONTACT}?subject=Bannerfall%20Idle%20Press\">{CONTACT}</a>')}</td></tr>"
        for i, (k, v) in enumerate(t["facts"]))
    about = "".join(f"<p>{x}</p>" for x in t["about"])
    feats = "".join(f"<li>{x}</li>" for x in t["features"])
    dl = "".join(f'<li><a href="{p}{h}">{x}</a></li>' for h, x in t["dl"])
    links = "".join(f'<li><a href="../{h}">{x}</a></li>' for h, x in t["links"])
    shots = "".join(f'<a href="{p}img/idle/{lang}/{n}.jpg"><img src="{p}img/idle/{lang}/{n}.jpg" alt="Bannerfall Idle" loading="lazy" width="720" height="1280" style="width:31%;height:auto;margin:1%;border-radius:12px"></a>'
                    for n in IDLE_PRESS_SHOTS)
    body = f"""<main class="doc">
<h1>{t["title"].split(" – ")[0]}</h1>
<p>{t["lead"]}</p>
<p><img src="{p}presskit/bannerfall_idle_logo.png" alt="Bannerfall Idle" style="max-width:min(560px,100%);height:auto"></p>
<h2>{t["facts_title"]}</h2>
<table>{rows}</table>
<h2>{t["about_title"]}</h2>
{about}
<h2>{t["features_title"]}</h2>
<ul>{feats}</ul>
<h2>{t["dev_title"]}</h2>
<p>{t["dev"]}</p>
<h2>{t["dl_title"]}</h2>
<ul>{dl}</ul>
<h2>{t["shots_title"]}</h2>
<div>{shots}</div>
<h2>{t["links_title"]}</h2>
<ul>{links}</ul>
</main>"""
    page(lang, "presskit.html", t["title"], body, t["lead"], idle=True)


for lang in ("en", "de"):
    presskit(lang)
    idle_presskit(lang)
    idle(lang)
    home(lang)
    support(lang)
    imprint(lang)
    privacy(lang)
    privacy_idle(lang)
print("ok")
