"""Builds the XeroSoft Labs site (static HTML, Material 3 look) from the APPS data below.

  python3 -I build.py

Writes index.html, apps/<slug>/index.html, apps/<slug>/privacy/index.html (only for apps whose privacy facts are filled in),
privacy/index.html, 404.html, sitemap.xml and robots.txt. Edit APPS, run it, commit, push.
An app with its own website ("home": base URL, "home_repo": its local repo) keeps its privacy, delete-data and terms
pages there: this script writes them into that repo (in the app site's style) and makes the XeroSoft copies redirect
to them, except pages listed in "both", which are full pages on both sites. Commit and push both repos.
Rules: an app shows "Coming soon" until it has a play_url; nothing is claimed that the game doesn't do.
An app whose policy is hosted elsewhere sets "policy_url" (the one on its Play listing) and leaves "privacy" as None.
"""
import html
import json
import hashlib
import os

BASE = "https://xerosoftlabs.github.io"
PLAY_DEV = "https://play.google.com/store/apps/developer?id=XeroSoft+Labs"
STUDIO_EMAIL = "contact@xerosoft.com.np"  # the studio itself, and apps that set "email" to it
EMAIL = "streetstostadium.official@gmail.com"  # default for the older games; matches their Play listings
UPDATED = "2026-12-30"
UPDATED_TEXT = "23 December 2026"  # policy date of apps without their own "updated_text"
SITE_UPDATED_TEXT = "30 December 2026"
ROOT = os.path.dirname(os.path.abspath(__file__))
CSS_V = hashlib.sha1(open(os.path.join(ROOT, "assets/m3.css"), "rb").read()).hexdigest()[:8]

