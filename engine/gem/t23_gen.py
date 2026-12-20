import sys; sys.path.insert(0,'/home/claude/gem')
import tts as TT
w=sys.argv[1]; O="/home/claude/gem/t23/"
H="Read these lines as {}, natural and expressive, at a relaxed conversational pace, with a clear one-and-a-half-second pause between lines. Words in square brackets are acting directions: never read them aloud.\n\n"
if w=="y":
    L=["[walking, jealous, frustrated sigh] Day eight. Everyone here is eating everything... and I don't even know what I can eat.",
       "[skeptical, laughing] A card? Come on. Nobody's going to read that.",
       "[amazed] He actually read it!",
       "[happy, eager, in clear Japanese] たい焼き、ふたつください！",
       "[blowing on hot food, then delighted] بسم الله... mmm! It's so good!",
       "[excited, pointing] Tomorrow, I want ramen like those salarymen!"]
    TT.tts(H.format("a young man, a funny, stubborn traveler who doubts everything")+"\n\n".join(L),"Fenrir",O+"y.wav")
elif w=="a":
    L=["[calm, smiling, taking a card out of her bag] Wait. I've got our Halal Card.",
       "[warm, smiling] See? Now we enjoy Tokyo like everyone else.",
       "[warm, reassuring, smiling] Don't worry. We'll check the guide. We always have it with us."]
    TT.tts(H.format("a young woman, calm, kind and confident")+"\n\n".join(L),"Zephyr",O+"a.wav")
elif w=="v":
    TT.tts("商店街のたい焼き屋さんの、明るく親切な中年男性の声で、自然に読んでください。一行ずつ、間を一秒半あけてください。\n\nあ、ハラールカードですね。たい焼きなら、豚肉もお酒も入っていませんよ。\n\nはい、どうぞ。熱いですよ！","Puck",O+"v.wav")
elif w=="c1":
    TT.tts("商店街で食べ歩きをしている、楽しそうな若い女性の声で、自然に読んでください。\n\nうまっ！このメンチカツ、最高！","Leda",O+"c1.wav")
elif w=="c2":
    TT.tts("商店街の焼き鳥屋で注文する、元気な中年男性の声で、自然に読んでください。\n\n焼き鳥、もう一本ください！","Charon",O+"c2.wav")
print("ok",w)
