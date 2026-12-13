import subprocess, json, wave, sys
M='pt-br-edresson-low.onnx'
# personagem: (semitons, velocidade)
VOZ={'ze':(1,1.22),'pneu':(7,1.25),'guia':(-3,1.18)}
L=[('z1','ze','Vou trincar esse abdômen em dez dias!'),
   ('p1','pneu','Rarará! Em dez dias? Eu moro aqui, parceiro.'),
   ('g1','guia','Verdade. Ninguém trinca o abdômen em dez dias.'),
   ('g2','guia','Mas dá pra fortalecer o core, desinchar, e criar a rotina que funciona.'),
   ('p2','pneu','Oi?'),
   ('e1','guia','Prancha!'),('e2','guia','Abdominal!'),('e3','guia','Bicicleta!'),('e4','guia','Mountain climber!'),
   ('p3','pneu','Para com isso!'),
   ('p4','pneu','Tô ficando nervoso...'),
   ('z2','ze','Rotina que vira resultado!'),
   ('g3','guia','Abdômen em dez dias. O guia realista. Link na bio!'),
   ('p5','pneu','Tô ferrado...')]
dur={}
for k,v,txt in L:
    subprocess.run(['python3','-m','piper','-m',M,'-f',f'raw_{k}.wav','--sentence-silence','0'],input=txt.encode(),check=True,capture_output=True)
    st,sp=VOZ[v]; r=2**(st/12)
    # sobe/desce o tom mudando a taxa e corrige a velocidade
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'raw_{k}.wav','-af',
      f'asetrate=16000*{r},aresample=44100,atempo={sp/r:.4f},silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_threshold=-45dB:stop_duration=0.3,volume=1.6',
      '-ac','1',f'{k}.wav'],check=True)
    w=wave.open(f'{k}.wav'); dur[k]=round(w.getnframes()/w.getframerate(),2)
print(json.dumps(dur)); json.dump(dur,open('dur.json','w'))
