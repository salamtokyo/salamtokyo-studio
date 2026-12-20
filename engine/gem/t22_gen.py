import sys; sys.path.insert(0,'/home/claude/gem')
import tts as TT
w=sys.argv[1]; O="/home/claude/gem/t22/"
H="Read these lines as {}, natural and expressive, at a relaxed conversational pace, with a clear one-and-a-half-second pause between lines. Words in square brackets are acting directions: never read them aloud.\n\n"
if w=="y":
    L=["[excited, then worried] Day seven, it's Friday! جمعة... but Tokyo Camii is so far. And someone online said it's the only mosque in Tokyo.",
       "[skeptical, laughing] Come on. If there were more mosques, I'd know.",
       "[surprised, then delighted] وعليكم السلام! A Japanese brother?!",
       "[moved, then panicking, looking at his phone] الحمد لله... okay, the guide was right again. But my phone... no more data! How do we get back to the hotel?!"]
    TT.tts(H.format("a young man, a funny, stubborn traveler who doubts everything")+"\n\n".join(L),"Fenrir",O+"y.wav")
elif w=="a":
    L=["[calm, opening a small guidebook] Wait. Let me see what the guide says.",
       "[reading, then smiling] Masjid Otsuka, near Ikebukuro. About five minutes from Otsuka station. There's a space for sisters, and a place for wudu.",
       "[warm, smiling] You see? On a Friday in Tokyo, you're never alone.",
       "[warm, reassuring, smiling] Don't worry. We'll check the guide. We always have it with us."]
    TT.tts(H.format("a young woman, calm, kind and confident")+"\n\n".join(L),"Zephyr",O+"a.wav")
elif w=="jp":
    TT.tts("モスクの入り口で旅行者を迎える、穏やかで優しい日本人ムスリムの若い男性の声で、自然に読んでください。\n\nアッサラーム・アライクム。ようこそ、どうぞ。","Puck",O+"jp.wav")
print("ok",w)