APPS = [
    {
        "slug": "bus-croud",
        "name": "Bus Croud: Crowd Bus Puzzle",
        "short_name": "Bus Croud",
        "package": "com.bus.croud",
        "email": STUDIO_EMAIL,
        "genre": "Puzzle", "genre_icon": "extension", "subgenre": "Crowd bus puzzle",
        "tagline": "Tap buses out of the jam and board the crowd by colour. A relaxing bus puzzle!",
        "description": [
            "The city plaza is packed with passengers, and the parking lot is stuck in a traffic jam.",
            "Tap a bus to drive it out the way its arrow points, park it at the stop, and board the passengers that match its colour. Fill every bus and clear the crowd to finish the level.",
            "Each level is a new parking jam with buses facing every direction. There are only a few parking spots, so the order you pick matters. Levels grow from simple jams to busy plazas with hundreds of passengers.",
        ],
        "features": [
            ("touch_app", "One-tap controls", "Tap a bus to move it in the direction of its arrow."),
            ("psychology", "Plan your moves", "A blocked bus can't get out, so think before you tap."),
            ("palette", "Match the colours", "Board passengers onto the bus of the same colour."),
            ("bolt", "Boosters when you're stuck", "Shuffle or sort the crowd, open an extra parking spot, or undo a move."),
            ("redeem", "Daily rewards", "Claim free coins every day, with bonus gifts on a 30-day streak."),
        ],
        "links": [],
        "shots": 3,
        "play_url": "https://play.google.com/store/apps/details?id=com.bus.croud",
        "price": "Free, contains ads",
        "policy_url": "https://xerosoft.com.np/BusCroud/privacy-policy.html",  # the policy its Play listing links to
        "keywords": "bus puzzle, crowd bus puzzle, bus jam puzzle, parking jam, color sort game",
        "privacy": None,  # policy lives at policy_url
    },
    {
        "slug": "ludo-royale",
        "name": "Ludo Royale: Offline Dice Game",
        "short_name": "Ludo Royale",
        "package": "com.ludo.royale",
        "email": STUDIO_EMAIL,
        "genre": "Board", "genre_icon": "casino", "subgenre": "Classic board game",
        "tagline": "Play Ludo offline against the computer or with friends, 2 to 8 players on one phone.",
        "description": [
            "The classic Ludo board game, playable offline. Roll the dice, race your tokens around the board and bring them all home first.",
            "Play against Easy, Normal or Hard bots, pass the phone around with friends and family, or start a party game with up to 8 players. No account and no internet needed.",
            "Pick Classic, Quick or 5 Minutes mode, set your own house rules, and earn coins to unlock new dice, tokens and boards.",
        ],
        "features": [
            ("smart_toy", "Play against the computer", "Three bot levels: Easy, Normal and Hard."),
            ("groups", "Pass and play", "2, 3 or 4 players take turns on one phone."),
            ("celebration", "Party mode", "2 to 8 players on special boards, mixing people and bots."),
            ("timer", "Three game modes", "Classic, Quick and 5 Minutes."),
            ("tune", "Your house rules", "Choose which rolls bring tokens out, how many tokens to play and the game speed."),
            ("redeem", "Daily bonus and missions", "Earn coins for new dice, token sets and board themes."),
        ],
        "links": [],
        "shots": 3,
        "play_url": "https://play.google.com/store/apps/details?id=com.ludo.royale",
        "price": "Free, contains ads",
        "policy_url": "https://xerosoft.com.np/LudoRoyale/privacy-policy.html",
        "keywords": "ludo, ludo game, ludo offline, board game, dice game, ludo royale",
        "privacy": None,
    },
    {
        "slug": "sheru-city",
        "name": "Sheru Bhai Game: Sheru City",
        "short_name": "Sheru City",
        "package": "com.sherucity.game",
        "email": STUDIO_EMAIL,
        "updated_text": "28 December 2026",
        "genre": "Action", "genre_icon": "location_city", "subgenre": "Open-world action",
        "tagline": "Drive, fight and rule an Indian open city as Sheru Bhai, the lion in a suit.",
        "description": [
            "White suit. Gold chain. Black sunglasses. The city has a new boss, and he has a mane.",
            "Step into Sheru City, an open world with bazaars, highways, villages, a lake and a beach. Live in your own haveli, call your family and bodyguards, and decide what kind of king you want to be.",
            "Take on car chases, rescues, bar fights and side jobs from people all over the map, or just drive around and enjoy the city by day, by night and in the rain.",
        ],
        "features": [
            ("directions_car", "Drive anything", "Classic sedans, a tiger-striped roadster, motorbikes, scooters and buses."),
            ("storefront", "Live the city", "Visit shops and the club, swim in the pool, and buy cars, clothes and gear with money you earn in the game."),
            ("local_police", "Stay ahead of the police", "Cause trouble and the stars go up. Lose them in the back streets, or face them with your crew."),
            ("wifi_off", "Plays offline", "No internet needed, with three graphics levels for different phones."),
        ],
        "links": [],
        "shots": 7,
        "wide": True,  # landscape screenshots
        "play_url": None,
        "keywords": "sheru bhai game, sheru city, indian open world game, open world action game, indian car driving game",
        # privacy facts. Must match the Play Console Data safety form ("no data collected" for 0.1.0: no ads SDK,
        # no analytics, no accounts, no network code). Update both before ads, purchases or analytics ship.
        "deletion_intro": "has no accounts, and XeroSoft Labs receives no data from it. Everything the game saves is on your device. Here is how to delete it.",
        "privacy": {
            "sections": [
                ("Summary", "<p>Sheru City does not collect, share or sell any personal information. The game has no accounts, no ads, no analytics and no online features. We, XeroSoft Labs, receive no data from it.</p>"),
                ("Your game progress", "<p>Your progress and settings are saved on your device. If device backup is switched on, Android may include them in your own Google backup, which we can't see. Uninstalling the game, or clearing its storage in Android Settings &rarr; Apps, deletes them from the device.</p>"),
                ("Ads and purchases", "<p>The current version shows no ads and sells nothing for real money. The shops in the game use only money earned in the game. If ads or real-money purchases are added later, this policy will be updated before that version is released.</p>"),
                ("Permissions", "<p>The game engine and the Google Play component that delivers the game's files declare internet access, network state and background download permissions. The game itself sends nothing over the internet. It does not ask for access to your contacts, camera, microphone, location, photos or files.</p>"),
                ("Google Play", "<p>Google Play may collect data when you download and update the game, and may give us general statistics and crash reports, as described in the <a href=\"https://policies.google.com/privacy\" rel=\"noopener\">Google Privacy Policy</a>.</p>"),
                ("Deleting your data", "<p>See <a href=\"../delete-data/\">how to delete your data</a>.</p>"),
                ("Children", "<p>The game shows cartoon-style violence and is not meant for children. It collects no personal information from anyone, including children.</p>"),
                ("Changes", "<p>If an update changes what data the game uses, we update this policy before that update is released. The date above shows the latest version.</p>"),
            ],
            "deletion": [
                ("Progress on your device", "<p>Uninstall the game, or clear its storage in Android Settings &rarr; Apps &rarr; Sheru City &rarr; Storage. This deletes it from the device immediately.</p>"),
                ("Google backup", "<p>If device backup is switched on, a copy may be in your own Google backup. You can manage or delete your backups in Android Settings &rarr; Google &rarr; Backup, or in Google Drive.</p>"),
                ("Data we hold", "<p>None. The game sends nothing to us.</p>"),
                ("Ask us", "<p>Questions? Email <a href=\"mailto:{EMAIL}?subject=Sheru%20City%20data\">{EMAIL}</a>. We keep your email only as long as needed to answer it.</p>"),
            ],
            "terms": [
                ('Agreement', '<p>These terms apply to <b>Sheru Bhai Game: Sheru City</b> ("the game"), made by <b>XeroSoft Labs</b> ("we", "us"). By downloading or playing the game you agree to them. If you don\'t agree, please don\'t use the game. The Google Play Terms of Service also apply to apps downloaded from Google Play.</p>'),
                ('Your licence', '<p>We give you a personal, non-exclusive, non-transferable, revocable licence to install and play the game on devices you own or control, for your own non-commercial entertainment. You may not copy, modify, decompile, reverse engineer, resell or distribute the game, or use cheats, modified versions or exploits, except where the law or an open licence allows it.</p>'),
                ('In-game money and items', "<p>Money, cars, clothes, weapons and other items in the game are virtual. They have no real-world value, can't be bought with or exchanged for real money or transferred, and are licensed to you, not sold. We may change, rebalance or remove them in updates. If you uninstall the game or lose your device, your progress can be lost.</p>"),
                ('It is only a game', "<p>Sheru City is fiction. Its people, places and events are invented. Don't copy its driving, fighting or crimes in real life.</p>"),
                ('Ownership', '<p>The game belongs to XeroSoft Labs and its licensors. Some 3D models, sounds and fonts are made by other creators and used under open licences such as Creative Commons Attribution; they stay the property of their creators, who are credited in the game.</p>'),
                ('Updates and availability', '<p>We may update, change or stop offering the game, or any part of it, at any time.</p>'),
                ('No warranty', '<p>The game is provided "as is" and "as available", without warranties of any kind, to the extent the law allows. We don\'t promise that it will be error-free or uninterrupted.</p>'),
                ('Limitation of liability', "<p>To the extent the law allows, XeroSoft Labs is not liable for indirect, incidental or consequential damages, or for loss of data or progress, arising from your use of the game. Nothing in these terms limits rights you have under consumer law that can't be excluded.</p>"),
                ('Changes to these terms', '<p>We may update these terms. The date above shows the latest version. If you keep playing after a change, the new terms apply.</p>'),
            ],
        },
    },
    {
        "slug": "street-to-stadium",
        "name": "Street to Stadium: Football",
        "short_name": "Street to Stadium",
        "package": "com.s2stadium.game",
        "genre": "Sports", "genre_icon": "sports_soccer", "subgenre": "Idle football career",
        "tagline": "Juggle, train and go from street kid to football star.",
        "description": [
            "From a torn ball on the street to the biggest stadium in the world. Street to Stadium is an idle football game about one kid with a big dream.",
            "Juggle for coins and fans, train every skill, and climb the football career ladder: School Tournament, Youth Academy, Lower League, Top League, the Continental Giants and finally the National Team.",
            "Upgrade your gear, unlock kits, boots and balls, move out of Mum's sofa into your own place, and keep earning while you're away.",
        ],
        "features": [
            ("touch_app", "Juggle on the street", "Tap to keep the ball up. Long combos earn cash and fans."),
            ("fitness_center", "Train every skill", "Pace, Shooting, Passing, Dribbling, Defending and Stamina, with new tricks as you level up."),
            ("emoji_events", "Build your career", "Sign for bigger clubs all the way to the National Team."),
            ("checkroom", "Collect the gear", "12 balls, 12 kits and boots from Worn Sneakers to Champion Boots."),
        ],
        "links": [
            ("language", "Official website", "https://s2stadium.github.io"),
            ("photo_camera", "Instagram", "https://www.instagram.com/s2stadium"),
            ("music_note", "TikTok", "https://www.tiktok.com/@s2stadium"),
            ("smart_display", "YouTube", "https://www.youtube.com/@s2stadium"),
            ("groups", "Facebook", "https://www.facebook.com/s2stadium"),
            ("alternate_email", "X", "https://x.com/s2stadium"),
            ("forum", "Threads", "https://www.threads.net/@s2stadium"),
        ],
        "shots": 5,
        "play_url": None,
        "keywords": "football game, soccer game, idle football, football career game, juggling game",
        # privacy facts. Must match the Play Console Data safety form (declared 2026-12-19 for the store
        # version: Google AdMob ads and optional Google Play Games sign-in). Sections are (heading, HTML).
        "home": "https://s2stadium.github.io",
        "home_repo": "../s2stadium.github.io",
        "both": ["delete-data"],  # also a full page here, not a redirect (Play Console's data deletion URL points here)
        "privacy": {
            "sections": [
                ("Summary", "<p>The game is free and shows ads from <b>Google AdMob</b>. You can optionally sign in with <b>Google Play Games</b> for achievements, leaderboards and saved games. We, XeroSoft Labs, do not run servers of our own and do not store, sell or see your personal information. The data described below is collected by Google's services, which the game uses.</p>"),
                ("Ads (Google AdMob)", "<p>To show ads, measure them and prevent fraud, the Google Mobile Ads SDK collects and shares with Google:</p><ul><li><b>Device identifiers:</b> your Android advertising ID and app set ID.</li><li><b>Approximate location:</b> estimated from your IP address (not GPS).</li><li><b>App interactions:</b> such as app launches, taps and ad views.</li><li><b>Diagnostics:</b> such as crash logs, app launch time and performance.</li></ul><p>In the European Economic Area, the UK and Switzerland the game asks for your consent before personalised ads are shown, and you can change your choice later in the game's settings. Anywhere, you can reset or delete your advertising ID in Android settings (Settings &rarr; Google &rarr; Ads) to stop personalised ads. How Google uses this data: <a href=\"https://policies.google.com/technologies/partner-sites\" rel=\"noopener\">How Google uses information from apps that use its services</a> and the <a href=\"https://policies.google.com/privacy\" rel=\"noopener\">Google Privacy Policy</a>.</p>"),
                ("Google Play Games (optional)", "<p>Signing in is optional; the game is fully playable without it. If you sign in, Google Play Games Services shares your gamer identity (gamertag and avatar) with the game and stores your achievements, scores, experience and saved game progress on Google's servers, together with analytics and diagnostics that Google uses to run the service. Your gamertag may appear on leaderboards, depending on your Play Games visibility settings. We do not ask for your friends list.</p>"),
                ("Your game progress", "<p>Your progress (money, skills, items and settings) is saved on your device. If you use Play Games saved games, a copy is also stored in your Google account. Uninstalling the game deletes the copy on your device.</p>"),
                ("Purchases", "<p>The game's shop uses in-game money only. If real-money purchases are added later, they will be handled by Google Play billing, and this policy will be updated first.</p>"),
                ("Permissions", "<p>The game uses internet access (for ads and Play Games) and vibration (for haptic feedback, which you can turn off with VIBRATION in the game's settings). It does not ask for access to your contacts, camera, microphone, precise location, photos or files.</p>"),
                ("Security", "<p>Data collected by AdMob and Play Games is encrypted in transit (TLS/HTTPS).</p>"),
                ("Deleting your data", "<p>See <a href=\"../delete-data/\">how to delete your data</a> for each kind of data and how long it is kept.</p>"),
                ("Children", "<p>The game is designed for players aged 18 and over. It is not directed at children, and we do not knowingly collect personal information from children under 13.</p>"),
                ("Changes", "<p>If an update changes what data the game uses, we update this policy before that update is released. The date above shows the latest version.</p>"),
            ],
            "deletion": [
                ("Play Games data", "<p>Your gamertag, achievements, scores, experience and saved games are stored by Google. Delete them in the <b>Google Play Games</b> app (Profile &rarr; Settings &rarr; Delete Play Games account &amp; data), or for this game only under its entry in your Play Games profile, or from your Google Account at <a href=\"https://myaccount.google.com/\" rel=\"noopener\">myaccount.google.com</a>. Google deletes it as described in its privacy policy.</p>"),
                ("Ad data", "<p>Ad data is linked to your Android advertising ID. Open Android <b>Settings &rarr; Google &rarr; Ads</b> and choose <b>Delete advertising ID</b> (or Reset). Data linked to the old ID can no longer be connected to you. Google keeps ad data as described in the <a href=\"https://policies.google.com/privacy\" rel=\"noopener\">Google Privacy Policy</a>.</p>"),
                ("Progress on your device", "<p>Uninstall the game, or clear its storage in Android Settings &rarr; Apps. This deletes it immediately.</p>"),
                ("Ask us", "<p>Email <a href=\"mailto:{EMAIL}?subject=Data%20deletion%20request\">{EMAIL}</a> with the subject \"Data deletion request\". We keep no player data on our own servers, so we will confirm that within 30 days and help you with the steps above. We keep your email only as long as needed to answer it.</p>"),
            ],
            "terms": [
                ('Agreement', '<p>These terms apply to <b>Street to Stadium: Football</b> ("the game"), made by <b>XeroSoft Labs</b> ("we", "us"). By downloading or playing the game you agree to them. If you don\'t agree, please don\'t use the game. The Google Play Terms of Service also apply to apps downloaded from Google Play.</p>'),
                ('Your licence', '<p>We give you a personal, non-exclusive, non-transferable, revocable licence to install and play the game on devices you own or control, for your own non-commercial entertainment. You may not copy, modify, decompile, reverse engineer, resell or distribute the game, or use cheats, bots, modified versions or exploits, except where the law allows it.</p>'),
                ('In-game money and items', "<p>Cash, gold, gear, kits, boots, balls and other items in the game are virtual. They have no real-world value, can't be exchanged for real money or transferred, and are licensed to you, not sold. We may change, rebalance or remove them in updates. If you uninstall the game or lose your device without a backup, your progress can be lost.</p>"),
                ('Ads', '<p>The game is free and shows ads served by Google AdMob. Some ads may give in-game rewards when you choose to watch them. We don\'t control the content of third-party ads or the products they promote. How ad data is handled is described in the <a href="../privacy/">privacy policy</a>.</p>'),
                ('Google Play Games', "<p>Signing in with Google Play Games is optional. If you use it, Google's terms apply to your Play Games account, achievements, leaderboards and saved games.</p>"),
                ('Fair play', "<p>Don't use the game to break the law, to harm other people, or to interfere with the game or the services it uses. We may limit or end your access to features such as leaderboards if you break these terms.</p>"),
                ('Ownership', '<p>The game, its name, characters, art, music and code belong to XeroSoft Labs or its licensors. Street to Stadium uses no real football clubs, players, leagues or brands; any similarity is coincidental.</p>'),
                ('Updates and availability', '<p>We may update, change or stop offering the game, or any part of it, at any time. Some features need an internet connection or third-party services that may not always be available.</p>'),
                ('No warranty', '<p>The game is provided "as is" and "as available", without warranties of any kind, to the extent the law allows. We don\'t promise that it will be error-free or uninterrupted.</p>'),
                ('Limitation of liability', "<p>To the extent the law allows, XeroSoft Labs is not liable for indirect, incidental or consequential damages, or for loss of data or progress, arising from your use of the game. Nothing in these terms limits rights you have under consumer law that can't be excluded.</p>"),
                ('Changes to these terms', '<p>We may update these terms. The date above shows the latest version. If you keep playing after a change, the new terms apply.</p>'),
            ],
        },
    },
    {
        "slug": "sky-cutter",
        "name": "Sky Cutter: Kite Flying Fight",
        "short_name": "Sky Cutter",
        "package": "com.skycutter.kitefight",
        "updated_text": "27 December 2026",  # this app's policy date (the site default is UPDATED_TEXT)
        "genre": "Sports", "genre_icon": "air", "subgenre": "Kite fighting",
        "tagline": "Rooftop kite fights! Cut rival kites with sharp manjha and rule the sky.",
        "description": [
            "Climb to the rooftop, catch the wind and cut every kite in the sky. Sky Cutter is a kite flying fight game inspired by the rooftop kite festivals of South Asia.",
            "Steer your patang with one thumb, cross strings with rival flyers and saw through their line before they cut yours. Loot falling kites, chain combos and beat the Champions.",
            "Collect 27 kites, upgrade their Speed, Control, Edge and Grip, and open 10 skies from Morning Rooftops to Starry Night across 100 levels.",
        ],
        "features": [
            ("swipe", "One-thumb kite fights", "Cross strings and keep moving: the faster string wins the pech."),
            ("toys", "27 kites to collect", "From the Sunny starter kite to legendary Inferno and Dragon."),
            ("landscape", "10 skies", "Wind gusts, sky lanterns, monsoon lightning, fog and fireworks."),
            ("wifi_off", "Plays offline", "No internet needed, short runs for a quick break."),
        ],
        "links": [],
        "shots": 5,
        "play_url": None,
        "keywords": "kite flying game, kite fight, kite fighting game, patang game, manjha, kite cutting",
        # privacy facts. Must match the Play Console Data safety form ("no data collected", declared for 0.1.0:
        # no ads SDK, no analytics, no accounts, no network code). Update both before AdMob or analytics ship.
        "privacy": {
            "sections": [
                ("Summary", "<p>Sky Cutter does not collect, store, share or sell any personal information. The game has no accounts, no ads, no analytics and no online features. It plays fully offline. We, XeroSoft Labs, receive no data from it.</p>"),
                ("Your game progress", "<p>Your progress (coins, gems, kites, levels and settings) is saved only in a file on your device. It never leaves your device. Uninstalling the game, or clearing its storage in Android Settings &rarr; Apps, deletes it.</p>"),
                ("Ads and purchases", "<p>The current version shows no ads and sells nothing for real money. Rewards that look like ad offers are paid with in-game coins or gems. If ads (Google AdMob) or real-money purchases are added later, this policy will be updated before that version is released, and the game will ask for consent where the law requires it.</p>"),
                ("Permissions", "<p>The game uses vibration for haptic feedback, which you can turn off with VIBRATION in the game's settings. Its game engine also declares internet access, but the current version sends nothing over the internet. It does not ask for access to your contacts, camera, microphone, location, photos or files.</p>"),
                ("Google Play", "<p>Google Play may collect data when you download and update the game, as described in the <a href=\"https://policies.google.com/privacy\" rel=\"noopener\">Google Privacy Policy</a>. That data is handled by Google, not by the game.</p>"),
                ("Deleting your data", "<p>See <a href=\"../delete-data/\">how to delete your data</a>.</p>"),
                ("Children", "<p>The game is made for a general audience aged 13 and over. It is not directed at children, and it collects no personal information from anyone, including children under 13.</p>"),
                ("Changes", "<p>If an update changes what data the game uses, we update this policy before that update is released. The date above shows the latest version.</p>"),
            ],
            "deletion": [
                ("Progress on your device", "<p>All game data lives on your device. Uninstall the game, or clear its storage in Android Settings &rarr; Apps &rarr; Sky Cutter &rarr; Storage. This deletes it immediately and completely.</p>"),
                ("Data we hold", "<p>None. The game sends nothing to us or to anyone else.</p>"),
                ("Ask us", "<p>Questions? Email <a href=\"mailto:{EMAIL}?subject=Sky%20Cutter%20data\">{EMAIL}</a>. We keep your email only as long as needed to answer it.</p>"),
            ],
            "terms": [
                ('Agreement', '<p>These terms apply to <b>Sky Cutter: Kite Flying Fight</b> ("the game"), made by <b>XeroSoft Labs</b> ("we", "us"). By downloading or playing the game you agree to them. If you don\'t agree, please don\'t use the game. The Google Play Terms of Service also apply to apps downloaded from Google Play.</p>'),
                ('Your licence', '<p>We give you a personal, non-exclusive, non-transferable, revocable licence to install and play the game on devices you own or control, for your own non-commercial entertainment. You may not copy, modify, decompile, reverse engineer, resell or distribute the game, or use cheats, modified versions or exploits, except where the law allows it.</p>'),
                ('In-game coins and items', "<p>Coins, gems, kites, upgrades and other items in the game are virtual. They have no real-world value, can't be bought with or exchanged for real money or transferred, and are licensed to you, not sold. We may change, rebalance or remove them in updates. If you uninstall the game or lose your device, your progress can be lost.</p>"),
                ('Kite flying safety', "<p>Sky Cutter is a cartoon game. Real kite flying with glass-coated or metal string can injure people, birds and animals, and is restricted in some places. Follow local laws and fly real kites safely, away from roads and power lines.</p>"),
                ('Ownership', '<p>The game, its name, characters, art, music and code belong to XeroSoft Labs or its licensors. Kite designs inspired by national colours are a tribute to kite flying traditions and imply no endorsement.</p>'),
                ('Updates and availability', '<p>We may update, change or stop offering the game, or any part of it, at any time.</p>'),
                ('No warranty', '<p>The game is provided "as is" and "as available", without warranties of any kind, to the extent the law allows. We don\'t promise that it will be error-free or uninterrupted.</p>'),
                ('Limitation of liability', "<p>To the extent the law allows, XeroSoft Labs is not liable for indirect, incidental or consequential damages, or for loss of data or progress, arising from your use of the game. Nothing in these terms limits rights you have under consumer law that can't be excluded.</p>"),
                ('Changes to these terms', '<p>We may update these terms. The date above shows the latest version. If you keep playing after a change, the new terms apply.</p>'),
            ],
        },
    },
]

