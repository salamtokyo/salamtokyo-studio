# Wan 2.2 I2V 14B (GGUF Q4_K_M) + LoRA lightx2v 4 étapes, via ComfyUI, sur GPU T4 Kaggle (gratuit).
# Entrée : SALAM_LOT = dossier du dépôt contenant plans.json [{"id","image","prompt"}] et les images.
# Sortie : /kaggle/working/<id>.mp4 (81 images, 16 i/s = 5 s, 480x832).
import os, subprocess, sys, json, time, urllib.request, shutil
REPO = os.environ.get('SALAM_REPO', 'https://raw.githubusercontent.com/salamtokyo/salamtokyo-studio/main')
LOT = os.environ['SALAM_LOT']; OUT = '/kaggle/working'; C = '/tmp/ComfyUI'
W, H, N = int(os.environ.get('SALAM_W', 480)), int(os.environ.get('SALAM_H', 832)), int(os.environ.get('SALAM_N', 81))
def sh(c): print('$', c, flush=True); subprocess.run(c, shell=True, check=True)
t0 = time.time()
sh(f'git clone -q --depth 1 https://github.com/comfyanonymous/ComfyUI {C}')
sh(f'git clone -q --depth 1 https://github.com/city96/ComfyUI-GGUF {C}/custom_nodes/ComfyUI-GGUF')
sh(f'{sys.executable} -m pip install -q -r {C}/requirements.txt gguf "huggingface_hub[hf_transfer]"')
from huggingface_hub import hf_hub_download
def dl(repo, f, dest):
    p = hf_hub_download(repo, f, local_dir='/tmp/hf'); os.makedirs(f'{C}/models/{dest}', exist_ok=True)
    os.symlink(p, f'{C}/models/{dest}/{os.path.basename(f)}'); print('ok', f, round(time.time() - t0), 's', flush=True)
G = 'QuantStack/Wan2.2-I2V-A14B-GGUF'; R = 'Comfy-Org/Wan-2.2'
dl(G, 'HighNoise/Wan2.2-I2V-A14B-HighNoise-Q4_K_M.gguf', 'unet')
dl(G, 'LowNoise/Wan2.2-I2V-A14B-LowNoise-Q4_K_M.gguf', 'unet')
dl(R, 'split_files/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors', 'loras')
dl(R, 'split_files/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors', 'loras')
dl(R, 'split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors', 'text_encoders')
dl(R, 'split_files/vae/wan_2.1_vae.safetensors', 'vae')
plans = json.loads(urllib.request.urlopen(f'{REPO}/{LOT}/plans.json').read())
os.makedirs(f'{C}/input', exist_ok=True)
for p in plans: urllib.request.urlretrieve(f'{REPO}/{LOT}/{p["image"]}', f'{C}/input/{p["image"]}')
srv = subprocess.Popen([sys.executable, 'main.py', '--listen', '127.0.0.1', '--port', '8188', '--disable-auto-launch'], cwd=C)
for _ in range(120):
    try: urllib.request.urlopen('http://127.0.0.1:8188/system_stats'); break
    except Exception: time.sleep(5)
NEG = ('色调艳丽，过曝，静态，细节模糊不清，字幕，画面，静止，最差质量，低质量，JPEG压缩残留，丑陋的，残缺的，多余的手指，画得不好的手部，画得不好的脸部，'
       '畸形的，毁容的，形态畸形的肢体，手指融合，静止不动的画面，杂乱的背景，三条腿，背景人很多，倒着走, text, watermark, morphing face, floating people')
