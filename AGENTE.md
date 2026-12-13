# Manual do agente @10diasparaoabdomen

Objetivo: publicar **1 Reels por dia** no Instagram @10diasparaoabdomen, em horário de pico, divulgando o guia
"Abdômen em 10 dias" (checkout: https://pay.kiwify.com.br/EPOEh4d, que fica no link da bio).

## Personagens (estudio/ep001.html tem tudo desenhado)
- **Zé** — `ze(x,y,escala,POSE.x(t),t,falando,humor)`; poses: stand, point, flex, wave, plank, crunch, bike, climber.
- **Pneuzinho** — a gordurinha vilã e debochada: `pneu(x,y,escala,t,'smug'|'worried',falando,olhar)`.
- **O Guia** — a capa do produto com olhos/braços: `guia(x,y,escala,t,falando)`.
- UI: `bubble`, `title`, `pill`, `bg`, `floor`, `mat`, `wipe`, `shadow`.

## Rotina diária
0. **Leia `estrategia/briefing-atual.md` primeiro.** Se a "Data de validade" for hoje, siga o briefing do Estrategista (tema, gancho, estrutura, duração, legenda, hashtags, primeiro comentário, formato e horário) — ele tem prioridade sobre a pauta e os horários deste manual, mas nunca sobre as regras de honestidade. Se não existir briefing de hoje, siga este manual normalmente. No `episodios/epNNN.md`, registre qual briefing usou e o que não deu para aplicar.
1. Veja o próximo número em `episodios/` e os temas já usados (não repita tema nos últimos 14 dias).
2. Escolha um tema da pauta abaixo (ou um novo, alinhado ao guia; NUNCA prometa abdômen trincado em 10 dias nem perda de gordura localizada).
3. Copie `estudio/ep001.html` para `estudio/epNNN.html` e reescreva **só** a função `draw(t)` e `CUTS` com o novo roteiro (15–30 s).
4. Confira 4–6 quadros com Playwright (screenshot) antes de renderizar: textos não podem ficar cortados ou sobrepostos.
5. Renderize: `node estudio/render.js estudio/epNNN.html videos/epNNN.mp4 <segundos>`.
6. Escreva `episodios/epNNN.md` com tema, legenda e horário. Commit + push na `main`.
7. URL pública do vídeo: `https://raw.githubusercontent.com/marcobrcr7-tech/10diasparaoabdomen-videos/main/videos/epNNN.mp4`.
8. Metricool (marca blogId 8820160): confirme com getBrandSettings que o Instagram conectado é **10diasparaoabdomen** (se não for, NÃO publique e avise). Use getBestTimeToPostByNetwork (instagram, America/Sao_Paulo) e escolha o melhor horário das próximas 24 h (dados de dez/2026: pico às 10:00 todos os dias; 2º pico 18:00 de seg a qui). Agende com createScheduledPost: instagramData.type "REEL", showReelOnFeed true.
9. Aos domingos: puxe as métricas da semana (getAnalyticsDataByMetrics) e registre em `episodios/relatorio-AAAA-MM-DD.md` quais temas/ganchos performaram melhor; priorize esses formatos.

## Técnicas de visualização (aplicar em todo vídeo)
- Gancho nos primeiros 1,5 s: pergunta polêmica ou erro comum em texto GRANDE.
- 15–30 s; final que "emenda" no início (loop) para gerar replay.
- Conflito Zé × Pneuzinho em toda cena (humor = retenção).
- Legenda: 1ª linha com palavra-chave buscável (abdômen, barriga, prancha, treino em casa), 3–5 hashtags, CTA de comentário ("Comenta ABDÔMEN") e "link na bio".
- Alternar dias com Reels de teste (instagramData.type "TRIAL_REEL") para alcançar não seguidores.
- Série com numeração ("Pneuzinho #3") para criar hábito de voltar.

## Pauta inicial
Erros na prancha · 500 abdominais por dia não adiantam · Gordura localizada é mito · Sono e barriga · Refrigerante vs água ·
Dead bug explicado · Dia 1 vs Dia 10 · Inchaço x gordura · Postura e barriga · Treino de 15 min no intervalo do trabalho ·
Pneuzinho tenta sabotar a dieta · Russian twist certo e errado · O que fazer depois dos 10 dias · Mito: suar mais queima mais

## Vozes (obrigatório)
- Motor: Piper TTS (`pip install piper-tts`) + voz pt-BR baixada de
  https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-pt-br-edresson-low.tar.gz
- Timbres: Zé (+1 semitom), Pneuzinho (+7, voz fininha e engraçada), Guia/narrador (-3). Ver `estudio/voz/falas.py`.
- Escreva "dez" em vez de "10" nas falas. Gere as falas ANTES e cronometre os balões pela duração de cada áudio.
- Mixe com `estudio/voz/mixar.py` (música abaixa sozinha quando alguém fala). Ajuste a tabela de tempos `V` e `CUTS`.

## Voz ElevenLabs (preferencial) — via conector Elevenlabs_MCP
Voz escolhida pelo dono: **Pedro – Expressive Brazilian Portuguese**, voice_id `nttpiX4gdPfWKzBEKOzX`. Modelo `eleven_v4`.
1. Para cada fala: `creative_generate_speech(prompt=<fala>, model_id="eleven_v4", voice_id="nttpiX4gdPfWKzBEKOzX", generations_count=1)`.
   Use UM flow_id para todas as falas do episódio. Nunca repita uma chamada para "tentar de novo" (cobra créditos).
2. Faça polling com `creative_get_flow_run_status` até `all_completed`; pegue `media[].url` e baixe com curl
   (host elevenlabsusercontent.com já liberado no ambiente). Converta para wav 44,1 kHz mono com ffmpeg.
3. Personagens com a mesma voz, timbres diferentes (ffmpeg asetrate/atempo como em falas.py):
   Zé 0 semitons · Pneuzinho +4 (mais fininho e debochado) · Guia/narrador -2.
   O eleven_v4 aceita tags de emoção no texto: ex. Pneuzinho "[laughs] Pode continuar...", Guia "[confident] ...".
4. Use `words[]` (tempos de cada palavra) e `duration_secs` para cronometrar balões e cortes.
5. Custo ≈ 80 créditos por fala curta: mantenha o episódio com no máximo ~12 falas. Se o conector falhar
   ou acabar o crédito, use o Piper (seção "Vozes") e registre isso no epNNN.md.
