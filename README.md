# Liberdade de criar

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Liberdade de criar](guia/assets/banner.jpg)](https://inematds.github.io/liberdade-de-criar/guia/)

![A ferramenta muda. A liberdade de criar fica.](aguia.png)

## O que é

Como saber se uma automação melhorou? Duas regras emitem a mesma quantidade de avisos de venda, mas uma delas deixa passar a queda do arroz. Este kit permite comparar as decisões, alterar o critério e verificar o resultado com quatro casos fictícios. O exemplo acompanha a reflexão de Nei Maldaner sobre o futuro do trabalho.

Você quer usar a IA sem perder o poder de decidir como o trabalho é feito, de conferir o resultado e de trocar de ferramenta. Este kit traz duas leituras em PDF (o que Bill Gates disse sobre IA e trabalho na entrevista ao Decoder, e a visão de Nei Maldaner), um laboratório no navegador com quatro lojas fictícias e três regras de alerta, e um playbook para repetir o teste com a sua planilha. É para ler e experimentar, sem conta e sem custo.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/liberdade-de-criar/guia/**

## Leituras e vídeo

- [Bill Gates e o futuro do trabalho · PDF, 3 páginas](pdf/Bill_Gates_IA_e_Trabalho.pdf) — prazos estimados, renda, controle e propósito.
- [INEMA — Liberdade de criar · PDF, 6 páginas](pdf/INEMA_Liberdade_de_Criar.pdf) — da conversa com a IA à criação de sistemas independentes.
- [Episódio 1 · Bill Gates e a IA · 3 min 25 s](https://www.youtube.com/watch?v=eRKnCsWFVrc)
- [Episódio 2 · Como manter sua independência com a IA · 4 min 20 s](https://www.youtube.com/watch?v=_gE0Xv9NQQU)
- [Playbook de implementação](PLAYBOOK.md)

Os prazos citados são estimativas de Bill Gates na entrevista a Nilay Patel no Decoder (The Verge). Os níveis de autonomia são uma interpretação da INEMA. O AL6 é uma hipótese. A demonstração compara regras escolhidas por uma pessoa.

## Instalação e uso

Baixe o ZIP em **Code → Download ZIP**, extraia o conteúdo e abra [laboratorio/index.html](laboratorio/index.html) no navegador. Funciona sem conta e sem internet. Para repetir o teste em Python 3, use a biblioteca padrão.

## O processo, do início ao fim

1. 🧠 Leia os dois PDFs. Escolha uma decisão que você gostaria de conferir antes de delegar.
2. 🧠 Abra o laboratório. Compare **Volume mínimo** e **Calendário**. Identifique o erro antes de olhar a explicação.
3. ⚙️ Execute `python3 laboratorio/alertas.py` para conferir as três regras no [CSV](laboratorio/vendas.csv).
4. 🧠 Com o calendário ligado, suba o mínimo de quatro para cinco e observe a perda. Desfaça a mudança e explique o resultado.
5. ⚙️ Confira a integridade das leituras na raiz com `sha256sum -c SHA256SUMS`.

## Instalação técnica

- **Pré-requisitos:** navegador; Python 3 (só biblioteca padrão) para o teste em linha de comando.
- **Arquivos:** `laboratorio/index.html` (laboratório offline, com os quatro casos embutidos), `laboratorio/vendas.csv` (dados fictícios), `laboratorio/alertas.py` (compara as três regras), `pdf/` (as duas leituras originais, em português), `SHA256SUMS` (somas dos PDFs), `guia/` (página do guia em PT, `en/` e `es/`).
- **Teste:** `python3 laboratorio/alertas.py` deve imprimir `Original • Café, Pão, Arroz` (1 falso, 0 perda), `Volume mínimo • Café, Pão` (1 falso, 1 perda) e `Com calendário • Café, Arroz` (0 falso, 0 perda). `sha256sum -c SHA256SUMS` confere os PDFs.
