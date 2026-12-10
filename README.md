# Dashboard de Análise de Chamados de Suporte Técnico (TI)

> Projeto de portfólio em Análise de Dados — do dado bruto ao dashboard executivo no Power BI.

## Status do Projeto

- [x] **Fase 1:** Planejamento, problema de negócio, KPIs e estrutura do projeto *(em finalização)*
- [ ] **Fase 2:** Construção da base de dados fictícia realista (CSV)
- [ ] **Fase 3:** Limpeza e transformação de dados com Python e Pandas
- [ ] **Fase 4:** Modelagem e consultas analíticas com SQL (SQLite)
- [ ] **Fase 5:** Análise Exploratória de Dados (EDA) e levantamento de insights
- [ ] **Fase 6:** Construção do Dashboard interativo no Power BI
- [ ] **Fase 7:** Documentação final, imagens do painel e publicação completa

---

## 1. Problema de Negócio

A operação de Suporte Técnico de TI tem recebido reclamações sobre demora no atendimento e acúmulo de chamados (*backlog*). Apesar de registrar todos os incidentes no sistema de chamados, a liderança ainda não possui visibilidade consolidada para identificar onde estão os gargalos, quais categorias concentram maior demanda e em quais cenários o SLA (*Service Level Agreement*) está sendo descumprido.

Este projeto transforma registros brutos de chamados de TI em informações estruturadas e visuais para apoiar a tomada de decisão gerencial.

---

## 2. Perguntas de Negócio

1. Qual é o volume total de chamados, a média diária de incidentes e como esse volume evolui ao longo do tempo?
2. Quais categorias de incidentes concentram a maior parte dos chamados — tanto no histórico geral quanto no *backlog* atual?
3. Qual é o Tempo Médio de Resolução (**MTTR**) geral e por categoria/prioridade?
4. Quantos SLAs foram estourados, qual é a **Taxa de Cumprimento de SLA (%)** e onde estão os maiores gargalos?
5. Como está distribuída a carga de chamados entre equipes/analistas e canais de abertura?

---

## 3. Principais Indicadores (KPIs)

- **Total de Chamados** no período
- **Backlog** (Total de chamados atualmente abertos)
- **Média Diária de Incidentes**
- **MTTR (*Mean Time to Resolution*):** Tempo Médio de Resolução (em horas)
- **Taxa de Cumprimento de SLA (%)** e **Quantidade de SLAs Estourados**

---

## 4. Tecnologias Utilizadas

- **Python & Pandas:** geração da base, limpeza e tratamento de dados
- **SQL & SQLite:** armazenamento estruturado e consultas analíticas
- **Jupyter Notebook:** Análise Exploratória de Dados (EDA)
- **Power BI:** modelagem e construção do dashboard interativo
- **Git & GitHub:** versionamento e documentação

---

## 5. Estrutura do Projeto

```text
dashboard-chamados-ti/
├── data/
│   ├── raw/            # Dados brutos originais (sem alteração manual)
│   └── processed/      # Dados limpos e prontos para análise e Power BI
├── scripts/            # Scripts Python de geração e tratamento de dados
├── notebooks/          # Notebooks de Análise Exploratória (EDA)
├── sql/                # Consultas SQL e banco SQLite
├── powerbi/            # Arquivo do dashboard (.pbix)
├── assets/             # Imagens do dashboard para documentação
├── .gitignore          # Arquivos temporários ignorados pelo Git
└── README.md           # Documentação principal do projeto
```

---

*Documentação em construção — será atualizada conforme o avanço de cada fase do projeto.*
