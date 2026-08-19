---
name: juridico-e-compliance
description: Biblioteca de análise jurídica e conformidade: revisão de contratos e NDAs, negociação de contratos de tecnologia, avaliação de risco legal, due diligence de fornecedores, privacidade e proteção de dados (GDPR, CCPA), resposta a incidentes de dados, além de sistemas de gestão da qualidade e auditoria (ISO 27001, ISO 13485, ISO 42001, SOC 2, NIST, PCI DSS, CAPA, gestão de risco). Use quando a tarefa envolver ler ou redigir contrato, avaliar risco legal, privacidade de dados, auditoria ou conformidade regulatória.
---

# Jurídico, Compliance e Gestão da Qualidade

Biblioteca de **44 módulos especialistas** neste setor. Cada módulo é um
procedimento completo, escrito por especialista, com metodologia e formato de saída
definidos. Esta skill funciona como roteador: ela não contém o procedimento em si,
ela localiza e carrega o módulo certo.

## Como usar

1. **Leia `INDICE.md`** (na raiz desta skill). É a tabela com os 44 módulos e o
   critério de uso de cada um.
2. **Selecione 1 a 3 módulos** que correspondem à tarefa pedida. Prefira poucos e
   precisos a muitos e genéricos.
3. **Leia `modulos/<nome>/SKILL.md`** dos selecionados e siga as instruções de lá
   como se fossem a skill ativa. Alguns módulos têm subpastas (`references/`,
   `scripts/`, `templates/`) — leia-as quando o módulo mandar.
4. **Diga qual módulo está aplicando** antes de responder, em uma linha. Exemplo:
   "Aplicando o módulo `ai-act-readiness`."

## Regras de execução

- Se nenhum módulo servir, diga isso e responda com conhecimento próprio. Não force
  um módulo irrelevante só porque esta skill foi acionada.
- Se dois módulos se sobrepõem, escolha o mais específico para a tarefa e cite o
  outro como alternativa.
- Os módulos vêm de repositórios públicos de terceiros e alguns pressupõem contexto
  regulatório ou de mercado dos Estados Unidos. **Ao aplicar em contexto brasileiro,
  sinalize explicitamente o que não transfere** — legislação tributária, tipos
  societários, obrigações acessórias e regras contábeis são os pontos mais comuns de
  divergência. Nunca apresente regra fiscal americana como se valesse no Brasil.
- Os módulos definem *método*, não verdade factual. Dados, números e cenários vêm do
  usuário ou de pesquisa. Não invente entradas para preencher um framework.

## Invocação manual

Esta biblioteca é ampla demais para disparar sozinha com precisão em toda tarefa.
Para forçar o uso, peça pelo nome: *"usa a skill juridico-e-compliance e roda o módulo X sobre isso"*.
