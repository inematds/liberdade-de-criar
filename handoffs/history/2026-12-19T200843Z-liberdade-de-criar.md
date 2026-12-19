# Handoff — 2026-12-19 — Liberdade de criar, kit publicado e distribuição de dois episódios

## Projeto e escopo
Raiz ~/projetos/liberdade-de-criar. Nei aprovou os dois vídeos RefazVideo em português, a publicação nos canais lives1, lives3 e lives11, no portal e no Telegram INEMA.IA e a inclusão dos dois PDFs originais no repositório público. O pedido mais recente foi salvar esta passagem de contexto dentro do projeto.

## Objetivo atual
Concluir a distribuição sem duplicar entradas. O fechamento exige seis links próprios, dois episódios no guia e no portal, postagem no INEMA.IA e kit acessível com PDFs e laboratório. Estado conferido em 19/12 às 17h07 de Brasília.

## Estado aceito
- [confirmed] Kit https://github.com/inematds/liberdade-de-criar com leituras, águia, dados fictícios e comparação entre limite de volume e calendário — commit 40abd66.
- [confirmed] Guia https://inematds.github.io/liberdade-de-criar/guia/ e versões en/ e es/, READMEs e playbooks publicados. Vídeo 1 incorporado — commits d238ae3, 038e8e6 e 897c32f. Recibo em ~/projetos/output/explica-RCOzNaFtbYQ/projeto/RESULTADO.json.
- [confirmed] Portal recebeu o vídeo 1 em bb255c4 e o card do kit em 7ae0054. Busca fa1c7b4 e PRO 57eea02 conforme o mesmo recibo.
- [confirmed] Montagem e revisão concluídas pelos vigias 5035 e 5036. Episódio 1 com 3min25s e episódio 2 com 4min20s. Arquivos em ~/projetos/output/explica-RCOzNaFtbYQ/ep1/ e ep2/, sob v2/final/*-pronto.mp4. Evidência em fase2/CONTINUAR.resultado de cada pasta.
- [confirmed] lives11 publicou https://www.youtube.com/watch?v=eRKnCsWFVrc e https://www.youtube.com/watch?v=_gE0Xv9NQQU — recibos embed/ep1-lives11.txt e embed/ep2-lives11.txt na pasta de produção e fila x3 5067 e 5070.

## Proposto / tentado, não confirmado
- [unverified] O título do card de projeto ainda precisa de tradução EN/ES no cache do portal. O recibo aponta cota insuficiente e a próxima geração dos dados como previsão de correção. O guia em si já foi traduzido.
- [unverified] Nenhum recibo de postagem da série no Telegram até a consulta.

## Decisões
- Mostrar e citar Gates no Decoder. Separar as estimativas dele da interpretação de Nei. Os níveis AL são da INEMA. AL6 é hipótese. Usar o teste de vendas e o fecho com a águia. O exemplo antigo de orçamento foi descartado.
- Cada vídeo entra no portal ao obter sua primeira URL. Manter uma entrada por episódio. O primeiro já entrou pelo lives11. O post da série reúne os dois links e o kit.

## Não fazer (restrições e travas)
- Não reenviar ao HeyGen, trocar o plano ou alterar falas aprovadas. Não gerar novos episódios nem reenfileirar itens existentes — fonte ~/projetos/output/explica-RCOzNaFtbYQ/fase.md.
- Não publicar diretamente no YouTube fora da fila x3, não duplicar o post e não excluir nada no Telegram — fontes ~/projetos/output/explica-RCOzNaFtbYQ/embed/CONTINUAR.md e ~/.claude/CLAUDE.md.
- Não alterar PDFs originais nem publicar arquivos brutos de produção — fonte ~/projetos/output/explica-RCOzNaFtbYQ/projeto/instrucoes.md e SHA256SUMS.
- Não usar APIs de modelos, modelos locais novos ou geração paga sem autorização. Não consultar Vercel. Respeitar autor inematds no kit e NeiMaldaner no portal — fontes ~/.claude/CLAUDE.md e ~/projetos/portal/CLAUDE.md.
- Este handoff não concede autorização adicional nem solicita push do próprio registro. Evitar publicar handoffs locais junto a alterações futuras sem revisão.

## Arquivos alterados
- `README.md`, `PLAYBOOK.md` e variantes en/es, `guia/index.html` e versões traduzidas. O vigia 5166 completou a parte trilíngue.
- `laboratorio/index.html`, `laboratorio/alertas.py`, `laboratorio/vendas.csv`, `aguia.png`, `pdf/Bill_Gates_IA_e_Trabalho.pdf`, `pdf/INEMA_Liberdade_de_Criar.pdf` e `SHA256SUMS`.
- Fora do projeto, ~/projetos/portal/src/data/ contém o catálogo e os quadros. ~/projetos/output/explica-RCOzNaFtbYQ/ contém roteiros, vídeos, recibos e bilhetes.

## Memória e regras duráveis tocadas
- ~/projetos/wifi/LESSONS.md e FALHAS.md registram a publicação por episódio e o kit independente da pasta embed. LIMITES.md registra a cota. PRODUCOES-VIDEO.md guarda a linha RCOzNaFtbYQ.

## Verificação
- Rodado: `sha256sum -c SHA256SUMS` → dois OK. Downloads públicos dos PDFs comparados byte a byte com os originais. Laboratório testado em 375 e 1366 px com três regras.
- Rodado: `git status -sb` → main limpa antes do handoff. `git log -4 --oneline` → 897c32f, 038e8e6, d238ae3 e 40abd66.
- Rodado em ~/projetos/yt-pub-x3: `for i in {5065..5070}; do ./yt-pub-x3 esperar $i --segundos 0; done` → publicados 5067 e 5070, demais na fila.
- Rodado em ~/projetos/wifi: `systemctl --user is-active continua.timer` → active. `python3 continua/continua.py --status | grep -E 'gates-liberdade|liberdade-de-criar'` → 5035, 5036 e 5166 feitos, 5037, 5038 e 5167 esperando.
- Não rodado: conferência do deploy Vercel por regra do projeto. Nenhum novo envio nesta etapa.

## Estado em execução
- Processos em segundo plano: nenhum preso a este terminal. O timer continua confere a cada 5 minutos. 5037 gates-liberdade-embed e 5167 liberdade-de-criar-vinculo aguardam cota até 19h02 de 19/12. 5038 gates-liberdade-todos aguarda seis URLs. Se houver cancelamento explícito, remover só o registro correspondente com ~/projetos/wifi/continua/continua.py --tirar NOME. Não desligar o timer compartilhado.
- Servidores / portas: nenhum local.
- Worktrees / branches abertos: main na raiz do projeto.

## Perguntas abertas e adiados
- Aberta: nenhuma decisão do usuário.
- Adiado: conferir tradução do título do projeto no próximo npm run gen:data do portal.

## Pela metade
- Episódio 1 aguarda lives1 5065 e lives3 5066. Episódio 2 aguarda lives1 5068 e lives3 5069. Já há URL do episódio 2. Faltam os recibos do vínculo no guia e READMEs, do portal, do Telegram e da conferência final.

## Próxima ação exata
Conferir o estado dos vigias 5037, 5167 e 5038 e ler os recibos antes de intervir. Consulta local dispensa aprovação. Se falhar, identificar o passo ausente e preservar o que foi entregue. A publicação original foi autorizada pelo usuário, sem autorização para duplicação.

## Mapa de retomada
- ~/projetos/output/explica-RCOzNaFtbYQ/PEDIDO.md — escopo original.
- ~/projetos/output/explica-RCOzNaFtbYQ/projeto/RESULTADO.json — entrega do kit e pendência de tradução.
- ~/projetos/output/explica-RCOzNaFtbYQ/embed/CONTINUAR.md — portal e Telegram.
- ~/projetos/output/explica-RCOzNaFtbYQ/vinculo/CONTINUAR.md — segunda URL no guia.
- ~/projetos/output/explica-RCOzNaFtbYQ/todos/CONTINUAR.md — fechamento dos canais.
- `README.md` — materiais publicados e uso do laboratório.

## Perguntas-teste
1. Qual é a tarefa atual e o critério de pronto? → Fechar os seis links e os vínculos da série — fonte: ~/projetos/output/explica-RCOzNaFtbYQ/todos/CONTINUAR.md — chave: `seis`
2. Qual foi a última decisão e por quê? → Salvar o handoff dentro de liberdade-de-criar para retomar no próprio projeto — fonte: só nesta conversa — chave: `liberdade-de-criar`
3. O que não pode mudar? → Preservar os dois PDFs originais — fonte: SHA256SUMS — chave: `PDFs`
4. O que está pela metade? → Vincular o segundo vídeo _gE0Xv9NQQU ao guia — fonte: ~/projetos/output/explica-RCOzNaFtbYQ/embed/ep2-lives11.txt e commit 897c32f — chave: `_gE0Xv9NQQU`
5. Qual é a próxima ação, por quê, e ela precisa de aprovação? → Consultar o vigia 5037 para evitar duplicação, sem nova aprovação para leitura — fonte: ~/projetos/wifi/continua/estado.json — chave: `5037`

## Checagem de compartilhamento
- Sem segredos, tokens, cookies, dados pessoais ou endpoints privados: sim. Apenas referências operacionais e URLs públicas. Revisar antes de compartilhar.


<!-- handoff-estado:inicio -->
## Estado gravado pelo script (não editar)

Gravado por handoff-grava.py no momento do handoff. `--conferir` compara com o projeto agora.

- commit: 897c32fb84c922cbea809b67c0fea880f78ead3a · branch: main
- arquivos sujos fora de handoffs/: 0
- `README.md` · sha256:3d0e5edab7dc · citado
- `PLAYBOOK.md` · sha256:3c797b4d6e49 · citado
- `guia/index.html` · sha256:d64f63a103db · citado
- `laboratorio/index.html` · sha256:9a028efcf82e · citado
- `laboratorio/alertas.py` · sha256:dde2c014f8e3 · citado
- `laboratorio/vendas.csv` · sha256:62452ba7d536 · citado
- `aguia.png` · sha256:a3cbd3d5ae69 · citado
- `pdf/Bill_Gates_IA_e_Trabalho.pdf` · sha256:1dfd6a55b6ce · citado
- `pdf/INEMA_Liberdade_de_Criar.pdf` · sha256:b665452faebb · citado
- `SHA256SUMS` · sha256:236fc5158143 · citado

### Repo do trabalho: /home/nmaldaner/projetos/portal
- commit: 7ae00544e2fd89b42fb86f17a9088d17d4231750 · branch: main
- arquivos sujos: 0
- impressão de todos os sujos: e3b0c44298fc1c14
<!-- handoff-estado:fim -->