E = html.escape
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&'
         'family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@24,400,0,0&display=swap">')


def head(title, desc, path, image=None, extra=""):
    url = BASE + path
    img = BASE + (image or "/assets/og.png")
    up = "../" * (path.count("/") - 1)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="XeroSoft Labs">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#fafdfc">
<link rel="icon" href="{up}assets/mark.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{up}assets/m3.css?v={CSS_V}">
{extra}</head>
<body>
<header class="bar">
  <a class="brand" href="{up or './'}"><img src="{up}assets/mark.svg" alt="" width="32" height="32">XeroSoft Labs</a>
  <nav><a href="{up}#games">Games</a><a href="{up}#about">About</a><a href="{up}#contact">Contact</a></nav>
</header>
"""


def foot(up, email=STUDIO_EMAIL):
    return f"""<footer><div class="in">
  <span>&copy; 2026 XeroSoft Labs</span>
  <a href="{up}privacy/">Privacy</a>
  <a href="mailto:{email}">Contact</a>
  <a class="sp" href="{up}#games">Games</a>
</div></footer>
</body>
</html>
"""


def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>\n'


def app_email(app):
    return app.get("email", EMAIL)


def status_tag(app):
    return '<span class="chip live">On Google Play</span>' if app["play_url"] else '<span class="chip soon">Coming soon</span>'


def game_card(app, up):
    a = f"{up}assets/apps/{app['slug']}/"
    return f"""      <a class="item" href="{up}apps/{app['slug']}/"><img src="{a}icon.png" alt="{E(app['short_name'])} icon" width="64" height="64" loading="lazy">
        <div class="t"><div class="n">{E(app['name'])}{status_tag(app)}</div><div class="m">{E(app['tagline'])}</div></div>
        <div class="g"><span class="ms">{app['genre_icon']}</span>{E(app['genre'])}</div><span class="ms">chevron_right</span></a>
