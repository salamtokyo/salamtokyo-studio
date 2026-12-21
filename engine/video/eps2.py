"""Episode data for story2.py (story format)."""
JPF = "'Noto Sans CJK JP','Noto Sans JP',sans-serif"
CH = ('Pray on time and eat halal, every day in Tokyo.', "Prie à l'heure et mange halal, chaque jour à Tokyo.", 'صلِّ في وقتك وكُل حلالاً كل يوم في طوكيو.')
ESUB_STD = [(0.0, "Want the guide? Comment HALAL.", "Tu veux le guide ? Commente HALAL.", "تريد الدليل؟ اكتب HALAL."),
            (2.8, "I'll send you the free Halal Card.", "Je t'envoie la Halal Card offerte.", "سأرسل لك بطاقة الحلال مجاناً."),
            (5.15, "Show it to the staff: they'll tell you if your dish has pork or alcohol.", "Montre-la au personnel : il te dit si ton plat contient du porc ou de l'alcool.", "أرِها للعاملين: سيخبرونك إن كان طبقك يحتوي على خنزير أو كحول."),
            (9.8, "And you get 10% off the guide.", "Et tu as -10 % sur le guide.", "وتحصل على خصم 10% على الدليل.")]
GROUND = '<rect x="0" y="470" width="1620" height="490" fill="#D9D2C6"/><rect x="0" y="470" width="1620" height="10" fill="#C2B49C"/>'
YH = (150, 420); AH = (400, 420)   # fx anchor points above the heads


