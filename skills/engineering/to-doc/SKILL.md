---
name: to-doc
description: Cria, revisa e atualiza README.md e documentação técnica de projetos de software a partir do código. Use para pedidos como “documente este projeto”, “melhore o readme”, “atualize os docs deste PR” ou “escreva um guia de instalação, API, arquitetura, testes ou CI/CD”.
---

# Documentar um projeto de software

Escreva para alguém que acaba de abrir o projeto. Adote o idioma solicitado, preserve o idioma do documento existente em atualizações e use português brasileiro por padrão em documentos novos. Mantenha identificadores, comandos e mensagens de erro no original.

## Delimitar a tarefa

- Identifique o público, a tarefa que ele precisa concluir e o módulo relevante. Em projetos com vários pacotes, diferencie a execução na raiz da execução dentro do pacote.
- Para revisão sem edição, apresente inconsistências com arquivo, evidência e correção sugerida. Para criação ou atualização, edite os documentos diretamente quando houver acesso. Se receber apenas trechos, entregue Markdown pronto para uso com o que for possível confirmar. Se faltar todo o material, peça o projeto ou os arquivos essenciais.
- Leia as orientações locais, os documentos existentes e as alterações pendentes. Preserve o trabalho do usuário, links de entrada, avisos e seções úteis. Atualize apenas o escopo pedido. Em documentação gerada, localize e edite a fonte apropriada.
- Para mudanças específicas, siga o diff até os exemplos, parâmetros e guias afetados. Evite reformatações sem relação com a mudança.

## Conferir o comportamento

Cruze cada instrução com a implementação atual. Use os arquivos que existirem no projeto.

| Informação | Onde conferir |
| --- | --- |
| Pré-requisitos e instalação | Manifestos, restrições de versão, arquivos de lock, wrappers e scripts de build |
| Execução e configuração | Ponto de entrada, exemplo de ambiente, valores padrão, perfis, Compose, migrações |
| API | Registro das rotas, prefixos, controladores, validação, permissões, tratamento de erros e testes |
| Testes e entrega | Comandos locais, fixtures, serviços de teste, gatilhos e etapas dos workflows |

Diferencie versões mínimas de versões testadas, portas publicadas de portas internas e publicação de artefatos de implantação. Se fontes divergirem, verifique qual configuração se aplica ao cenário descrito. Informe conflitos pendentes ao usuário. Evite atribuir licença, cobertura, suporte, resultados de execução ou recursos planejados sem evidência.

## Escrever para o leitor

Para um README, comece com o nome, o problema resolvido e um exemplo de uso concreto. Priorize o caminho mais curto até um primeiro resultado observável. Adapte a sequência ao projeto e omita seções vazias.

1. Indique os requisitos da opção recomendada e o diretório inicial. Separe alternativas como execução local e Docker.
2. Mostre, em ordem, preparação do ambiente, dependências, serviços, inicialização de dados e execução conforme necessário. Use blocos com linguagem, sem prompts de terminal. Identifique comandos que exigem outro terminal.
3. Mostre como conferir o sucesso com uma saída, tela, chamada ou importação. Para uma biblioteca, inclua um exemplo mínimo. Para uma CLI, explique argumentos e resultado.
4. Descreva como executar os testes de forma isolada. Inclua como encerrar serviços preservando dados quando relevante.
5. Vincule guias existentes com caminhos relativos. Crie guias adicionais apenas se o escopo justificar. Evite duplicar referências extensas no README.

Para documentação técnica, escolha o formato conforme o pedido.

- **API** — Organize por fluxo. Inclua método, caminho completo, autenticação, parâmetros, corpo, resposta e erros confirmados. Use exemplos coerentes entre etapas e explique como obter IDs e tokens. Aponte para a especificação gerada quando disponível.
- **Arquitetura** — Acompanhe uma operação real entre componentes, cite os caminhos relevantes e explique responsabilidades e efeitos persistentes. Use Mermaid se houver ramificações ou interações que o diagrama esclareça.
- **Configuração** — Liste nome, finalidade, obrigatoriedade e padrão seguro por ambiente. Use valores fictícios e referências a variáveis. Nunca copie segredos, dados pessoais ou conteúdo de arquivos privados de ambiente.
- **Testes e CI/CD** — Explique o que cada comando verifica, serviços necessários, gatilhos e resultados produzidos. Separe etapas automáticas de ações manuais.
- **Solução de problemas** — Relacione um sintoma observado a uma verificação e a uma correção segura. Evite sugerir limpeza de volumes como rotina.

## Validar e entregar

Releia o caminho de início como quem parte de uma instalação limpa. Confira caminhos relativos, âncoras, nomes, ordem, sintaxe de exemplos e consistência entre documentos. Revise os comandos antes de executar verificações locais seguras e disponíveis. Evite alterar dados reais, publicar artefatos ou executar operações destrutivas para validar documentação.

Revise o diff final. Remova instruções genéricas, marcadores de modelo e afirmações sem suporte. Entregue os documentos e resuma o que mudou, quais verificações executou e o que ficou sem testar. Diferencie conferência por leitura de execução bem-sucedida.
