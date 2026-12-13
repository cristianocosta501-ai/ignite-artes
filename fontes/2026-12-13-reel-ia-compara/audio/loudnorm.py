"""Normaliza em dois passos para -14 LUFS, true peak -1.0 dBTP. Uso: python3 loudnorm.py entrada.wav saida.wav"""
import json, subprocess, sys, shutil
ff = shutil.which("ffmpeg")
src, dst = sys.argv[1], sys.argv[2]
alvo = "I=-14:TP=-2.0:LRA=11"
r = subprocess.run([ff, "-hide_banner", "-i", src, "-af", f"loudnorm={alvo}:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
af = (f"loudnorm={alvo}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run([ff, "-v", "error", "-y", "-i", src, "-af", af, "-ar", "48000", dst], check=True)
r2 = subprocess.run([ff, "-hide_banner", "-i", dst, "-af", f"loudnorm={alvo}:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m2 = json.loads(r2[r2.rindex("{"):r2.rindex("}") + 1])
print(f"antes {m['input_i']} LUFS / {m['input_tp']} dBTP -> depois {m2['input_i']} LUFS / {m2['input_tp']} dBTP")