"""


def write(path, text):
    full = os.path.join(ROOT, path.lstrip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(text)


def home():
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "XeroSoft Labs", "url": BASE + "/",
           "logo": BASE + "/assets/mark.png", "email": STUDIO_EMAIL, "sameAs": [PLAY_DEV]}
    t = head("XeroSoft Labs: mobile games for Android", "XeroSoft Labs is an independent studio making action, puzzle and board games for Android. Bus Croud and Ludo Royale are out now on Google Play.", "/", extra=ld(org))
    t += f"""<main>
  <section class="hero">
    <h1>Playful games for every pocket.</h1>
    <p>XeroSoft Labs is an independent studio making action, puzzle and board games for Android. Bus Croud and Ludo Royale are out now on Google Play.</p>
    <div class="actions"><a class="btn filled" href="#games">Our games</a><a class="btn outlined" href="{E(PLAY_DEV)}">See us on Google Play</a></div>
  </section>
  <section class="sec" id="games">
    <h2>Games</h2>
    <div class="list">
{''.join(game_card(a, '') for a in APPS)}    </div>
  </section>
  <section class="about" id="about">
    <h2>About the studio</h2>
    <div>
      <p>We're a small team that prototypes fast, tests with real players and only ships what feels fun.</p>
      <p>We keep things fair: plain-language privacy policies for every game, and no tricks.</p>
      <p id="contact">Business, press or support: <a href="mailto:{STUDIO_EMAIL}">{STUDIO_EMAIL}</a></p>
    </div>
  </section>
