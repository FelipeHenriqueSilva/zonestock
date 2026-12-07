# Requisitos do MVP

## Requisitos funcionais

| Código | Prioridade | Requisito | Critério de aceite |
|---|---|---|---|
| RF01 | Obrigatório | Cadastrar produto com nome, categoria, custo de compra, preço de venda e estoque mínimo | Produto cadastrado aparece na lista com os valores informados |
| RF02 | Obrigatório | Registrar entrada de mercadoria (quantidade e custo unitário) | Estoque aumenta na quantidade informada |
| RF03 | Obrigatório | Registrar saída por venda e baixar o estoque | Estoque diminui; saída maior que o estoque é bloqueada |
| RF04 | Obrigatório | Avisar e pedir confirmação quando o preço de venda for menor que o custo | Aviso aparece e a venda só é gravada após confirmar |
| RF05 | Desejável | Resumo diário com produtos vendidos e faturamento | Totais coincidem com a soma das saídas do dia |
| RF06 | Desejável | Destacar produtos com estoque igual ou abaixo do mínimo | Produtos em baixa aparecem na lista de reposição |
| RF07 | Obrigatório | Exigir login do dono antes de acessar qualquer tela | Sem login, o acesso redireciona para a entrada |

## Fora do escopo

1. Emissão de nota fiscal e integração fiscal.
2. Integração com maquininhas, Pix e pagamentos online.
3. Controle de vários usuários com permissões por funcionário.

## Requisitos não funcionais (resumo)

- **Segurança:** senhas com hash (PBKDF2 do Django), validação no servidor, ORM com consultas parametrizadas, escape de saída e CSRF.
- **Desempenho:** tela de venda carregando em até 3 segundos em rede móvel simples.
- **Acessibilidade:** botões de no mínimo 44 x 44 px, contraste de 4,5:1, rótulos persistentes e alertas por texto, símbolo e cor.
