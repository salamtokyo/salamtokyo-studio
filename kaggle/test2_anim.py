# TEST 2 — Animation : une image clé devient 5 s de vidéo (Wan 2.2 TI2V-5B, Apache 2.0).
import os, subprocess, sys, time, torch
subprocess.run([sys.executable,'-m','pip','install','-q','git+https://github.com/huggingface/diffusers','accelerate','transformers','ftfy','imageio-ffmpeg'],check=True)
from diffusers import WanImageToVideoPipeline, AutoencoderKLWan
from diffusers.utils import load_image, export_to_video
REPO = os.environ.get('SALAM_REPO','https://raw.githubusercontent.com/salamtokyo/salamtokyo-studio/main')
KEY = os.environ.get('SALAM_KEYFRAME','results/test1/A_shotengai.png')
mid = 'Wan-AI/Wan2.2-TI2V-5B-Diffusers'
vae = AutoencoderKLWan.from_pretrained(mid, subfolder='vae', torch_dtype=torch.float32)
pipe = WanImageToVideoPipeline.from_pretrained(mid, vae=vae, torch_dtype=torch.bfloat16)
pipe.enable_model_cpu_offload(); pipe.vae.enable_tiling()
img = load_image(f'{REPO}/{KEY}').resize((480, 832))
prompt = ('Flat 2D cartoon animation, same characters and style as the image. The two friends walk slowly forward through the '
          'Tokyo shotengai, natural arm swing, they look at each other and smile, passers-by walk in the background, gentle camera dolly.')
neg = 'distorted face, extra limbs, morphing, flicker, text artifacts, logo, watermark'
t=time.time()
frames = pipe(image=img, prompt=prompt, negative_prompt=neg, height=832, width=480, num_frames=121,
              guidance_scale=5.0, num_inference_steps=30, generator=torch.manual_seed(7)).frames[0]
export_to_video(frames, '/kaggle/working/test2_anim.mp4', fps=24)
print('ok en', round(time.time()-t), 's')
