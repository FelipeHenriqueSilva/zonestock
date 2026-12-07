# ZoneStock MVP

Controle simples de **preço e estoque** para pequenos comércios, com aviso quando uma venda é feita **abaixo do custo**. O MVP nasceu de um problema real: uma adega e tabacaria de bairro (parceiro piloto, em São Paulo - SP) controla estoque e faturamento em caderno, planilha impressa e WhatsApp, e já chegou a vender um produto por menos do que pagou.

> **Status:** planejamento concluído e protótipo navegável das telas. A implementação (Python + Django) está em andamento.

## Problema e público

- **Problema:** controle manual de estoque e preços, com retrabalho diário e risco de venda no prejuízo.
- **Usuário direto:** o dono do comércio, com pouca familiaridade com sistemas, usando o celular no balcão.
- **Impactados indiretos:** a equipe da loja, os clientes e a comunidade do bairro.
- **ODS:** ODS 8 (Trabalho Decente e Crescimento Econômico), Meta 8.3, apoio a micro e pequenas empresas.

## Funcionalidades do MVP

| Código | Funcionalidade | Prioridade |
|---|---|---|
| RF01 | Cadastrar produto (custo, preço, estoque mínimo) | Obrigatório |
| RF02 | Registrar entrada de mercadoria | Obrigatório |
| RF03 | Registrar saída por venda e baixar estoque | Obrigatório |
| RF04 | Avisar quando o preço de venda é menor que o custo | Obrigatório |
| RF05 | Resumo diário de vendas e faturamento | Desejável |
| RF06 | Destacar produtos com estoque baixo | Desejável |
| RF07 | Login do dono para proteger os dados | Obrigatório |

**Fora do escopo:** nota fiscal, integração com maquininhas/Pix e múltiplos usuários.

## Arquitetura e tecnologias (planejadas)

- Arquitetura monolítica em camadas: apresentação, regras de negócio e persistência.
- **Python 3.12** e **Django 5.2 LTS**; **Bootstrap 5.3** para a interface responsiva.
- Banco de dados: PostgreSQL gerenciado em produção e SQLite no desenvolvimento.
- Entidades: `Produto` e `Movimentacao`. O estoque atual é calculado a partir das movimentações.

## Segurança, desempenho e acessibilidade

- Senhas com hash (PBKDF2 do Django), login obrigatório em todas as telas, validação no servidor, ORM com consultas parametrizadas, escape de saída e CSRF.
- Meta de carregamento da tela de venda em até 3 segundos em rede móvel simples.
- Interface com botões de no mínimo 44 x 44 px, rótulos persistentes, contraste mínimo de 4,5:1 e alertas por texto, símbolo e cor.

## Estrutura do repositório

```
zonestock-mvp/
├── README.md
├── .gitignore
├── prototipo/      # protótipo navegável (HTML) e capturas das 3 telas
└── docs/           # documentação do projeto (a completar)
```

## Protótipo

Abra `prototipo/prototipo_navegavel.html` em um navegador (de preferência no celular ou em largura de 360 px) para percorrer o fluxo: menu inicial, registro de venda e alertas/resultados. Os dados são fictícios.

## Como executar o projeto

_A ser preenchido quando a implementação em Django estiver disponível (criação do ambiente, instalação das dependências, variáveis de ambiente e migrações)._

## Autor

Felipe Henrique da Silva, estudante de Análise e Desenvolvimento de Sistemas.
