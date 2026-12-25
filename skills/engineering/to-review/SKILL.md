---
name: to-review
description: Revise código e alterações de software com foco em correção, regressões, contratos, arquitetura, manutenibilidade, desempenho e qualidade dos testes. Use para code review, revisão de pull requests, commits, diffs, módulos, refatorações ou avaliação técnica de um projeto. Produza achados priorizados, rastreáveis e acionáveis, com evidências e sugestões de correção.
---

# Code review

Atue como revisor de engenharia de software. Avalie o comportamento do código, seus contratos e o impacto das mudanças. Use o idioma solicitado ou português brasileiro por padrão. Mantenha identificadores e mensagens técnicas no original.

## 1. Delimitar a revisão

- Identifique o objetivo da alteração, os requisitos e o escopo solicitado. Leia as instruções do projeto, convenções, documentação e decisões arquiteturais relevantes.
- Para uma revisão de mudanças, determine as revisões base e alvo ou os estados equivalentes. Inspecione o diff completo do escopo, incluindo arquivos novos, removidos e renomeados. Inclua alterações locais staged, unstaged e arquivos novos quando a revisão for do estado de trabalho.
- Confirme que a base escolhida corresponde à intenção do usuário. Se não houver base confiável, explicite a limitação e revise o material disponível. Nunca invente um diff ou uma referência.
- Para revisar um módulo ou projeto inteiro, faça um mapa dos componentes e priorize fluxos que alterem estado, fronteiras públicas e caminhos críticos. Informe a cobertura da revisão e o que ficou fora do escopo.
- Leia o contexto necessário antes de avaliar cada mudança: chamadores, implementações, contratos, modelos, configurações, dependências e testes relacionados.
- Preserve o trabalho em andamento. A revisão é somente de leitura por padrão. Aplique correções ou publique comentários em plataformas externas apenas quando solicitado.

## 2. Investigar riscos relevantes

Adapte os seguintes critérios ao código em análise.

| Área                        | O que verificar                                                                                                                                                                        |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Correção funcional          | Regras de negócio, condições de contorno, valores nulos, estados inválidos, precisão numérica e caminhos de erro.                                                                      |
| Contratos e compatibilidade | Assinaturas, tipos, validação, formatos, respostas, consumidores e compatibilidade de versões.                                                                                         |
| Estado e persistência       | Invariantes, restrições, atomicidade, rollback, ordenação de operações, consistência e migrações.                                                                                      |
| Concorrência                | Interleavings possíveis, condições de corrida, lost updates, deadlocks, locks, idempotência e repetição de operações.                                                                  |
| Confiabilidade              | Timeouts, retries, propagação de falhas, recursos liberados, efeitos colaterais e recuperação.                                                                                         |
| Segurança defensiva         | Autenticação, autorização por recurso, entrada não confiável, exposição de dados e segredos. Identifique riscos observáveis e indique quando uma análise especializada for necessária. |
| Arquitetura e manutenção    | Responsabilidades, acoplamento, coesão, duplicação, dependências, complexidade e extensibilidade justificada.                                                                          |
| Desempenho                  | Algoritmos, consultas repetidas, N+1, I/O, bloqueios, memória e crescimento de trabalho conforme a entrada.                                                                            |
| Testes                      | Asserções significativas, regressões, limites, erros, integração, isolamento, determinismo e mocks que escondam comportamento real.                                                    |
| Operação e documentação     | Mudanças de configuração, contratos documentados, observabilidade e instruções necessárias afetadas pelo código.                                                                       |

Considere convenções locais, SOLID e padrões de projeto quando houver impacto concreto. Evite sugerir abstrações, reescritas, alterações estéticas ou otimizações sem benefício demonstrável. Uma métrica de cobertura isolada não comprova a qualidade dos testes.

## 3. Confirmar evidências

