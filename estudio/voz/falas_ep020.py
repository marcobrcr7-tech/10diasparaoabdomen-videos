# Uso: python3 falas_ep020.py <pasta com p1.mp3 e z1.mp3 do ElevenLabs>   (gera p1.wav, z1.wav e p3.wav)
import subprocess, wave, sys, os
D=sys.argv[1]; f=lambda n: os.path.join(D,n)
def ff(i,o,af): subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f(i),'-af',af,'-ar','44100','-ac','1',f(o)],check=True)
def tom(st,sp): r=2**(st/12); return f'aresample=44100,asetrate=44100*{r},aresample=44100,atempo={sp/r:.4f}'
INI='silenceremove=start_periods=1:start_threshold=-35dB:start_silence=0.03'
ff('p1.mp3','p1.wav',f'{tom(4,1.1)},{INI},volume=1.3')     # Pneuzinho +4 st: "Três horas por dia, Zé!"
ff('z1.mp3','z1.wav',f'{tom(0,1.0)},{INI},volume=1.3')     # Zé 0 st: "Calma! Começa pequeno."
ff('p1.mp3','p3.wav',f'atrim=0:0.86,afade=t=out:st=0.80:d=0.06,{tom(4,1.1)},{INI},volume=1.3')  # loop: "Três horas"
for k in ['p1','z1','p3']: w=wave.open(f(k+'.wav')); print(k,round(w.getnframes()/w.getframerate(),2))
