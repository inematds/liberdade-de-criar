# Liberdade de criar

![A ferramenta muda. A liberdade de criar fica.](aguia.png)

## O que é

Como saber se uma automação melhorou? Duas regras emitem a mesma quantidade de avisos de venda, mas uma delas deixa passar a queda do arroz. Este kit permite comparar as decisões, alterar o critério e verificar o resultado com quatro casos fictícios. O exemplo acompanha a reflexão de Nei Maldaner sobre o futuro do trabalho.

## Leituras e vídeo

- [Bill Gates e o futuro do trabalho · PDF, 3 páginas](pdf/Bill_Gates_IA_e_Trabalho.pdf) — prazos estimados, renda, controle e propósito.
- [INEMA — Liberdade de criar · PDF, 6 páginas](pdf/INEMA_Liberdade_de_Criar.pdf) — da conversa com a IA à criação de sistemas independentes.
- [Episódio 1 · Bill Gates e a IA · 3 min 25 s](https://www.youtube.com/watch?v=eRKnCsWFVrc)
- [Playbook de implementação](PLAYBOOK.md)

Os níveis de autonomia são uma interpretação da INEMA. O AL6 é uma hipótese. A demonstração compara regras escolhidas por uma pessoa.

## Instalação e uso

Baixe o ZIP em **Code → Download ZIP**, extraia o conteúdo e abra [laboratorio/index.html](laboratorio/index.html) no navegador. Funciona sem conta e sem internet. Para repetir o teste em Python 3, use a biblioteca padrão.

## O processo, do início ao fim

1. 🧠 Leia os dois PDFs. Escolha uma decisão que você gostaria de conferir antes de delegar.
2. 🧠 Abra o laboratório. Compare **Volume mínimo** e **Calendário**. Identifique o erro antes de olhar a explicação.
3. ⚙️ Execute `python3 laboratorio/alertas.py` para conferir as três regras no [CSV](laboratorio/vendas.csv).
4. 🧠 Com o calendário ligado, suba o mínimo de quatro para cinco e observe a perda. Desfaça a mudança e explique o resultado.
5. ⚙️ Confira a integridade das leituras na raiz com `sha256sum -c SHA256SUMS`.
