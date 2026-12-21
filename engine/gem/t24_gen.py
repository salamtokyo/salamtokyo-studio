import sys; sys.path.insert(0,'/home/claude/gem')
import tts as TT
w=sys.argv[1]; O="/home/claude/gem/t24/"
H="Read these lines as {}, natural and expressive, at a relaxed conversational pace, with a clear one-and-a-half-second pause between lines. Words in square brackets are acting directions: never read them aloud.\n\n"
if w=="y":
    L=["[walking, hungry, a bit jealous] Day nine. Free samples everywhere... that grandma is handing out rice crackers. I want one!",
       "[skeptical, laughing] Alcohol? In a cracker? Come on.",
       "[amazed] She actually checked!",
       "[happy, eager, in clear Japanese] しおせんべい、ふたつください！",
       "[crunching, then delighted] بسم الله... mmm! So crunchy!"]
    TT.tts(H.format("a young man, a funny, stubborn traveler who doubts everything")+"\n\n".join(L),"Fenrir",O+"y.wav")
elif w=="a":
    L=["[calm, stopping him gently] Wait. Senbei are often glazed with soy sauce or mirin... and those can contain alcohol.",
       "[warm, smiling] See? Ask first... then enjoy, like everyone else."]
    TT.tts(H.format("a young woman, calm, kind and confident")+"\n\n".join(L),"Zephyr",O+"a.wav")
elif w=="v":
    TT.tts("商店街のせんべい屋さんの、優しくて元気なおばあちゃんの声で、自然に読んでください。一行ずつ、間を一秒半あけてください。\n\nあら、フレーズカードね。この塩せんべいなら、お米とお塩だけよ。お酒もみりんも入ってないわ。\n\nはーい、どうぞ。焼きたてよ！","Gacrux",O+"v.wav")
print("ok",w)
