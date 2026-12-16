# Briefing 2026-12-16
Data de validade: 2026-12-16   (o Publicador só usa se for a data de hoje)
Tema: Pneuzinho #4 — "Inchaço ou gordura?" — REPUBLICAR o EP004 JÁ PRONTO (videos/ep004.mp4, 21,5 s) como REEL normal.
  ⚠️ O EP004 NÃO foi publicado ontem: no Metricool o post de 15/12 10:00 está com status ERROR —
  "The instagram account does not meet the trial reel follower requirement to create trial reels."
  A conta tem 1 seguidor; Trial Reels exigem um mínimo de seguidores. O vídeo está pronto e o tema é bom: hoje NÃO criar episódio novo,
  só reagendar o EP004 (economiza créditos do ElevenLabs e mantém a série numerada sem buraco).
Por quê (dados): Metricool lido em 16/12 ~06:20 (Reels de 02/12 a 16/12, blogId 8820160, America/Sao_Paulo).
  EP003 (prancha, 22 s, gancho em ação + fala no quadro 0, REEL 14/12 10:05): 111 visualizações, 103 de alcance, 2 curtidas, 1 comentário,
    0 salvamentos, 0 compartilhamentos, tempo médio 6,9 s (~31%), taxa de pulo 44,2%. → MELHOR Reel da conta.
  EP001 (38 s, tela de título): 84 visualizações, 75 de alcance, 1 curtida, tempo médio 9,9 s (~26%), pulo 69,3%.
  EP002 (28 s, tela de título): 26 visualizações, 25 de alcance, 0 interações, tempo médio 3,5 s (~12%), pulo 70,8%.
  Reel "Curso no link da bio menos de 40R$": 0 visualizações. EP004: não publicado (erro TRIAL_REEL, ver acima).
  Conta toda (feed + reels + stories): 12/12 — 42 visualizações / 37 alcance; 13/12 — 6 conteúdos (3 Reels + 3 posts do feed), 57 / 51;
    14/12 — 1 Reel, 121 visualizações / 114 alcance, 3 interações; 15/12 — 0 conteúdo publicado; stories: 0 no período.
    Seguidores: 1 (14/12); ganhos/perdidos em 16/12: 0 / 0.
  Leitura: o experimento de gancho do EP003 funcionou — pulo caiu de ~70% para 44,2% e o alcance subiu ~37% sobre o EP001
    com vídeo 16 s mais curto. Manter SEMPRE gancho em ação + fala no quadro 0, ~20–22 s, REEL às 10:00.
    Ainda 0 salvamentos e 0 compartilhamentos em todos os Reels: o próximo gargalo é ação (salvar/enviar), não o começo.
  Melhor horário (getBestTimeToPostByNetwork, instagram): quarta 16/12 — 10h = 6506 (pico), 11h = 6063, 12h = 5774, 18h = 4869;
    quinta 17/12 — 10h = 6275 (pico), 12h = 5730, 11h = 5713, 18h = 5078.
  Tendências da semana (Reels fitness/humor BR, áudios em alta): não verificado (não pesquisado nesta rodada; não inventar).
Gancho (texto na tela nos primeiros 1,5 s): "ISSO É GORDURA OU INCHAÇO?" — já está no quadro 0 do videos/ep004.mp4 (Zé no espelho, barriga estufada, Pneuzinho inflando). Não re-renderizar.
Primeira fala: Pneuzinho (0,2 s): "Parabéns, Zé! Engordou dois quilos numa noite!" (já no vídeo)
Estrutura cena a cena (com segundos): a do EP004 como está (ver episodios/ep004.md):
  0–3,9 s gancho + fala do Pneuzinho · 3,9–8,1 s "Mas ontem eu tava normal!" / "Gordura não aparece de um dia pro outro" ·
  8,1–10,1 s pista 1 sal/pizza · 10,1–12,9 s pista 2 água · 12,9–15,3 s pista 3 sono/intestino ·
  15,3–18,8 s conclusão + Guia + "MANDA PRA QUEM SE OLHA NO ESPELHO TODO DIA" + "SALVA" + "link na bio" · 18,8–21,5 s loop.
Duração alvo: 21,5 s (vídeo pronto)   · Final em loop: sim (já no vídeo).
Personagens e conflito: Zé (assustado → entende) × Pneuzinho (comemora o "ganho", murcha quando o Zé descobre que é inchaço). Guia só no final.
CTA no vídeo: o que já está no vídeo — pill de compartilhamento "MANDA PRA QUEM SE OLHA NO ESPELHO TODO DIA" + "SALVA" + "link na bio".
Legenda — 1ª linha (palavra-chave buscável): Barriga inchada ou gordura? Como saber a diferença 👇
Legenda — corpo/CTA de comentário (palavra-gatilho): usar EXATAMENTE a legenda de episodios/ep004.md (seção "## Legenda"), que termina com
  "📌 Salva pra lembrar e manda pra quem se assusta com o espelho 😅 Comenta "INCHAÇO" que eu te mando 3 hábitos pra desinchar."
Hashtags (3–5): #barrigainchada #abdomen #inchaço #vidasaudavel #treinoemcasa
Primeiro comentário (fixar): "Quem aí já acordou achando que engordou e era só a pizza de ontem? 🙋 — Pneuzinho"
Formato: REEL (instagramData.type "REEL", showReelOnFeed true — NÃO TRIAL_REEL)   · Horário: 10:00
  Mídia: https://raw.githubusercontent.com/marcobrcr7-tech/10diasparaoabdomen-videos/main/videos/ep004.mp4
  Antes de agendar: getScheduledPosts de 15–16/12 e confirmar que o EP004 de 15/12 está mesmo em ERROR (não duplicar se por acaso já tiver saído).
  Depois de agendar: conferir no getScheduledPosts que o status não é ERROR. No episodios/ep004.md, acrescentar "Republicação: 16/12/2026 10:00, REEL (TRIAL_REEL de 15/12 falhou: conta sem o mínimo de seguidores)". Não criar ep005 hoje.
Não fazer: TRIAL_REEL (bloqueado pelo Instagram até a conta ter mais seguidores — ignorar por enquanto o "alternar dias com TRIAL_REEL" do AGENTE.md);
  criar/renderizar episódio novo ou gastar créditos de voz hoje; mudar legenda, horário ou formato além do indicado;
  prometer "barriga chapada", "desinchar em X horas", abdômen trincado em 10 dias, chá/detox/diurético; tela de título parada.
Experimento do dia (1 variável testada por vez): CTA — compartilhamento ("MANDA PRA QUEM SE OLHA NO ESPELHO TODO DIA") como CTA principal,
  vs. EP003 cujo CTA principal era salvar ("SALVA PRA FAZER DEPOIS"). Mantidos iguais ao EP003: REEL, 10:00, gancho em ação + fala no quadro 0, ~22 s.
  Métrica de sucesso (48 h): ≥ 1 compartilhamento ou salvamento (todos os Reels até agora: 0) e pulo ≤ 50% (EP003 = 44,2%), alcance ≥ 103.
  Obs.: o tema é diferente do EP003 (série numerada exige); não é a variável do teste.
