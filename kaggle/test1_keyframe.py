# TEST 1 — Image clé : est-ce que l'IA garde Yusuf et Amira identiques dans une scène jolie ?
# Modèle : Qwen-Image-Edit-2509 (Apache 2.0), quantifié 4 bits pour tenir sur un GPU T4 de Kaggle.
import os, subprocess, sys, time, torch
subprocess.run([sys.executable,'-m','pip','install','-q','git+https://github.com/huggingface/diffusers','bitsandbytes','accelerate','transformers>=4.51'],check=True)
from diffusers import QwenImageEditPlusPipeline
from diffusers.utils import load_image
REPO = os.environ.get('SALAM_REPO','https://raw.githubusercontent.com/salamtokyo/salamtokyo-studio/main')
OUT = '/kaggle/working'
refs = {n: load_image(f'{REPO}/refs/{n}.png') for n in ['yusuf','amira','vendor']}
dt = torch.bfloat16
pipe = QwenImageEditPlusPipeline.from_pretrained('ovedrive/Qwen-Image-Edit-2509-4bit', torch_dtype=dt)
pipe.enable_model_cpu_offload()
STYLE = ('Keep the exact same flat 2D cartoon style, the same faces, colors, clothes and proportions as the input characters. '
         'No logos, no music instruments, no real people. Vertical 9:16 composition.')
SCENES = {
 'A_shotengai': ([refs['yusuf'], refs['amira']],
   'The young man from image 1 and the woman in a pink hijab from image 2 walk side by side in a lively covered Japanese shotengai '
   'shopping street in Tokyo, warm afternoon light, paper lanterns, Japanese shop signs, blurred passers-by. ' + STYLE),
 'B_stand': ([refs['amira'], refs['vendor']],
   'The woman in a pink hijab from image 1 shows a small green card to the taiyaki vendor from image 2 at his street stall; '
   'golden fish-shaped taiyaki cakes on the griddle, steam, Japanese sign たい焼き. ' + STYLE),
 'C_manger': ([refs['yusuf'], refs['amira']],
   'The young man from image 1 and the woman in a pink hijab from image 2 happily eat warm golden taiyaki in a Tokyo shotengai, '
   'smiling, steam rising from the cakes. ' + STYLE),
}
for name,(imgs,prompt) in SCENES.items():
    t=time.time()
    img = pipe(image=imgs, prompt=prompt, negative_prompt=' ', true_cfg_scale=4.0, num_inference_steps=30,
               height=1280, width=720, generator=torch.manual_seed(7)).images[0]
    img.save(f'{OUT}/{name}.png'); print(name, 'ok en', round(time.time()-t), 's', flush=True)
