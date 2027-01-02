# Uso: python3 falas_ep021.py <modelo Piper .onnx> <pasta de saída>   (gera p1.wav, z1.wav e p3.wav)
# ElevenLabs indisponível em 02/01/2027 ("busy"); Piper nas 2 falas. p3 (loop) é corte da p1.
import subprocess, wave, sys, os
M,D=sys.argv[1:3]; f=lambda n: os.path.join(D,n)
SR=16000
def piper(k,txt): subprocess.run([sys.executable,'-m','piper','-m',M,'-f',f(k+'.wav'),'--sentence-silence','0.12'],input=txt.encode(),check=True,capture_output=True)
def ff(i,o,st,sp,pre='',pos=''):
    r=2**(st/12); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f(i),'-af',f'{pre}silenceremove=start_periods=1:start_threshold=-45dB,asetrate={SR}*{r},aresample=44100,atempo={sp/r:.4f},volume=1.6{pos}','-ac','1',f(o)],check=True)
piper('raw_p1','Virou barata, Zé?!'); piper('raw_z1','Calma! Cola as costas.')
ff('raw_p1.wav','p1.wav',7,1.1); ff('raw_z1.wav','z1.wav',1,1.15)
CORTE=float(os.environ.get('CORTE','1.28'))   # fim de "barata" na p1 já tratada
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f('p1.wav'),'-af',f'atrim=0:{CORTE},afade=t=out:st={CORTE-.05}:d=0.05',f('p3.wav')],check=True)
for k in ['p1','z1','p3']: w=wave.open(f(k+'.wav')); print(k,round(w.getnframes()/w.getframerate(),2))
