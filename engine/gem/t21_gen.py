import sys; sys.path.insert(0,'/home/claude/gem')
import tts as TT
w=sys.argv[1]; O="/home/claude/gem/t21/"
H="Read these lines as {}, natural and expressive, at a relaxed conversational pace, with a clear one-and-a-half-second pause between lines. Words in square brackets are acting directions: never read them aloud.\n\n"
if w=="y":
    L=["[hungry, determined, a bit grumpy] Day six. I want real halal food today. Biryani, kebab... and someone online said that's impossible in Tokyo.",
       "[skeptical, laughing] A whole street of halal? Come on, that only exists back home.",
       "[amazed, looking around] Wait... halal groceries, biryani, kebab... and even a small mosque, right in the street?!",
       "[confident, pulling out his card] Okay, I'll pay by card!",
       "[eating, delighted, then worried] الحمد لله... okay, the guide was right. But tomorrow is Friday... where do we pray Jumu'ah? Tokyo Camii is so far!"]
    TT.tts(H.format("a young man, a funny, stubborn traveler who doubts everything")+"\n\n".join(L),"Fenrir",O+"y.wav")
elif w=="a":
    L=["[calm, opening a small guidebook] Wait. Let me see what the guide says.",
       "[reading, then smiling] Shin-Okubo, one stop from Shinjuku. Islam Yokocho: halal groceries, biryani, kebab. And bring cash.",
       "[amused] Told you. Cash.",
       "[warm, reassuring, smiling] Don't worry. We'll check the guide. We always have it with us.",
       "[now speaking to the viewer, slowly, clearly and warmly, unhurried, like a friendly tip] Want the guide? Comment HALAL. I'll send you the free Halal Card: show it to the staff, and they'll tell you if your dish has pork or alcohol. And you get ten percent off the guide. Get yours at salamtokyo dot com!"]
    TT.tts(H.format("a young woman, calm, kind and confident")+"\n\n".join(L),"Zephyr",O+"a.wav")
elif w=="jp":
    TT.tts("小さな食料品店の優しい店主の声で、申し訳なさそうに、自然な日本語で読んでください。\n\nすみません、現金のみなんです。","Puck",O+"jp.wav")
print("ok",w)
