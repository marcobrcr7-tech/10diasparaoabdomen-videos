# Uso: python3 falas_ep019.py <modelo.onnx> <pasta de saída>   (Piper — ElevenLabs ocupado na 3ª fala em 31/12)
import subprocess, json, wave, sys, os
M,D=sys.argv[1:3]
VOZ={'ze':(1,1.15),'pneu':(7,1.2)}   # personagem: (semitons, velocidade)
L=[('c3','pneu','Três!'),('c2','pneu','Dois!'),('c1','pneu','Um!'),('cr','pneu','Repete, Zé!'),
   ('z1','ze','Pode. Mas calma!'),
   ('p2','pneu','Só um?!')]
dur={}
def seg(k):
    w=wave.open(os.path.join(D,k+'.wav')); return round(w.getnframes()/w.getframerate(),2)
for k,v,txt in L:
    raw=os.path.join(D,f'raw_{k}.wav')
    subprocess.run(['python3','-m','piper','-m',M,'-f',raw,'--sentence-silence','0.12'],input=txt.encode(),check=True,capture_output=True)
    st,sp=VOZ[v]; r=2**(st/12)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-af',
      f'asetrate=16000*{r},aresample=44100,atempo={sp/r:.4f},silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_threshold=-45dB:stop_duration=0.3,volume=1.6',
      '-ac','1',os.path.join(D,k+'.wav')],check=True)
    dur[k]=seg(k)
print(json.dumps(dur))
# tira o silêncio inicial do Piper e corta a fala do loop (p3) da primeira fala
def corta(i,o,af):
    t=os.path.join(D,'_t.wav'); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',os.path.join(D,i),'-af',af,t],check=True); os.replace(t,os.path.join(D,o))
for k in dur: corta(k+'.wav',k+'.wav','silenceremove=start_periods=1:start_threshold=-30dB:start_silence=0.03,volume=-1dB')
# p1 = contagem com ritmo (0 / 0,42 / 0,84 / 1,26 s); p3 (loop) = só "três, dois, um", os mesmos áudios
def junta(o,itens):
    ent=[];f=''
    for i,(k,t) in enumerate(itens): ent+=['-i',os.path.join(D,k+'.wav')]; f+=f'[{i}]adelay={int(t*1000)}[a{i}];'
    f+=''.join(f'[a{i}]' for i in range(len(itens)))+f'amix=inputs={len(itens)}:normalize=0'
    subprocess.run(['ffmpeg','-y','-loglevel','error',*ent,'-filter_complex',f,'-ar','44100','-ac','1',os.path.join(D,o)],check=True)
junta('p1.wav',[('c3',0),('c2',.42),('c1',.84),('cr',1.26)])
junta('p3.wav',[('c3',0),('c2',.38),('c1',.76)])
print({k:seg(k) for k in ['c3','c2','c1','cr','p1','z1','p2','p3']})
