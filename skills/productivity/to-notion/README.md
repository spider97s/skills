# to-notion

Organize tarefas, projetos, estudos e rotinas no Notion a partir da estrutura do seu workspace. A skill orienta o agente a consultar registros, planejar o trabalho, aplicar mudanças solicitadas e verificar o resultado.

> Use $to-notion para revisar minha caixa de entrada e montar o planejamento da próxima semana. Sugira prioridades e blocos de tempo considerando meus compromissos. Entregue o plano para revisão.

Você recebe as prioridades, as próximas ações, os bloqueios e uma distribuição de tempo compatível com a disponibilidade informada. A solicitação acima gera uma proposta para revisão.

## Requisitos e acionamento

- Tenha um agente que possa ler o [SKILL.md](SKILL.md) ou carregar a skill pelo nome. Use `$to-notion` em um agente que reconheça esse acionamento ou peça que ele leia o arquivo a partir da raiz do checkout, em `skills/productivity/to-notion/SKILL.md`. O [manifesto do agente](agents/openai.yaml) também permite acionamento implícito em ambientes que respeitem essa configuração.
- Para consultar ou modificar o workspace, disponibilize uma integração, conector, servidor MCP ou outro acesso ao Notion com as permissões necessárias. Informe o destino e o objetivo, por exemplo pelo nome ou link da página ou base. Mantenha credenciais fora das páginas e da conversa.
- Informe o período, os compromissos e a disponibilidade quando forem relevantes para o plano. O agente usa o idioma, o fuso horário, a nomenclatura e o método de organização do usuário. O idioma padrão é português brasileiro.

A skill consiste em instruções para o agente. O pacote contém o manifesto de interface e um [ícone](assets/icon.svg), sem scripts, referências complementares ou exemplos externos ao pacote.

## Métodos de organização

| Método | Aplicação |
| --- | --- |
| GTD | Capturar demandas, esclarecer quais são acionáveis, organizar os itens, revisar pendências e executar próximas ações. |
| PARA | Classificar conhecimento em projetos, áreas de responsabilidade contínua, recursos e arquivo. |
| Kanban | Visualizar o trabalho por status e limitar o número de atividades simultâneas. |
| Blocos de tempo | Alocar atividades conforme compromissos, duração estimada e disponibilidade, com margem para imprevistos. |

O agente pode combinar métodos e aproveitar as bases, propriedades, categorias, status, templates e relações que já existem. Ao modelar um fluxo, pode vincular tarefas a projetos e áreas, organizar notas e recursos por assunto ou origem, registrar estudos e hábitos e acompanhar metas por indicador, valor inicial, alvo, prazo e progresso.

## Fluxos e resultados esperados

| Solicitação de exemplo | Resultado esperado |
| --- | --- |
| “Use $to-notion para consultar a caixa de entrada e propor próximas ações para o projeto fictício Atlas.” | Demandas esclarecidas, tarefas com verbo e resultado concreto, contexto de origem preservado e prioridades baseadas em impacto, urgência, dependências, custo de atraso e compromissos. |
| “Use $to-notion para planejar meu dia com base na agenda e nas tarefas abertas.” | Lista ordenada ou blocos realistas, com poucas prioridades, margem para imprevistos e indicação do que pode ser adiado. Prazo real, data planejada e esforço estimado aparecem com seus respectivos significados. |
| “Use $to-notion para revisar minha semana e identificar projetos sem próxima ação.” | Comparação das tarefas concluídas, pendentes, atrasadas e bloqueadas com as prioridades anteriores, seguida de ajustes propostos e registro de decisões. A revisão pode usar métricas verificáveis, como pendências vencidas e progresso de metas. |
| “Use $to-notion para preparar um plano de estudos de Estatística com prática ativa e repetição espaçada.” | Sessões com objetivo, conteúdo, fontes, atividade prática, evidência de aprendizagem e revisão. As notas podem incluir resumo próprio e ligação com a disciplina ou o projeto. |
| “Use $to-notion para criar um painel na página Planejamento com ações de hoje, prazos e projetos ativos, usando minhas bases existentes.” | Painel com as seções solicitadas, usando visualizações da mesma base quando a integração permitir. Templates podem separar conteúdo fixo de campos preenchidos em cada uso e incluir objetivos, referências, próximos passos e critérios de conclusão. |
| “Use $to-notion para registrar o hábito de leitura semanal e configurar recorrência se a integração oferecer esse recurso.” | Registro com objetivo e frequência. Quando solicitada e suportada, a recorrência respeita o fuso e a regra de criação de ocorrências. O agente só informa lembretes cuja configuração tenha sido confirmada. |

## Limites e verificação

- A integração determina quais operações estão disponíveis, incluindo visualizações ligadas, filtros, agrupamentos, fórmulas, rollups, templates nativos, recorrência e automações. O agente oferece a alternativa funcional mais próxima e informa a configuração que faltar. Sem acesso ao Notion, pode entregar um plano, Markdown para páginas ou CSV para registros, com instruções para completar manualmente o que o formato não transportar.
- Antes de escrever, o agente resolve ambiguidades de destino, consulta o esquema e os valores permitidos, identifica relações e procura registros existentes. Atualiza correspondências inequívocas, cria apenas itens novos e preserva o restante do conteúdo. Marca tarefas como concluídas mediante confirmação ou evidência observável.
- Criações e atualizações rotineiras seguem o escopo solicitado. Exclusão, arquivamento em massa, movimentação de grandes conjuntos, alterações de permissão, remoção de propriedades com dados e publicação externa exigem autorização específica.
- Em operações múltiplas, o agente verifica o resultado por item. Após erro ou timeout, confere o que foi aplicado antes de repetir. O resumo de entrega inclui links verificáveis quando disponíveis, prioridades, prazos, bloqueios e alterações confirmadas ou parciais. Em entregas estruturadas para outro agente, pode preservar identificadores, datas, dependências, prioridade e origem.