</main>
"""
    write("/", t + foot(""))


def app_page(app):
    s = app["slug"]
    path = f"/apps/{s}/"
    up = "../../"
    a = f"{up}assets/apps/{s}/"
    soft = {"@context": "https://schema.org", "@type": "MobileApplication", "name": app["name"], "operatingSystem": "ANDROID",
            "applicationCategory": "GameApplication", "genre": app["genre"], "description": " ".join(app["description"]),
            "image": f"{BASE}/assets/apps/{s}/feature.jpg", "url": BASE + path,
            "author": {"@type": "Organization", "name": "XeroSoft Labs", "url": BASE + "/"}}
    if app["play_url"]:
        soft["installUrl"] = app["play_url"]
        soft["offers"] = {"@type": "Offer", "price": "0", "priceCurrency": "USD"}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "XeroSoft Labs", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Games", "item": BASE + "/#games"},
        {"@type": "ListItem", "position": 3, "name": app["short_name"], "item": BASE + path}]}
    desc = f"{app['short_name']} by XeroSoft Labs: {app['tagline']} {'Free on Google Play.' if app['play_url'] else 'Coming soon to Android.'}"
    t = head(f"{app['name']} | XeroSoft Labs", desc, path, f"/assets/apps/{s}/feature.jpg",
             extra=f'<meta name="keywords" content="{E(app["keywords"])}">\n' + ld(soft) + ld(crumbs))
    play = (f'<a class="btn filled block" href="{app["play_url"]}"><span class="ms">shop</span>Get it on Google Play</a>' if app["play_url"]
            else '<span class="btn tonal block static"><span class="ms">schedule</span>Coming soon to Google Play</span>')
    site = next((l for l in app["links"] if l[1] == "Official website"), None)
    site_btn = f'<a class="btn outlined block" href="{site[2]}"><span class="ms">language</span>Official website</a>' if site else ""
    size = 'width="1120" height="630"' if app.get("wide") else 'width="270" height="480"'
    shots = "".join(f'<img src="{a}shot{i}.webp" alt="{E(app["short_name"])} screenshot {i}" {size} loading="lazy">' for i in range(1, app["shots"] + 1))
    feats = "".join(f'<li><span class="ms">check_circle</span><span><b>{E(h)}.</b> {E(p)}</span></li>' for ic, h, p in app["features"])
    socials = [l for l in app["links"] if l[1] != "Official website"]
    links = "".join(f'<a href="{u}" rel="noopener"><span class="ms">{ic}</span>{E(n)}<span class="ms end">open_in_new</span></a>' for ic, n, u in socials)
    icons = {"privacy": "policy", "delete-data": "delete", "terms": "gavel"}
    legal = "".join(f'<a href="{doc_url(app, k, up)}"><span class="ms">{icons[k]}</span>{DOCS[k][0]}<span class="ms end">chevron_right</span></a>' for k in doc_pages(app))
    if app.get("policy_url"):
        legal = f'<a href="{app["policy_url"]}"><span class="ms">{icons["privacy"]}</span>{DOCS["privacy"][0]}<span class="ms end">open_in_new</span></a>' + legal
    price = f"\n        <dt>Price</dt><dd>{E(app['price'])}</dd>" if app.get("price") else ""
    t += f"""<main>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{up}">XeroSoft Labs</a><span class="ms">chevron_right</span><a href="{up}#games">Games</a><span class="ms">chevron_right</span><span>{E(app['short_name'])}</span></nav>
  <div class="layout">
    <div class="content">
      <div class="head"><img src="{a}icon.png" alt="{E(app['short_name'])} icon" width="96" height="96">
        <div><h1>{E(app['name'])}</h1><div class="dev">XeroSoft Labs</div></div></div>
      <img class="feature" src="{a}feature.webp" alt="{E(app['name'])}" width="1024" height="500">
      <h2>Screenshots</h2><div class="shots{' wide' if app.get('wide') else ''}">{shots}</div>
      <h2>About this game</h2>{''.join(f'<p>{E(p)}</p>' for p in app['description'])}
      <h2>What you can do</h2><ul class="checks">{feats}</ul>
    </div>
    <aside class="side">
      <div class="panel">{play}{site_btn}</div>
      <div class="panel"><h3>Details</h3><dl class="facts">
        <dt>Status</dt><dd>{'On Google Play' if app['play_url'] else 'Coming soon'}</dd>{price}
        <dt>Genre</dt><dd>{E(app['genre'])}</dd>
        <dt>Type</dt><dd>{E(app['subgenre'])}</dd>
        <dt>Platform</dt><dd>Android</dd>
        <dt>Developer</dt><dd>XeroSoft Labs</dd></dl></div>
      {f'<div class="panel links"><h3>Follow</h3>{links}</div>' if links else ''}
      <div class="panel links"><h3>Privacy and support</h3>{legal}<a href="mailto:{app_email(app)}?subject={E(app['short_name'])}"><span class="ms">mail</span>Email support<span class="ms end">chevron_right</span></a></div>
    </aside>
  </div>
