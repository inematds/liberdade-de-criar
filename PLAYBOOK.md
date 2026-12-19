# Da planilha ao alerta que você consegue conferir

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

O objetivo é comparar as decisões de uma rotina com casos já conhecidos e impedir que uma redução de avisos esconda uma falha. Use um navegador e Python 3. Testado em Linux, sem serviços externos ou custo de execução em nuvem.

```text
Vendas de ontem e hoje → mínimo → calendário → avisos
                                                 ↓
Casos conhecidos ────────────────────────→ comparação
```

## 1. Registre a referência

Em uma pasta vazia, crie a subpasta `laboratorio`. Salve nela [vendas.csv](laboratorio/vendas.csv), codificado em UTF-8. Cada linha é um ponto de venda distinto. Antes de ajustar o critério, marque as quedas reais com base em uma revisão humana. No exemplo, café e arroz precisam de aviso. O pão pertence à loja fechada.

## 2. Reproduza a decisão

Salve [alertas.py](laboratorio/alertas.py) ao lado dos dados. Na raiz rode `python3 laboratorio/alertas.py`. Se o arquivo de vendas não for encontrado, confira se os dois estão na mesma pasta.

| Regra | Alertas | Falsos | Perdas |
|---|---|---:|---:|
| Inicial | Café, pão e arroz | 1 | 0 |
| Mínimo de dez | Café e pão | 1 | 1 |
| Calendário | Café e arroz | 0 | 0 |

## 3. Procure o ponto de falha

Salve [index.html](laboratorio/index.html) na mesma pasta e abra no navegador. A página inclui os quatro casos para funcionar offline. Alterar o CSV afeta apenas o teste Python. Use o calendário e compare mínimos de 4 e 5. Para voltar ao início, pressione Regra inicial.

## 4. Faça uma experiência independente

Pedido para um agente de programação

> Leia os quatro casos e proponha um quinto em que uma loja aberta esteja com estoque esgotado. Separe a falta de estoque de um erro de leitura. Mostre qual decisão requer revisão humana e escreva um teste que falhe se a venda ausente for tratada como zero. Não envie alertas reais.

Repita com uma amostra separada e registre tempo de revisão, falsos alarmes e perdas. Antes de automatizar o envio, combine com a equipe quem pode interrompê-lo. Guarde os dados e a regra anterior para voltar atrás. Este kit roda sob demanda e não agenda envios.