def bld(x0, w, c):
    return f'<rect x="{x0}" y="120" width="{w}" height="360" fill="{c}"/>' + "".join(f'<rect x="{x0+14+k*32}" y="{150+r*62}" width="20" height="32" rx="2" fill="#E8EEF2"/>' for k in range(max(1, (w - 20) // 32)) for r in range(5))


def shop(T, x, w, col, sign, sub=""):
    return (f'<rect x="{x}" y="150" width="{w}" height="330" fill="#EFE6D6"/><rect x="{x}" y="150" width="{w}" height="58" fill="{col}"/>'
            + T(x + w / 2, 188, sign, 22, "#FFF", 800, "Nunito") + f'<rect x="{x+14}" y="230" width="{w-28}" height="250" fill="#CFE3EC"/>'
            + (T(x + w / 2, 262, sub, 15, "#1F2A24", 800, "Nunito") if sub else ''))


def crates(x, y):
    return "".join(f'<rect x="{x+k*40}" y="{y}" width="36" height="30" rx="3" fill="#B98A5A"/><circle cx="{x+k*40+10}" cy="{y+4}" r="7" fill="{c}"/><circle cx="{x+k*40+24}" cy="{y+4}" r="7" fill="{c}"/>'
                   for k, c in enumerate(["#E8574A", "#F2C14E", "#9BC995", "#E8913A"]))


# ---------------------------------------------------------------- EP21 (Day 6, Shin-Okubo / Islam Yokocho)
def scene21(T, kenji, obaachan, tanaka):
    station = ('<rect x="0" y="0" width="540" height="960" fill="#DCEEF5"/>' + bld(0, 180, "#D8C8B4") + bld(360, 180, "#DDD0BE")
               + '<rect x="180" y="150" width="180" height="330" fill="#C9D6DF"/><rect x="180" y="150" width="180" height="56" fill="#3E8E5E"/>'
               + T(270, 186, "新大久保駅", 24, "#FFF", 900) + T(270, 232, "SHIN-OKUBO STA.", 14, "#1F2A24", 800, "Nunito")
               + '<rect x="196" y="250" width="148" height="230" fill="#9FB4C2"/><rect x="268" y="250" width="4" height="230" fill="#E8EEF2"/>'
               + '<circle cx="470" cy="70" r="32" fill="#FFF4C2"/>')
    street = ('<rect x="540" y="0" width="540" height="960" fill="#DCEEF5"/><rect x="540" y="70" width="540" height="56" fill="#2F6B4F"/>'
              + T(810, 108, "イスラム横丁 · ISLAM YOKOCHO", 22, "#FFF", 900)
              + shop(T, 540, 150, "#2F6B4F", "HALAL", "groceries") + shop(T, 690, 130, "#E8913A", "BIRYANI") + shop(T, 820, 130, "#C8372D", "KEBAB")
              + crates(552, 440)
              + '<rect x="950" y="150" width="130" height="330" fill="#FAF7F0"/>' + T(1015, 186, "MASJID", 18, "#2F6B4F", 900, "Nunito")
              + '<path d="M985 480 v-120 a30 30 0 0 1 60 0 v120 z" fill="#2F6B4F"/><path d="M1015 205 a14 14 0 1 0 9 24 a10 10 0 1 1 -9 -24z" fill="#2F6B4F"/>'
              + '<rect x="840" y="300" width="70" height="44" rx="4" fill="#FFF"/>' + T(875, 318, "現金のみ", 12, "#C8372D", 900) + T(875, 336, "CASH ONLY", 10, "#1F2A24", 900, "Nunito"))
    return f'<g id="street">{station}{street}{GROUND}</g>'


EP21 = dict(
    name='ep21s_v1', voice='/home/claude/gem/ep21n', scene=scene21, bg="#DCEEF5", get=12.0, hc=(2.8, 9.8), esub=ESUB_STD, ch=CH,
    cover=("Day 6 in Tokyo…", "HALAL STREET?", "one stop from Shinjuku", "Shin-Okubo"),
    txt=[("Yusuf", "Day 6. I want real halal food today… and someone online said that's impossible in Tokyo.", "Jour 6. Je veux de la vraie nourriture halal aujourd'hui… et quelqu'un sur internet a dit que c'est impossible à Tokyo.", "اليوم السادس. أريد طعاماً حلالاً حقيقياً اليوم… وقال أحدهم على الإنترنت إن هذا مستحيل في طوكيو."),
         ("Amira", "Wait. Let me see what the guide says.", "Attends. Je regarde ce que dit le guide.", "انتظر. دعني أرى ماذا يقول الدليل."),
         ("Yusuf", "A whole street of halal? Come on, that only exists back home.", "Une rue entière de halal ? Arrête, ça n'existe qu'au pays.", "شارع كامل من الحلال؟ هيا، هذا موجود فقط في بلدنا."),
         ("Amira", "Shin-Okubo, one stop from Shinjuku. Islam Yokocho: halal groceries, biryani, kebab. And bring cash.", "Shin-Okubo, à un arrêt de Shinjuku. Islam Yokocho : épiceries halal, biryani, kebab. Et prends du liquide.", "شين-أوكوبو، محطة واحدة من شينجوكو. «إسلام يوكوتشو»: بقالات حلال، برياني، كباب. وأحضر نقوداً."),
         ("Yusuf", "Wait… halal groceries, biryani, kebab… and even a small mosque, right in the street?! Okay, I'll pay by card!", "Attends… des épiceries halal, du biryani, du kebab… et même une petite mosquée, en pleine rue ?! OK, je paie par carte !", "انتظري… بقالات حلال، برياني، كباب… وحتى مسجد صغير في الشارع؟! حسناً، سأدفع بالبطاقة!"),
         ("Amira", "Told you. Cash.", "Je te l'avais dit. Du liquide.", "قلت لك. نقداً."),
         ("Yusuf", "Alhamdulillah… okay, the guide was right. But tomorrow is Friday… where do we pray Jumu'ah? Tokyo Camii is so far!", "Alhamdoulillah… OK, le guide avait raison. Mais demain c'est vendredi… on prie la Jumu'ah où ? Tokyo Camii est si loin !", "الحمد لله… حسناً، الدليل كان محقاً. لكن غداً الجمعة… أين نصلي الجمعة؟ مسجد طوكيو بعيد جداً!"),
         ("Amira", "Don't worry. We'll check the guide. We always have it with us.", "T'inquiète. On regardera dans le guide. On l'a toujours avec nous.", "لا تقلق. سنرجع إلى الدليل. إنه معنا دائماً.")],
    split={3: [(0, "Shin-Okubo, one stop from Shinjuku.", "Shin-Okubo, à un arrêt de Shinjuku.", "شين-أوكوبو، محطة واحدة من شينجوكو."),
               (3.25, "Islam Yokocho: halal groceries, biryani, kebab. And bring cash.", "Islam Yokocho : épiceries halal, biryani, kebab. Et prends du liquide.", "«إسلام يوكوتشو»: بقالات حلال، برياني، كباب. وأحضر نقوداً.")],
           4: [(0, "Wait… and even a small mosque, right in the street?!", "Attends… et même une petite mosquée, en pleine rue ?!", "انتظري… وحتى مسجد صغير في الشارع؟!"),
               (3.35, "Okay, I'll pay by card!", "OK, je paie par carte !", "حسناً، سأدفع بالبطاقة!")],
           6: [(0, "Alhamdulillah… okay, the guide was right.", "Alhamdoulillah… OK, le guide avait raison.", "الحمد لله… حسناً، الدليل كان محقاً."),
               (3.3, "But tomorrow is Friday… where do we pray Jumu'ah? Tokyo Camii is so far!", "Mais demain c'est vendredi… on prie la Jumu'ah où ? Tokyo Camii est si loin !", "لكن غداً الجمعة… أين نصلي الجمعة؟ مسجد طوكيو بعيد جداً!")]},
    ypose=['worried', 'idle', 'shrug', 'confused', 'shock', 'worried', 'eat', 'happy'],
    yface=['worried', 'worried', 'confused', 'confused', 'shock', 'worried', 'happy', 'happy'],
    apose=['idle', 'read', 'read', 'readpt', 'idle', 'read', 'idle', 'happy'],
    aface=['happy', 'happy', 'stern', 'aha', 'happy', 'smug', 'happy', 'smug'],
    jp=[("SHOPKEEPER", "すみません、現金のみなんです。", "Sumimasen, genkin nomi nan desu.", "Sorry, it's cash only.")],
    pans=lambda L, W: [L[4] - 0.35],
    pages=[dict(chap="4 · EATING HALAL", title="Shin-Okubo", body="One stop from Shinjuku: Islam Yokocho. [[Halal groceries, biryani, kebab.]] Bring cash.", chips=["新大久保", "halal street", "cash"])],
    page_win=lambda L: [(L[3] - 0.15, L[4] - 0.2)],
    fx=lambda L: [["💢", L[0] + 6.5, L[1], *YH], ["❗", L[4] + 0.2, L[4] + 1.6, *YH, 50], ["💧", L[5] - 0.2, L[5] + 2.0, *YH],
                  ["✨", L[3] + 0.4, L[3] + 2.0, *AH], ["💕", L[6], L[6] + 3.2, *YH], ["😉", L[7] + 0.3, L[7] + 2.6, *AH, 34]],
    yitem='<g transform="translate(150 222) rotate(-8)"><rect width="40" height="26" rx="4" fill="#2F5D8A"/><rect x="4" y="6" width="32" height="5" fill="#F2C94C"/></g>',
    yitem_t=lambda L: [L[4] + 3.2, L[6]],
    amb=lambda L, END: [(0, L[4] - 0.3, "street_day"), (L[4] - 0.3, END + 0.2, "shopping_street")])

EPS = {'21': EP21}


# ---------------------------------------------------------------- EP22 (Day 7, Friday, Masjid Otsuka) — 3D world
EP22 = dict(
    name='ep22s_v1', voice='/home/claude/gem/ep22n', scene=lambda *a: '', bg="#DCEEF5", get=12.0, hc=(2.8, 9.8), esub=ESUB_STD, ch=CH,
    world=dict(url="/three/world.html?mode=day&mosque=1&backdrop=1&lanterns=0&dpr=2",
               shots=lambda L, W: [[0, [0, 1.4, 8.4, 0, 1.9, -10, 4.8], [0, 1.4, 5.0, 0, 1.9, -10, 4.8]],
                                   [round(L[4] - 0.1, 2), [-2.9, 1.15, -11.0, 4.0, 2.3, -25.5, 13], [-2.5, 1.15, -12.4, 4.0, 2.2, -25.5, 12]]]),
    cover=("Day 7 in Tokyo…", "JUMU'AH WHERE?", "not only Tokyo Camii", "Otsuka"),
    txt=[("Yusuf", "Day 7, it's Friday! Jumu'ah… but Tokyo Camii is so far. And someone online said it's the only mosque in Tokyo.", "Jour 7, c'est vendredi ! La Jumu'ah… mais Tokyo Camii est si loin. Et quelqu'un sur internet a dit que c'est la seule mosquée de Tokyo.", "اليوم السابع، إنها الجمعة! لكن مسجد طوكيو بعيد جداً. وقال أحدهم على الإنترنت إنه المسجد الوحيد في طوكيو."),
         ("Amira", "Wait. Let me see what the guide says.", "Attends. Je regarde ce que dit le guide.", "انتظر. دعني أرى ماذا يقول الدليل."),
         ("Yusuf", "Come on. If there were more mosques, I'd know.", "Arrête. S'il y avait d'autres mosquées, je le saurais.", "هيا. لو كانت هناك مساجد أخرى لعرفت."),
         ("Amira", "Masjid Otsuka, near Ikebukuro. About five minutes from Otsuka station. There's a space for sisters, and a place for wudu.", "Masjid Otsuka, près d'Ikebukuro. À environ cinq minutes de la gare d'Otsuka. Il y a un espace pour les sœurs, et un coin pour les ablutions.", "مسجد أوتسوكا قرب إيكيبوكورو. حوالي خمس دقائق من محطة أوتسوكا. فيه مكان للأخوات ومكان للوضوء."),
         ("Yusuf", "Wa alaikum assalam! A Japanese brother?!", "Wa alaykoum salam ! Un frère japonais ?!", "وعليكم السلام! أخ ياباني؟!"),
         ("Amira", "You see? On a Friday in Tokyo, you're never alone.", "Tu vois ? Un vendredi à Tokyo, on n'est jamais seul.", "أرأيت؟ يوم الجمعة في طوكيو لست وحيداً أبداً."),
         ("Yusuf", "Alhamdulillah… okay, the guide was right again. But my phone… no more data! How do we get back to the hotel?!", "Alhamdoulillah… OK, le guide avait encore raison. Mais mon téléphone… plus de data ! On rentre comment à l'hôtel ?!", "الحمد لله… حسناً، الدليل كان محقاً مرة أخرى. لكن هاتفي… انتهت البيانات! كيف نعود إلى الفندق؟!"),
         ("Amira", "Don't worry. We'll check the guide. We always have it with us.", "T'inquiète. On regardera dans le guide. On l'a toujours avec nous.", "لا تقلق. سنرجع إلى الدليل. إنه معنا دائماً.")],
    split={3: [(0, "Masjid Otsuka, near Ikebukuro. About five minutes from Otsuka station.", "Masjid Otsuka, près d'Ikebukuro. À environ cinq minutes de la gare d'Otsuka.", "مسجد أوتسوكا قرب إيكيبوكورو. حوالي خمس دقائق من محطة أوتسوكا."),
               (4.75, "There's a space for sisters, and a place for wudu.", "Il y a un espace pour les sœurs, et un coin pour les ablutions.", "فيه مكان للأخوات ومكان للوضوء.")],
           6: [(0, "Alhamdulillah… okay, the guide was right again.", "Alhamdoulillah… OK, le guide avait encore raison.", "الحمد لله… حسناً، الدليل كان محقاً مرة أخرى."),
               (3.45, "But my phone… no more data! How do we get back to the hotel?!", "Mais mon téléphone… plus de data ! On rentre comment à l'hôtel ?!", "لكن هاتفي… انتهت البيانات! كيف نعود إلى الفندق؟!")]},
    ypose=['worried', 'idle', 'shrug', 'confused', 'shock', 'happy', 'worried', 'happy'],
    yface=['worried', 'worried', 'confused', 'confused', 'shock', 'happy', 'shock', 'happy'],
    apose=['idle', 'read', 'read', 'readpt', 'happy', 'happy', 'idle', 'happy'],
    aface=['happy', 'happy', 'stern', 'aha', 'happy', 'smug', 'happy', 'smug'],
    jp=[("BROTHER AT THE DOOR", "アッサラーム・アライクム。ようこそ、どうぞ。", "Assalāmu alaikum. Yōkoso, dōzo.", "Peace be upon you. Welcome, come in.")],
    pans=lambda L, W: [],
    pages=[dict(chap="3 · PRAYING IN TOKYO", title="Not only Tokyo Camii", body="Otsuka, Asakusa, Okachimachi, Shin-Okubo… [[Masjid Otsuka: about 5 min from Otsuka station.]]", chips=["sisters' space", "wudu"])],
    page_win=lambda L: [(L[3] - 0.15, L[4] - 0.35)],
    fx=lambda L: [["❗", L[0] + 3.0, L[0] + 4.4, *YH, 46], ["💧", L[2], L[3], *YH], ["✨", L[3] + 0.4, L[3] + 2.0, *AH], ["❗", L[4] + 3.4, L[4] + 4.8, *YH, 50],
                  ["💕", L[6], L[6] + 2.6, *YH], ["💧", L[6] + 3.6, L[7], *YH], ["😉", L[7] + 0.3, L[7] + 2.6, *AH, 34]],
    yitem='<g transform="translate(150 222) rotate(-8)"><rect width="26" height="44" rx="5" fill="#1F2A24"/><rect x="3" y="5" width="20" height="32" rx="2" fill="#9FD8B8"/></g>',
    yitem_t=lambda L: [L[6] + 3.3, L[7] + 3.4],
    amb=lambda L, END: [(0, L[4] - 0.3, "street_day"), (L[4] - 0.3, END + 0.2, "street_day")])

EPS['22'] = EP22


# ---------------------------------------------------------------- EP23 (Day 8, shotengai, Halal Card + taiyaki) — 3D world, new "real life" format
EP23 = dict(
    name='ep23s_v1', voice='/home/claude/gem/ep23n', scene=lambda *a: '', bg="#F3E7D3", get=12.0, hc=(2.8, 9.8), esub=ESUB_STD, ch=CH,
    guide_cover=False,
    world=dict(url="/three/world.html?mode=day&arcade=1&backdrop=1&station=%E5%95%86%E5%BA%97%E8%A1%97&station_en=SHOTENGAI&dpr=2",
               shots=lambda L, W: [[0, [0.2, 1.5, -1.2, 1.05, 1.45, -5.2, 3.6], [0.3, 1.5, -1.8, 1.05, 1.45, -5.2, 3.0]],
                                   [round(L[0] + W[0][1][0] - 0.05, 2), [0.9, 1.5, 0.4, -1.1, 1.3, -4.0, 4.6], [0.8, 1.5, -0.2, -1.1, 1.3, -4.0, 4.0]],
                                   [round(L[0] + W[0][1][0] + W[0][1][1] + 0.15, 2), [0, 1.4, 8.4, 0.2, 1.8, -10, 4.6], [0.1, 1.4, 4.8, 0.2, 1.8, -10, 4.4]],
                                   [round(L[3] - 0.1, 2), [-0.7, 1.45, 3.8, 0.7, 1.2, -1.5, 4.7], [-0.55, 1.45, 3.4, 0.7, 1.2, -1.5, 4.3]],
                                   [round(L[4] - 0.1, 2), [-0.45, 1.3, 2.0, 0.6, 1.25, -2.2, 4.2], [-0.35, 1.3, 1.7, 0.63, 1.25, -2.2, 4.0]],
                                   [round(L[5] - 0.1, 2), [-0.7, 1.45, 3.8, 0.7, 1.2, -1.5, 4.7], [-0.6, 1.45, 3.5, 0.7, 1.2, -1.5, 4.4]],
                                   [round(L[6] - 0.1, 2), [-0.4, 1.3, 1.8, 0.63, 1.25, -2.2, 4.0], [-0.3, 1.3, 1.5, 0.66, 1.25, -2.2, 3.8]]]),
    hide=lambda L: [[0, round(L[0] + 6.45, 2)], [round(L[3] - 0.35, 2), round(L[4] - 0.2, 2)], [round(L[5] - 0.35, 2), round(L[6] - 0.2, 2)]],
    act=lambda L: {'amira_give': [[L[3] - 0.4, L[3] + 1.5]], 'amira_idle': [[L[3] + 1.5, L[4]]], 'yusuf_look': [[L[3] - 0.4, L[4]]],
                   'yusuf_reach': [[L[5] - 0.4, L[5] + 1.3]], 'yusuf_take': [[L[5] + 1.3, L[6]]]},
    vstate=lambda L: [[L[3] + 1.5, L[4], 'read'], [L[5] - 0.4, L[5] + 1.6, 'give']],
    cover=("Day 8 in Tokyo…", "CAN I EAT THAT?", "the Halal Card trick", "Shotengai"),
    txt=[("Yusuf", "Day 8. Everyone here is eating everything… and I don't even know what I can eat.", "Jour 8. Ici tout le monde mange de tout… et moi je ne sais même pas ce que je peux manger.", "اليوم الثامن. الجميع هنا يأكلون كل شيء… وأنا لا أعرف حتى ماذا يمكنني أن آكل."),
         ("Amira", "Wait. I've got our Halal Card.", "Attends. J'ai notre Halal Card.", "انتظر. معي بطاقة الحلال."),
         ("Yusuf", "A card? Come on. Nobody's going to read that.", "Une carte ? Arrête. Personne ne va lire ça.", "بطاقة؟ هيا. لن يقرأها أحد."),
         ("Seller", "Oh, a Halal Card! The taiyaki has no pork and no alcohol.", "Ah, une Halal Card ! Les taiyaki n'ont ni porc ni alcool.", "آه، بطاقة حلال! التاياكي بلا لحم خنزير ولا كحول."),
         ("Yusuf", "He actually read it!", "Il l'a vraiment lue !", "لقد قرأها فعلاً!"),
         ("Seller", "Here you go. They're hot!", "Voilà. Attention, c'est chaud !", "تفضلوا. إنها ساخنة!"),
         ("Yusuf", "Bismillah… mmm! It's so good!", "Bismillah… mmm ! C'est trop bon !", "بسم الله… ممم! لذيذ جداً!"),
         ("Amira", "See? Now we enjoy Tokyo like everyone else.", "Tu vois ? Maintenant, on profite de Tokyo comme tout le monde.", "أرأيت؟ الآن نستمتع بطوكيو مثل الجميع.")],
    split={},
    ypose=['worried', 'shrug', 'confused', 'shock', 'cheer', 'happy', 'eat', 'happy'],
    yface=['worried', 'worried', 'confused', 'shock', 'happy', 'happy', 'happy', 'happy'],
    apose=['idle', 'point', 'idle', 'happy', 'happy', 'idle', 'happy', 'happy'],
    aface=['happy', 'smug', 'stern', 'happy', 'happy', 'happy', 'happy', 'smug'],
    jp=[("WOMAN AT THE MENCHI-KATSU STAND", "うまっ！このメンチカツ、最高！", "Uma! Kono menchikatsu, saikō!", "So good! This menchi-katsu is the best!"),
        ("MAN AT THE YAKITORI STAND", "焼き鳥、もう一本ください！", "Yakitori, mō ippon kudasai!", "One more yakitori, please!"),
        ("TAIYAKI SELLER", "あ、ハラールカードですね。たい焼きなら、豚肉もお酒も入っていませんよ。", "A, harāru kādo desu ne. Taiyaki nara, butaniku mo osake mo haitte imasen yo.", "Oh, a Halal Card! The taiyaki has no pork and no alcohol."),
        ("YUSUF", "たい焼き、ふたつください！", "Taiyaki, futatsu kudasai!", "Two taiyaki, please!"),
        ("TAIYAKI SELLER", "はい、どうぞ。熱いですよ！", "Hai, dōzo. Atsui desu yo!", "Here you go. They're hot!")],
    pans=lambda L, W: [], pages=[], page_win=lambda L: [],
    hc_mid=lambda L: [L[1] + 0.5, L[3] - 0.2],
    fx=lambda L: [["🤤", L[0] + 7.2, L[0] + 9.6, *YH, 46], ["❓", L[0] + 10.2, L[0] + 12.6, *YH], ["😏", L[1], L[1] + 2.4, *AH, 34],
                  ["❗", L[4] - 0.1, L[4] + 1.6, *YH, 50], ["😋", L[6] + 1.6, L[6] + 4.2, *YH, 44], ["✨", L[7] + 0.2, L[7] + 2.8, *AH]],
    yitem='<g transform="translate(150 222) rotate(-12)"><path d="M-22 -10 q12 -14 32 -3 l12 -9 v24 l-12 -9 q-20 12 -32 -3z" fill="#D99A3E" stroke="#2A2522" stroke-width="3"/><circle cx="-12" cy="-11" r="2.4" fill="#5A3A1A"/></g>',
    yitem_t=lambda L: [L[5] + 1.2, L[7] + 4.5],
    amb=lambda L, END: [(0, END + 0.2, "shopping_street")])

EPS['23'] = EP23


# ---------------------------------------------------------------- EP23 UI layer only (subtitles, JP bubbles, cover, card, ending) for the rigx compositor
EP23UI = dict(EP23)
EP23UI.update(name='ep23ui', bg='transparent', world=None, hide=lambda L: [[0, 999]], act=lambda L: {}, vstate=lambda L: [],
              fx=lambda L: [], hc_mid=lambda L: [L[1] + 0.6, L[3] - 0.5], yitem_t=lambda L: [999, 999])
EPS['23ui'] = EP23UI

EP23UI2 = dict(EP23UI)
EP23UI2.update(name='ep23ui2', voice='/home/claude/gem/ep23n2',
    jp=[("WOMAN AT THE MENCHI-KATSU STAND", "うまっ！このメンチカツ、最高！", "", "So good! This menchi-katsu is the best!"),
        ("MAN AT THE YAKITORI STAND", "焼き鳥、もう一本ください！", "", "One more yakitori, please!"),
        ("YAKITORI SELLER", "はーい！", "", "Coming right up!"),
        ("AMIRA", "どうぞ。", "", "Here you go."),
        ("TAIYAKI SELLER", "あ、ハラールカードですね。たい焼きなら、豚肉もお酒も入っていませんよ。", "", "Oh, a Halal Card! The taiyaki has no pork and no alcohol."),
        ("YUSUF", "たい焼き、ふたつください！", "", "Two taiyaki, please!"),
        ("TAIYAKI SELLER", "はい、どうぞ。熱いですよ！", "", "Here you go. They're hot!")])
EPS['23ui2'] = EP23UI2


# ---------------------------------------------------------------- EP24 · Day 9 · senbei & mirin (Phrase Card) — UI layer for the rigx compositor
EP24UI = dict(EP23UI2)
EP24UI.update(name='ep24ui', voice='/home/claude/gem/ep24n', card_img='phrasecard.png',
    cover=("Day 9 in Tokyo…", "FREE SAMPLES?", "the mirin trap", "Shotengai"),
    txt=[("Yusuf", "Day 9. Free samples everywhere… that grandma is handing out rice crackers. I want one!", "Jour 9. Des dégustations partout… cette mamie distribue des crackers de riz. J'en veux un !", "اليوم التاسع. تذوّق مجاني في كل مكان… تلك الجدة توزّع بسكويت الأرز. أريد واحداً!"),
         ("Amira", "Wait. Senbei are often glazed with soy sauce or mirin… and those can contain alcohol.", "Attends. Les senbei sont souvent glacés à la sauce soja ou au mirin… qui peuvent contenir de l'alcool.", "انتظر. السنبي غالباً ما يُدهن بصلصة الصويا أو الميرين… وقد يحتويان على الكحول."),
         ("Yusuf", "Alcohol? In a cracker? Come on.", "De l'alcool ? Dans un cracker ? Arrête.", "كحول؟ في بسكويت؟ هيا."),
         ("Grandma", "Oh, a phrase card! This salt senbei is just rice and salt. No alcohol, no mirin.", "Oh, une Phrase Card ! Ce senbei au sel, c'est juste du riz et du sel. Ni alcool, ni mirin.", "آه، بطاقة عبارات! سنبي الملح هذا أرز وملح فقط. لا كحول ولا ميرين."),
         ("Yusuf", "She actually checked!", "Elle a vraiment vérifié !", "لقد تحققت فعلاً!"),
         ("Grandma", "Here you go. Fresh off the grill!", "Voilà. Tout juste grillés !", "تفضلوا. طازجة من الشواية!"),
         ("Yusuf", "Bismillah… mmm! So crunchy!", "Bismillah… mmm ! Trop croustillant !", "بسم الله… ممم! مقرمش جداً!"),
         ("Amira", "See? Ask first… then enjoy, like everyone else.", "Tu vois ? On demande d'abord… puis on profite, comme tout le monde.", "أرأيت؟ نسأل أولاً… ثم نستمتع مثل الجميع.")],
    jp=[("WOMAN AT THE MENCHI-KATSU STAND", "うまっ！このメンチカツ、最高！", "", "So good! This menchi-katsu is the best!"),
        ("MAN AT THE YAKITORI STAND", "焼き鳥、もう一本ください！", "", "One more yakitori, please!"),
        ("YAKITORI SELLER", "はーい！", "", "Coming right up!"),
        ("AMIRA", "どうぞ。", "", "Here you go."),
        ("SENBEI GRANDMA", "あら、フレーズカードね。この塩せんべいなら、お米とお塩だけよ。お酒もみりんも入ってないわ。", "", "Oh, a phrase card! This salt senbei is just rice and salt. No alcohol, no mirin."),
        ("YUSUF", "しおせんべい、ふたつください！", "", "Two salt senbei, please!"),
        ("SENBEI GRANDMA", "はーい、どうぞ。焼きたてよ！", "", "Here you go. Fresh off the grill!")])
EPS['24ui'] = EP24UI