def graph(p, seed):
    g = {
      '1': {'class_type': 'UnetLoaderGGUF', 'inputs': {'unet_name': 'Wan2.2-I2V-A14B-HighNoise-Q4_K_M.gguf'}},
      '2': {'class_type': 'UnetLoaderGGUF', 'inputs': {'unet_name': 'Wan2.2-I2V-A14B-LowNoise-Q4_K_M.gguf'}},
      '3': {'class_type': 'LoraLoaderModelOnly', 'inputs': {'model': ['1', 0], 'lora_name': 'wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors', 'strength_model': 1.0}},
      '4': {'class_type': 'LoraLoaderModelOnly', 'inputs': {'model': ['2', 0], 'lora_name': 'wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors', 'strength_model': 1.0}},
      '5': {'class_type': 'ModelSamplingSD3', 'inputs': {'model': ['3', 0], 'shift': 5.0}},
      '6': {'class_type': 'ModelSamplingSD3', 'inputs': {'model': ['4', 0], 'shift': 5.0}},
      '7': {'class_type': 'CLIPLoader', 'inputs': {'clip_name': 'umt5_xxl_fp8_e4m3fn_scaled.safetensors', 'type': 'wan', 'device': 'default'}},
      '8': {'class_type': 'CLIPTextEncode', 'inputs': {'clip': ['7', 0], 'text': p['prompt']}},
      '9': {'class_type': 'CLIPTextEncode', 'inputs': {'clip': ['7', 0], 'text': NEG}},
      '10': {'class_type': 'VAELoader', 'inputs': {'vae_name': 'wan_2.1_vae.safetensors'}},
      '11': {'class_type': 'LoadImage', 'inputs': {'image': p['image']}},
      '12': {'class_type': 'WanImageToVideo', 'inputs': {'positive': ['8', 0], 'negative': ['9', 0], 'vae': ['10', 0], 'start_image': ['11', 0],
             'width': p.get('w', W), 'height': p.get('h', H), 'length': p.get('n', N), 'batch_size': 1}},
      '13': {'class_type': 'KSamplerAdvanced', 'inputs': {'model': ['5', 0], 'add_noise': 'enable', 'noise_seed': seed, 'steps': 4, 'cfg': 1.0,
             'sampler_name': 'euler', 'scheduler': 'simple', 'positive': ['12', 0], 'negative': ['12', 1], 'latent_image': ['12', 2],
             'start_at_step': 0, 'end_at_step': 2, 'return_with_leftover_noise': 'enable'}},
      '14': {'class_type': 'KSamplerAdvanced', 'inputs': {'model': ['6', 0], 'add_noise': 'disable', 'noise_seed': seed, 'steps': 4, 'cfg': 1.0,
             'sampler_name': 'euler', 'scheduler': 'simple', 'positive': ['12', 0], 'negative': ['12', 1], 'latent_image': ['13', 0],
             'start_at_step': 2, 'end_at_step': 10000, 'return_with_leftover_noise': 'disable'}},
      '15': {'class_type': 'VAEDecode', 'inputs': {'samples': ['14', 0], 'vae': ['10', 0]}},
      '16': {'class_type': 'SaveImage', 'inputs': {'images': ['15', 0], 'filename_prefix': f'{p["id"]}_s{seed}'}},
    }
    return g
for p in plans:
    for seed in p.get('seeds', [7]):
        t = time.time(); req = json.dumps({'prompt': graph(p, seed)}).encode()
        pid = json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8188/prompt', req, {'Content-Type': 'application/json'})).read())['prompt_id']
        while True:
            time.sleep(10); h = json.loads(urllib.request.urlopen(f'http://127.0.0.1:8188/history/{pid}').read())
            if pid in h:
                st = h[pid].get('status', {})
                if st.get('status_str') == 'error': print('ERREUR', p['id'], json.dumps(st)[-1500:], flush=True)
                break
            if srv.poll() is not None: raise SystemExit('ComfyUI est tombé')
        pre = f'{p["id"]}_s{seed}'
        if any(f.startswith(pre) for f in os.listdir(f'{C}/output')):
            sh(f'ffmpeg -loglevel error -y -framerate 16 -pattern_type glob -i "{C}/output/{pre}_*.png" -c:v libx264 -crf 16 -pix_fmt yuv420p {OUT}/{pre}.mp4')
        print('plan', pre, round(time.time() - t), 's', flush=True)
srv.terminate(); print('fini en', round(time.time() - t0), 's')
