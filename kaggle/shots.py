# GPU (Kaggle) : pour chaque plan de l'épisode -> image clé (Qwen-Image-Edit-2509, personnages de référence) puis 5 s animées (Wan 2.2 TI2V-5B).
import os, json, subprocess, sys, time, urllib.request, gc
os.environ['PYTORCH_CUDA_ALLOC_CONF']='expandable_segments:True'
import torch
print(subprocess.run(['nvidia-smi','-L'],capture_output=True,text=True).stdout, flush=True)
subprocess.run([sys.executable,'-m','pip','install','-q','git+https://github.com/huggingface/diffusers','bitsandbytes','accelerate','transformers>=4.51','ftfy','imageio-ffmpeg'],check=True)
from diffusers.utils import load_image, export_to_video
REPO = os.environ['SALAM_REPO']; EID = os.environ['SALAM_EP']; OUT = '/kaggle/working'
ep = json.load(urllib.request.urlopen(f'{REPO}/episodes/{EID}.json'))
STYLE = (' Keep exactly the same flat 2D cartoon style, faces, colors, clothes and proportions as the reference characters. '
         'Everyone lives their life naturally, nobody looks at the camera. Feet on the ground, correct perspective. Real-looking food. '
         'Japanese signs only, no logos, no brands, no real people. Vertical 9:16.')
ANIM_ONLY = os.environ.get('SALAM_ANIM') == '2'
from diffusers import QwenImageEditPlusPipeline
import diffusers.pipelines.qwenimage.pipeline_qwenimage_edit_plus as _qe
_qe.VAE_IMAGE_SIZE = 384 * 384  # références plus petites : moins de mémoire
ONLY = [x for x in os.environ.get('SALAM_ONLY', '').split(',') if x]
ep['shots'] = [s for s in ep['shots'] if not ONLY or s['id'] in ONLY]
if ANIM_ONLY:
    import shutil
    for s_ in ep['shots']:
        urllib.request.urlretrieve(f"{REPO}/work/{EID}/keyframes/{s_['id']}.png", f"{OUT}/{s_['id']}.png")
else:
    NG = torch.cuda.device_count(); print('GPU :', NG, flush=True)
    R = 'ovedrive/Qwen-Image-Edit-2509-4bit'
    from transformers import Qwen2_5_VLForConditionalGeneration
    from diffusers import QwenImageTransformer2DModel
    from accelerate.hooks import AlignDevicesHook, add_hook_to_module
    TE_DEV = 1 if NG > 1 else 0
    # Chaque morceau entier sur une seule carte (pas de découpage) : encodeur de texte sur la carte 2, image sur la carte 1
    te = Qwen2_5_VLForConditionalGeneration.from_pretrained(R, subfolder='text_encoder', torch_dtype=torch.bfloat16, device_map={'': TE_DEV})
    tr = QwenImageTransformer2DModel.from_pretrained(R, subfolder='transformer', torch_dtype=torch.bfloat16, device_map={'': 0})
    pipe = QwenImageEditPlusPipeline.from_pretrained(R, transformer=tr, text_encoder=te, torch_dtype=torch.bfloat16)
    pipe.vae.to('cuda:0'); pipe.vae.enable_tiling()
    type(pipe)._execution_device = property(lambda self: torch.device('cuda:0'))  # le dessin se fait sur la carte 1
    if TE_DEV: add_hook_to_module(pipe.text_encoder, AlignDevicesHook(execution_device=f'cuda:{TE_DEV}', io_same_device=True))
    print('mémoire', [round(torch.cuda.memory_allocated(i) / 2**30, 1) for i in range(NG)], flush=True)
    for s in ep['shots']:
        refs = [load_image(f'{REPO}/refs/{c.lower()}.png') for c in s.get('chars', [])[:2]]
        names = ', '.join(f'image {i+1} is {c}' for i, c in enumerate(s.get('chars', [])[:2]))
        t = time.time(); img = pipe(image=refs or None, prompt=f'{names}. {s["image"]}{STYLE}', negative_prompt=' ', true_cfg_scale=4.0,
                                    num_inference_steps=30, height=896, width=512, generator=torch.manual_seed(7)).images[0]
        img.save(f'{OUT}/{s["id"]}.png'); print('image', s['id'], round(time.time() - t), 's', flush=True)
    del pipe, te, tr; gc.collect(); torch.cuda.empty_cache()
if os.environ.get('SALAM_ANIM', '1') in ('1', '2'):
    from diffusers import WanImageToVideoPipeline, AutoencoderKLWan
    mid = 'Wan-AI/Wan2.2-TI2V-5B-Diffusers'
    vae = AutoencoderKLWan.from_pretrained(mid, subfolder='vae', torch_dtype=torch.float32)
    from transformers import UMT5EncoderModel
    from diffusers import WanTransformer3DModel
    from accelerate.hooks import AlignDevicesHook, add_hook_to_module
    NG2 = torch.cuda.device_count()
    # encodeur de texte (11 Go) sur la carte 2, animation sur la carte 1, sans va-et-vient
    wte = UMT5EncoderModel.from_pretrained(mid, subfolder='text_encoder', torch_dtype=torch.bfloat16).to(f'cuda:{1 if NG2 > 1 else 0}')
    wtr = WanTransformer3DModel.from_pretrained(mid, subfolder='transformer', torch_dtype=torch.float16).to('cuda:0')
    wan = WanImageToVideoPipeline.from_pretrained(mid, vae=vae, text_encoder=wte, transformer=wtr, torch_dtype=torch.float16)
    wan.vae.to('cuda:0'); wan.vae.enable_tiling()
    type(wan)._execution_device = property(lambda self: torch.device('cuda:0'))
    if NG2 > 1: add_hook_to_module(wan.text_encoder, AlignDevicesHook(execution_device='cuda:1', io_same_device=True))
    for s in ep['shots']:
        t = time.time(); img = load_image(f'{OUT}/{s["id"]}.png').resize((384, 672))
        fr = wan(image=img, prompt=f'Flat 2D cartoon animation, same characters and style as the image. {s.get("motion", "")} Natural, fluid gestures.',
                 negative_prompt='distorted face, extra limbs, morphing, flicker, text artifacts, logo, watermark, looking at camera',
                 height=672, width=384, num_frames=49, guidance_scale=5.0, num_inference_steps=25, generator=torch.manual_seed(7)).frames[0]
        export_to_video(fr, f'{OUT}/{s["id"]}.mp4', fps=24); print('anim', s['id'], round(time.time() - t), 's', flush=True)
