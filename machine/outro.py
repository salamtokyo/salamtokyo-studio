"""Remplace la fin du studio (carton « Comment HALAL » coupé) par l'outro complète du Day 9 (EP24) :
Comment HALAL → free Halal Card → Show it to the staff → 10 % off the guide → salamtokyo.com (couverture du guide réparée).
python machine/outro.py <id>"""
import os, pathlib, subprocess, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from incruster import duree, debut_fin
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUTRO = ROOT / 'machine/outro_day9.mp4'

def main(eid):
    src = ROOT / f'out/{eid}.mp4'; d = duree(str(src)); t1 = debut_fin(str(src), d); x = 0.4
    tmp = tempfile.mkdtemp(); dst = os.path.join(tmp, f'{eid}.mp4')
    fc = (f"[0:v]trim=0:{t1 + x:.3f},setpts=PTS-STARTPTS,fps=30,format=yuv420p[a];[1:v]fps=30,format=yuv420p[b];"
          f"[a][b]xfade=transition=fade:duration={x}:offset={t1:.3f}[v];"
          f"[0:a]atrim=0:{t1 + x:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=mono[c];[1:a]aresample=48000,aformat=channel_layouts=mono[e];"
          f"[c][e]acrossfade=d={x}[s]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-i', str(OUTRO), '-filter_complex', fc, '-map', '[v]', '-map', '[s]',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', dst], check=True)
    os.replace(dst, src)
    print(f'{eid} : outro Day 9 à partir de {t1:.1f} s (durée {duree(str(src)):.1f} s)')

if __name__ == '__main__':
    main(sys.argv[1])
