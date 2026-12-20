import sys; sys.path.insert(0,'/home/claude/gem')
import tts as TT
O="/home/claude/gem/t23/"
w=sys.argv[1]
if w=="hai":
    TT.tts("商店街の焼き鳥屋の、元気で明るい中年男性の店主として、お客さんの注文に応える長い返事を一回だけ、自然に言ってください。語尾を長く伸ばしてください。\n\nはーーい！","Orus",O+"hai.wav")
elif w=="dozo":
    TT.tts("日本を旅行中の、穏やかで感じのいい若い女性として、お店の人にカードを差し出しながら、やさしく一言だけ言ってください。\n\nどうぞ。","Zephyr",O+"dozo.wav")
print("ok", w)
