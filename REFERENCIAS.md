# Referências do GitHub para o canal

Pesquisa feita em 15/12/2026. A ideia não é copiar projetos inteiros, e sim aprender conceitos, comparar fluxos reais e criar exemplos próprios, simples e em português para os vídeos.

## Referências principais

### InvenTree — inventree/InvenTree
- Link: https://github.com/inventree/InvenTree
- Licença: MIT
- Uso no canal: referência de sistema completo de controle de estoque, cadastro de itens, locais, movimentações, rastreabilidade e API.
- Conteúdos possíveis: “o que um sistema de estoque precisa ter”, tour conceitual, diferença entre planilha e sistema, SKU/local/lote.

### OCA Stock Logistics Warehouse — OCA/stock-logistics-warehouse
- Link: https://github.com/OCA/stock-logistics-warehouse
- Licença: AGPL-3.0
- Uso no canal: referência de processos reais de armazém no Odoo: inventário, divergência, justificativa, bloqueio de endereço, quarentena, volume e regras de armazenagem.
- Cuidado: não copiar código para o nosso repositório sem cumprir a AGPL; usar como estudo de processo e pauta.

### OCA Stock Logistics Barcode — OCA/stock-logistics-barcode
- Link: https://github.com/OCA/stock-logistics-barcode
- Licença: AGPL-3.0
- Uso no canal: referência para conteúdos de código de barras, conferência, separação e expedição.
- Cuidado: mesmo cuidado de licença acima.

### Inventory Stochastic — samirsaci/inventory-stochastic
- Link: https://github.com/samirsaci/inventory-stochastic
- Licença: não localizada no repositório na data da pesquisa
- Uso no canal: inspiração conceitual para estoque de segurança, nível de serviço, ruptura e simulação de demanda.
- Cuidado: não copiar código/texto; criar simulação própria e citar a referência quando o tema for apresentado.

### Inventory Periodic — samirsaci/inventory-periodic
- Link: https://github.com/samirsaci/inventory-periodic
- Licença: não localizada no repositório na data da pesquisa
- Uso no canal: inspiração conceitual para revisão periódica e política de reposição.
- Cuidado: não copiar código/texto.

### Multi-criteria ABC Segmentation — dwoo-work/multi-criteria-abc-segmentation
- Link: https://github.com/dwoo-work/multi-criteria-abc-segmentation
- Licença: não localizada no repositório na data da pesquisa
- Uso no canal: inspiração para curva ABC, classificação de itens e matriz de Kraljic.
- Cuidado: não copiar código/texto; implementar a curva ABC do zero nos exemplos do canal.

## Bibliotecas para usar nos exemplos

### pandas — pandas-dev/pandas
- Link: https://github.com/pandas-dev/pandas
- Uso: ler CSV/Excel, agrupar movimentações, calcular saldo, giro e relatórios.

### python-barcode — WhyNotHugo/python-barcode
- Link: https://github.com/WhyNotHugo/python-barcode
- Licença: MIT
- Uso: gerar etiquetas com código de barras para produtos e endereços do almoxarifado.

### python-qrcode — lincolnloop/python-qrcode
- Link: https://github.com/lincolnloop/python-qrcode
- Uso: gerar QR Codes para SKU, endereço de armazenagem e conferência.

## Regra de uso no canal

1. Preferir exemplos originais, curtos e didáticos.
2. Citar a referência na descrição quando um conceito vier de um projeto aberto.
3. Só reutilizar código quando a licença permitir e mantendo os avisos exigidos.
4. Não copiar código de repositório sem licença clara.
5. Transformar cada referência em problema prático: estoque mínimo, inventário, curva ABC, etiqueta, relatório ou automação.