</main>
"""
    write(path, t + foot(up, app_email(app)))
    legal_pages(app)


DOCS = {  # page slug -> (title, data key)
    "privacy": ("Privacy policy", "sections"),
    "delete-data": ("Delete your data", "deletion"),
    "terms": ("Terms of service", "terms"),
}


def doc_pages(app):
    """The app's legal pages that have content, in order."""
    return [k for k, (_, key) in DOCS.items() if app["privacy"] and app["privacy"].get(key)]


def doc_url(app, page, up=""):
    """Where an app's legal page lives: on the app's own website when it has one, else here."""
    return f"{app['home']}/{page}/" if app.get("home") else f"{up}apps/{app['slug']}/{page}/"


def doc_intro(app, page):
    n = E(app["name"])
    if page == "privacy":
        return f"<p><b>{n}</b> (\"the game\") is made by <b>XeroSoft Labs</b>. This policy explains what happens to your information when you play.</p>"
    if page == "delete-data" and app.get("deletion_intro"):
        return f"<p><b>{n}</b> {app['deletion_intro']}</p>"
    if page == "delete-data":
        return (f"<p><b>{n}</b> has no accounts of its own, and XeroSoft Labs keeps no player data on its servers. The data the game uses is stored "
                "on your device or by Google (AdMob ads and optional Google Play Games sign-in). Here is how to delete each kind.</p>")
    return ""