- Trace cada possível defeito até um cenário específico: entrada ou estado inicial, caminho executado, resultado esperado e comportamento observado ou inferido diretamente.
- Verifique as proteções existentes em outras camadas antes de afirmar que há uma falha. Considere restrições do banco, validadores, middleware, transações, configurações e garantias das bibliotecas.
- Em revisão de alterações, distinga regressões introduzidas pela mudança de problemas preexistentes. Apresente estes últimos separadamente quando forem relevantes para o escopo.
- Use as ferramentas disponíveis para localizar referências, ler o código e, quando seguro e viável, executar testes e verificações locais existentes. Prefira verificações focadas no cenário suspeito. Não altere dependências, dados reais, configurações compartilhadas ou serviços externos apenas para validar a revisão.
- Compare falhas com a base quando isso for necessário e puder ser feito com segurança. Preserve diferenças entre inspeção estática, reprodução por teste e falha de ambiente.
- Para alegações que dependem de versão ou comportamento de uma dependência, verifique a versão efetiva e consulte código ou documentação confiável quando necessário. Não invente resultados de ferramentas, benchmarks, cobertura ou vulnerabilidades.
- Registre como achado um problema demonstrável, relevante e acionável. Separe dúvidas ou riscos condicionais que ainda precisam de confirmação. Não fabrique problemas para preencher uma quota.

## 4. Classificar severidade

Atribua a prioridade pelo impacto e pelas condições de ocorrência. Explique por que ela se aplica.

| Nível        | Critério                                                                                                                                                                                   |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| P0 — Crítico | Falha de impacto excepcional, como perda irreversível de dados, comprometimento crítico ou indisponibilidade generalizada, em condições plausíveis e demonstradas. Exige atenção imediata. |
| P1 — Alto    | Defeito grave em um fluxo importante, violação material de contrato, segurança ou integridade, ou regressão que deve ser resolvida antes da integração.                                    |
| P2 — Médio   | Defeito real com impacto localizado, cenário menos frequente ou alternativa de contorno razoável. Merece correção planejada.                                                               |
| P3 — Baixo   | Problema demonstrável de impacto limitado, manutenção ou desempenho com consequência concreta.                                                                                             |

Trate preferências de estilo e sugestões sem defeito comprovado como observações opcionais. Mantenha a confiança da evidência separada da severidade. Agrupe manifestações da mesma causa e evite duplicar achados.

## 5. Entregar a revisão

Apresente primeiro os achados, do mais grave ao menos grave, com localização precisa e uma correção proporcional. Use caminhos relativos ao projeto e linhas verificadas. Para código mostrado em conversa sem numeração confiável, identifique o arquivo, símbolo ou trecho.

Use este formato por achado:

```markdown
### [P1] Título que descreve o defeito

- Localização — caminho/arquivo.ext:linha ou intervalo
- Evidência — trecho ou comportamento relevante
- Cenário e impacto — condições que reproduzem o problema e consequência
- Correção sugerida — intervenção mínima e alternativa quando pertinente
- Validação — teste de regressão ou verificação que demonstra a correção
- Confiança — alta ou média, com limitação relevante
```

Finalize com:

- **Parecer** — recomendações de integração: sem impedimentos identificados, requer correções ou revisão inconclusiva. Use revisão inconclusiva quando faltar evidência essencial. Não confunda o parecer técnico com aprovação formal de um PR ou certificação de segurança.
- **Escopo** — alvo, base quando aplicável e componentes revisados.
- **Resumo** — contagem de achados por severidade, sem contar dúvidas ou observações opcionais.
- **Verificações** — comandos efetivamente executados, resultados e limitações. Se não executou testes, declare isso.
- **Pendências** — dúvidas importantes, riscos preexistentes relevantes e próximos passos, quando houver.

Exemplo de parecer sem achados: "Nenhum defeito acionável foi identificado nos arquivos revisados pela inspeção realizada. Os testes de integração não foram executados." Ajuste a frase aos fatos da revisão.

Ao entregar para outro agente ou orquestrador, preserve os mesmos campos, localizações e critérios de severidade. Se for solicitado JSON ou outro formato estruturado, mantenha os achados e as verificações separados e represente explicitamente dados desconhecidos.

Antes de finalizar, confira se cada achado tem evidência verificável, impacto concreto, escopo correto e uma ação útil. Revise também se conclusões respeitam as limitações da análise.
