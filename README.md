# Pixel Logs

Processador de logs de atendimento que mostra onde um atendente virtual está falhando.

Fiz este projeto para complementar o [mini atendente](https://github.com/michelleegit/mini-atendente), um bot que responde dúvidas da Loja Pixel (uma loja fictícia) e transfere para um humano quando não sabe a resposta. O histórico dessas conversas mostra o que os clientes mais perguntam e, principalmente, o que o bot não conseguiu responder. É isso que o Pixel Logs extrai.

## O problema

Um atendente virtual gera um histórico enorme de mensagens, que pode não caber inteiro na memória. Além disso, os clientes escrevem a mesma dúvida de muitos jeitos diferentes, então contar as perguntas exige agrupar essas variações.

## Como funciona

1. **Normalização:** cada pergunta fica em minúsculas, sem acentos e sem pontuação, para que "QUAL É O PRAZO??" e "qual e o prazo" sejam contadas juntas.
2. **Ordenação externa** (a mesma técnica que estudei em Estrutura de Dados 2):
   - divide o arquivo em blocos que cabem na memória e ordena cada um;
   - intercala os blocos com um heap de mínimo, guardando só uma linha de cada bloco na memória.
3. **Contagem em uma passada:** com o arquivo ordenado pela pergunta, as perguntas iguais ficam lado a lado, e a contagem usa memória constante.
4. **Top N com heap:** um heap de tamanho fixo guarda só as N maiores contagens.
5. **Relatório:** total de mensagens, taxa de transferência para humanos, perguntas mais frequentes e perguntas sem resposta mais frequentes (as candidatas a entrar na FAQ).

## Como rodar

Requer Python 3.

```bash
pip install -r requirements.txt

# gera um arquivo de logs fictícios com 10 mil mensagens
python -m pixel_logs.gerador logs.csv 10000

# gera o relatório com as 5 perguntas mais frequentes
python -m pixel_logs.relatorio logs.csv 5
```

Exemplo de saída:

```
=== Relatório Pixel Logs ===
Mensagens analisadas: 10000
Transferidas para humano: 1532 (15.3%)

Perguntas mais frequentes:
  1. qual e o prazo de entrega — 686
  2. como peco reembolso — 396
  ...

Perguntas sem resposta mais frequentes (candidatas à FAQ):
  1. meu cupom nao funcionou — 331
  2. voces entregam no domingo — 324
  ...
```

## Testes

```bash
pytest -v
```

Além dos testes de cada parte, alguns testes conferem o resultado por caminhos independentes:

- a ordenação externa tem que dar o mesmo resultado que ordenar tudo na memória;
- a contagem tem que bater com uma contagem feita com tabela hash;
- a soma das contagens tem que ser igual ao total de mensagens do arquivo.

Foi esse último teste que revelou um erro na primeira versão da contagem: a última pergunta do arquivo não era contada, porque o total só era registrado quando a pergunta mudava.

## Decisões técnicas

- **Ordenar e contar, em vez de tabela hash.** A tabela hash é mais simples, mas precisa guardar todas as perguntas diferentes na memória. Com texto livre, podem existir milhões de variações. Ordenando primeiro, a contagem usa memória constante.
- **Intercalação de todos os blocos de uma vez.** Mais simples e rápida que a intercalação balanceada em várias passadas, com a condição de abrir um arquivo por bloco ao mesmo tempo. Com milhares de blocos, seria preciso voltar às várias passadas.
- **Heap implementado à mão.** Para aplicar o que estudei. Num projeto de produção, eu usaria o `heapq` do Python.
- **Logs em arquivo.** Com os logs num banco de dados, um `GROUP BY` resolveria a contagem, e o próprio banco usa ordenação externa por dentro quando os dados não cabem na memória.

## Limitações e próximos passos

- O agrupamento é pelo texto: "os produtos têm garantia" e "qual a garantia dos produtos" aparecem separadas. Nas perguntas respondidas, daria para agrupar pelo id da FAQ; nas transferidas, que só têm o texto livre, a evolução seria agrupar por significado, com embeddings.
- Se o objetivo fosse só as perguntas sem resposta, filtrar as transferidas antes de ordenar reduziria bastante o volume.
- O gerador sorteia as perguntas com a mesma chance; dar pesos diferentes deixaria os dados mais parecidos com os reais.
- Gerar o relatório automaticamente e mostrar os indicadores num painel.