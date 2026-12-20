"""GPU Modal : images clés (Qwen-Image-Edit-2509, 4 bits) + animation 5 s (Wan 2.2 TI2V-5B) pour chaque plan.
Lancement : modal run kaggle/modal_shots.py --eid ep_xxx --anim 1   (secrets MODAL_TOKEN_ID / MODAL_TOKEN_SECRET)"""
import json, os, pathlib, modal
ROOT = pathlib.Path(__file__).resolve().parents[1]
image = (modal.Image.debian_slim(python_version='3.11').apt_install('git', 'ffmpeg')
         .pip_install('torch==2.5.1', 'git+https://github.com/huggingface/diffusers', 'transformers>=4.51', 'accelerate',
                      'bitsandbytes', 'ftfy', 'imageio-ffmpeg', 'sentencepiece', 'pillow', 'opencv-python-headless')
         .env({'HF_HOME': '/cache', 'HF_HUB_ENABLE_HF_TRANSFER': '0'}))
cache = modal.Volume.from_name('salam-hf-cache', create_if_missing=True)
app = modal.App('salam-studio', image=image)
STYLE = (' Keep exactly the same flat 2D cartoon style, faces, colors, clothes and proportions as the reference characters. '
         'Everyone lives their life naturally, nobody looks at the camera. Feet on the ground, correct perspective. Real-looking food. '
         'Japanese signs only, no logos, no brands, no real people. Vertical 9:16.')

@app.function(gpu=os.environ.get('SALAM_GPU','T4'), memory=32768, timeout=3 * 3600, volumes={'/cache': cache})
def render(ep_json: str, refs: dict, anim: bool, only: list) -> dict:
    import io, time, gc, torch
    from PIL import Image
    from diffusers.utils import export_to_video
    ep = json.loads(ep_json); out = {}
    shots = [s for s in ep['shots'] if not only or s['id'] in only]
    from diffusers import QwenImageEditPlusPipeline
    pipe = QwenImageEditPlusPipeline.from_pretrained('ovedrive/Qwen-Image-Edit-2509-4bit', torch_dtype=torch.bfloat16)
    pipe.enable_model_cpu_offload(); cache.commit()
    for s in shots:
        chars = [c for c in s.get('chars', []) if c.lower() in refs][:3]
        imgs = [Image.open(io.BytesIO(refs[c.lower()])).convert('RGB') for c in chars]
        names = ', '.join(f'image {i+1} is {c}' for i, c in enumerate(chars))
        t = time.time()
        img = pipe(image=imgs or None, prompt=f'{names}. {s["image"]}{STYLE}', negative_prompt=' ', true_cfg_scale=4.0,
                   num_inference_steps=30, height=1280, width=720, generator=torch.manual_seed(7)).images[0]
        b = io.BytesIO(); img.save(b, 'PNG'); out[f'{s["id"]}.png'] = b.getvalue(); print('image', s['id'], round(time.time() - t), 's', flush=True)
    del pipe; gc.collect(); torch.cuda.empty_cache()
    if anim:
        from diffusers import WanImageToVideoPipeline, AutoencoderKLWan
        mid = 'Wan-AI/Wan2.2-TI2V-5B-Diffusers'
        vae = AutoencoderKLWan.from_pretrained(mid, subfolder='vae', torch_dtype=torch.float32)
        wan = WanImageToVideoPipeline.from_pretrained(mid, vae=vae, torch_dtype=torch.bfloat16); wan.enable_model_cpu_offload(); wan.vae.enable_tiling()
        cache.commit()
        for s in shots:
            t = time.time(); img = Image.open(io.BytesIO(out[f'{s["id"]}.png'])).convert('RGB').resize((480, 832))
            fr = wan(image=img, prompt=f'Flat 2D cartoon animation, same characters and style as the image. {s.get("motion", "")} Natural, fluid gestures.',
                     negative_prompt='distorted face, extra limbs, morphing, flicker, text artifacts, logo, watermark, looking at camera',
                     height=832, width=480, num_frames=121, guidance_scale=5.0, num_inference_steps=30, generator=torch.manual_seed(7)).frames[0]
            p = f'/tmp/{s["id"]}.mp4'; export_to_video(fr, p, fps=24); out[f'{s["id"]}.mp4'] = open(p, 'rb').read()
            print('anim', s['id'], round(time.time() - t), 's', flush=True)
    return out

@app.local_entrypoint()
def main(eid: str, anim: int = 1, only: str = ''):
    ep = (ROOT / f'episodes/{eid}.json').read_text()
    refs = {p.stem: p.read_bytes() for p in (ROOT / 'refs').glob('*.png') if p.stem != 'halalcard'}
    res = render.remote(ep, refs, bool(anim), [x for x in only.split(',') if x])
    kd = ROOT / f'work/{eid}/keyframes'; cd = ROOT / f'work/{eid}/clips'; kd.mkdir(parents=True, exist_ok=True); cd.mkdir(parents=True, exist_ok=True)
    for name, data in res.items(): ((kd if name.endswith('.png') else cd) / name).write_bytes(data); print('reçu', name)
