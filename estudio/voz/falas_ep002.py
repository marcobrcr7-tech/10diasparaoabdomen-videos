import subprocess, json, wave
M='pt-br-edresson-low.onnx'
VOZ={'ze':(1,1.22),'pneu':(7,1.25),'guia':(-3,1.18)}
L=[('z1','ze','Quinhentos abdominais por dia e a barriga some!'),
   ('p1','pneu','Pode continuar. Eu tô de boa aqui.'),
   ('g1','guia','Não existe exercício que queime gordura só da barriga.'),
   ('g2','guia','O que muda a barriga é o conjunto.'),
   ('p2','pneu','Ei! Não conta pra ele!'),
   ('c1','guia','Proteína.'),('c2','guia','Água.'),('c3','guia','Sono.'),('c4','guia','Caminhada.'),('c5','guia','E quinze minutos de core.'),
   ('p3','pneu','Para com isso!'),
   ('g3','guia','Tá tudo no guia Abdômen em dez dias. Link na bio!'),
   ('p4','pneu','Volta! Faz quinhentos de novo!')]
dur={}
for k,v,txt in L:
    subprocess.run(['python3','-m','piper','-m',M,'-f',f'raw_{k}.wav','--sentence-silence','0'],input=txt.encode(),check=True,capture_output=True)
    st,sp=VOZ[v]; r=2**(st/12)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'raw_{k}.wav','-af',
      f'asetrate=16000*{r},aresample=44100,atempo={sp/r:.4f},silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_threshold=-45dB:stop_duration=0.3,volume=1.6','-ac','1',f'{k}.wav'],check=True)
    w=wave.open(f'{k}.wav'); dur[k]=round(w.getnframes()/w.getframerate(),2)
print(json.dumps(dur))
