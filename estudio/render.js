// Uso: node estudio/render.js estudio/epNNN.html videos/epNNN.mp4 [segundos=30]
const {chromium}=require('playwright');const {spawn,execFileSync}=require('child_process');const path=require('path');
(async()=>{const [html,out,secs='30']=process.argv.slice(2);const dur=parseFloat(secs);
const wav=path.join(path.dirname(path.resolve(out)),'.tmp.wav');
execFileSync('python3',[path.join(__dirname,'trilha.py'),wav]);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>{console.error('ERRO NA PAGINA:',e.message);process.exit(1)});
await p.goto('file://'+path.resolve(html));await p.waitForTimeout(600);
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate','30','-i','-','-i',wav,'-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],{stdio:['pipe','ignore','inherit']});
const N=Math.round(dur*30);for(let f=0;f<N;f++){await p.evaluate(t=>draw(t),f/30);
const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();require('fs').unlinkSync(wav);console.log('ok',out);})();
