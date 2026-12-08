# projeto2026_SCM

**Projeto de Software — Unidade 4, Aula 1: Gerenciamento de Configuração (SCM)**  
**Experimento:** Uso de repositório de artefatos em Gestão de Configuração  
**Autor:** Felipe Marchió (`fepo`)

## Cenário Colaborativo

Em um projeto de desenvolvimento de software com múltiplas demandas simultâneas enviadas por stakeholders do time de operações, cada colaborador atua em parte dos artefatos (código-fonte, documentação e rotinas auxiliares). O uso de um repositório remoto único no GitHub garante:

- Acesso centralizado à versão mais recente e controlada dos artefatos;
- Rastreabilidade de alterações por meio de histórico de commits e autoria;
- Integração segura de modificações e resolução controlada de conflitos.

## Estrutura Inicial do Repositório

- `README.md`: documentação geral do projeto e instruções de uso;
- `app.py`: módulo inicial para registro e listagem de solicitações do time de operações;
- `nova_funcionalidade.py`: módulo complementar de resumo de pendências por prioridade (adicionado na etapa de evolução).

## Fluxo de Trabalho Adotado

```bash
git clone https://github.com/fepo/projeto2026_SCM.git
git status
git add .
git commit -m "mensagem descritiva"
git push
```