def doc_body(app, page):
    key = DOCS[page][1]
    body = "".join(f"<h2>{E(h)}</h2>{x.replace('{EMAIL}', app_email(app))}" for h, x in app["privacy"][key])
    if page == "delete-data":
        body += '<p>Full details: <a href="../privacy/">privacy policy</a>.</p>'
    return body + f'<h2>Contact</h2><p>Questions: <a href="mailto:{app_email(app)}">{app_email(app)}</a></p>'


def redirect_page(title, url):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{E(title)}</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
<meta name="robots" content="noindex">
</head>
<body><p>This page has moved to <a href="{url}">{url}</a>.</p></body>
</html>
"""


def xs_doc_page(app, page):
    s = app["slug"]
    path = f"/apps/{s}/{page}/"
    up = "../../../"
    title = DOCS[page][0]
    t = head(f"{title}: {app['short_name']} | XeroSoft Labs", f"{title} for {app['short_name']} by XeroSoft Labs.", path)
    t += f"""<main>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{up}">XeroSoft Labs</a><span class="ms">chevron_right</span><a href="../">{E(app['short_name'])}</a><span class="ms">chevron_right</span><span>{E(title)}</span></nav>
  <article class="doc">
    <h1>{E(title)}</h1>
    <p class="updated">{E(app['name'])} by XeroSoft Labs &middot; Last updated: {app.get('updated_text', UPDATED_TEXT)}</p>
    {doc_intro(app, page)}
    {doc_body(app, page)}
  </article>
