# Modelo de dados

## Produto

| Atributo | Tipo | Regras |
|---|---|---|
| id | inteiro, chave primária | gerado automaticamente |
| nome | texto | obrigatório, único |
| categoria | texto | opcional |
| custo_compra | decimal (2 casas) | obrigatório, maior que 0 |
| preco_venda | decimal (2 casas) | obrigatório, maior que 0 |
| estoque_minimo | inteiro | obrigatório, padrão 0 |
| ativo | lógico | padrão verdadeiro |

Um produto com movimentações não é excluído: é marcado como inativo.

## Movimentação

| Atributo | Tipo | Regras |
|---|---|---|
| id | inteiro, chave primária | gerado automaticamente |
| produto | referência a Produto | obrigatória, relação protegida |
| tipo | texto | `entrada` ou `saida` |
| quantidade | inteiro | maior que 0 |
| preco_unitario | decimal (2 casas) | custo pago (entrada) ou preço de venda (saída) |
| data_hora | data e hora | preenchida automaticamente |

Registros gravados não são editados nem apagados: um erro é corrigido com um novo registro.

## Relacionamento

Um produto tem muitas movimentações (1 para N). O estoque atual não é gravado: é calculado como soma das entradas menos a soma das saídas.
