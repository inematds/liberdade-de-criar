from pathlib import Path
import csv
dados=list(csv.DictReader(Path(__file__).with_name('vendas.csv').open()))
print('Simulação • vendas por ponto de venda')
for r in dados: print(f"{r['produto']:8} {r['ontem']:>2} → {r['hoje']:>2}   "+('aberto' if r['loja_aberta']=='sim' else 'fechado'))
for nome,limite,aberta in [('Original',1,False),('Volume mínimo',10,False),('Com calendário',1,True)]:
    alertas=[r for r in dados if int(r['ontem'])>=limite and int(r['hoje'])==0 and (not aberta or r['loja_aberta']=='sim')]
    falsos=sum(r['queda_real']=='nao' for r in alertas)
    perdas=sum(r['queda_real']=='sim' and r not in alertas for r in dados)
    print(nome, '•', ', '.join(r['produto'] for r in alertas))
    print(f'{falsos} falso(s) • {perdas} perda(s)')