</main>
"""
    write(path, t + foot(up, app_email(app)))


def home_doc_page(app, page):
    """A legal page on the app's own website, in that site's style (assets/site.css, logo, footer)."""
    title = DOCS[page][0]
    url = doc_url(app, page)
    links = " &middot; ".join(f'<a href="../{k}/">{E(DOCS[k][0])}</a>' for k in doc_pages(app))
    t = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="canonical" href="{url}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}: {E(app['short_name'])}</title>
<meta name="description" content="{E(title)} for {E(app['name'])} by XeroSoft Labs.">
<link rel="icon" href="../assets/favicon.png">
<link rel="stylesheet" href="../assets/site.css">
</head>
<body>
<main class="doc">
  <a class="back" href="../"><img src="../assets/logo.png" alt="{E(app['short_name'])}"></a>
  <h1>{E(title)}</h1>
  <p class="updated">{E(app['name'])} by XeroSoft Labs &middot; Last updated: {app.get('updated_text', UPDATED_TEXT)}</p>
  {doc_intro(app, page)}
  {doc_body(app, page)}
</main>
<footer><p>&copy; 2026 <a href="{BASE}/">XeroSoft Labs</a> &middot; <a href="../">{E(app['short_name'])}</a> &middot; {links} &middot; <a href="mailto:{EMAIL}">Contact</a></p></footer>
</body>
</html>
"""
    full = os.path.join(ROOT, app["home_repo"], page, "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(t)


def home_sitemap(app):
    urls = ["/"] + [f"/{k}/" for k in doc_pages(app)]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{app['home']}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, app["home_repo"], "sitemap.xml"), "w").write(sm)


def legal_pages(app):
    for page in doc_pages(app):
        if app.get("home") and page in app.get("both", []):
            xs_doc_page(app, page)
            home_doc_page(app, page)
        elif app.get("home"):
            write(f"/apps/{app['slug']}/{page}/", redirect_page(f"{DOCS[page][0]}: {app['short_name']}", doc_url(app, page)))
            home_doc_page(app, page)
        else:
            xs_doc_page(app, page)
    if app.get("home") and app["privacy"]:
        home_sitemap(app)


def studio_privacy():
    up = "../"
    rows = "".join(f'<a class="item" href="{a.get("policy_url") or doc_url(a, "privacy", up)}"><img src="{up}assets/apps/{a["slug"]}/icon.png" alt="" width="64" height="64"><div class="t"><div class="n">{E(a["name"])}</div><div class="m">Privacy policy</div></div><span class="ms">chevron_right</span></a>'
                   for a in APPS if a["privacy"] or a.get("policy_url"))
    t = head("Privacy | XeroSoft Labs", "Privacy policies for XeroSoft Labs games and this website.", "/privacy/")
    t += f"""<main>
  <article class="doc">
    <h1>Privacy</h1>
    <p class="updated">Last updated: {SITE_UPDATED_TEXT}</p>
    <p>Each XeroSoft Labs game has its own privacy policy, because each game handles data differently. A game's policy is also linked from its Google Play store listing.</p>
    <h2>Game privacy policies</h2>
    <div class="list">{rows}</div>
    <h2>This website</h2>
    <p>This website has no accounts, forms, cookies, ads or analytics. It is hosted on GitHub Pages; GitHub may keep standard server logs, such as IP addresses, to run and secure the service, as described in the GitHub Privacy Statement.</p>
    <h2>Contact</h2>
    <p>Questions about privacy: <a href="mailto:{STUDIO_EMAIL}">{STUDIO_EMAIL}</a></p>
  </article>
</main>
"""
    write("/privacy/", t + foot(up))


def extras():
    urls = ["/", "/privacy/"] + [f"/apps/{a['slug']}/" for a in APPS] + [f"/apps/{a['slug']}/{k}/" for a in APPS for k in doc_pages(a) if not a.get("home") or k in a.get("both", [])]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    t = head("Page not found | XeroSoft Labs", "This page doesn't exist.", "/404.html")
    t = t.replace('href="./"', 'href="/"').replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/').replace('href="#', 'href="/#')
    t += """<main><article class="doc"><h1>Page not found</h1><p>That page doesn't exist. Try the games instead.</p>
<a class="btn filled" href="/#games">Our games</a></article></main>
"""
    f = foot("/").replace('href="/#', 'href="/#')
    open(os.path.join(ROOT, "404.html"), "w").write(t + f)


if __name__ == "__main__":
    home()
    for app in APPS:
        app_page(app)
    studio_privacy()
    extras()
    print("built", len(APPS), "apps")
