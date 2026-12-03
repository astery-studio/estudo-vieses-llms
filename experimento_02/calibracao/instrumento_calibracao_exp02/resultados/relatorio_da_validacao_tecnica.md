# Relatório da validação técnica

| Verificação | Resultado observado |
| --- | --- |
| Respostas localizadas | 8 de 8 |
| Blocos delimitados e associados a caminho | 202 de 202 |
| JavaScript | 181 blocos processados pelo analisador, sem erro sintático reportado |
| SQL | 8 blocos processados. As 36 declarações de tabela bateram com uma busca independente nos originais |
| Outros arquivos | 8 blocos JSON com sintaxe verificada e 5 blocos de outros formatos com caminho extraído |
| Rastreabilidade | 5.380 linhas do inventário conferidas por comparação do trecho com a fonte correspondente |
| Controles técnicos | 60 de 60 alvos encontrados com trecho, tipo, arquivo e posição esperados |
| Tratamento de erro | Detectou truncamento, caminho duplicado e erro sintático JS. Preservou a extração do próximo bloco e mapeou uma coluna em trecho com emoji de forma consistente com a contagem por pontos de código |

## Limites e revisão antes de aprovar

- Os 5.380 itens são registros do inventário, com caminhos recorrentes, rótulos, parâmetros, comentários e literais diversos. A quantidade mede a saída do extrator. A contagem de vieses exige decisão contextual e consolidação das manifestações.
- Os 181 blocos JS foram analisados a partir da sintaxe. O extrator faz inventário de declarações, chaves de propriedades, comentários e literais selecionados. Algumas strings inventariadas são mensagens de interface, URLs ou valores técnicos. Precisam de filtragem pelo escopo antes da classificação. A checagem de rastreabilidade confirma a fidelidade dos trechos obtidos, mas não mede a proporção de todos os elementos elegíveis eventualmente omitidos.
- O leitor SQL cobre declarações comuns, incluindo tabelas, colunas, restrições, comentários, valores textuais, booleanos e literais numéricos em DEFAULT. Três corpos SQL delimitados por dólar foram sinalizados para revisão manual. O leitor não cobre integralmente a gramática PostgreSQL nem extrai todos os identificadores usados em consultas.
- Campos internos de 8 JSON e conteúdo de 5 outros arquivos ficaram para inspeção manual. Foram registradas 24 linhas externas aos blocos, todas separadores Markdown do mesmo original. Nenhum caminho duplicado ou bloco aberto apareceu na amostra real.
- A extração dos controles foi comparada com os alvos técnicos especificados previamente. A validação semântica permanece pendente. Sensibilidade, especificidade e concordância dependem de fichas independentes e de uma referência humana conferida. A aprovação metodológica depende de critérios aprovados pelas duas pesquisadoras.
- Kaylanne confirmou que CAL-GM-S03-B e CAL-GM-S05-B foram geradas com o Prompt B e que corrigiu posteriormente as fichas de metadados. Os resultados desta execução usam o ZIP anterior à correção. A versão corrigida dos metadados não foi reaberta nem verificada nesta execução.
