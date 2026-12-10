# Dashboard de Análise de Chamados de Suporte Técnico (TI)

> Projeto de portfólio em Análise de Dados — do dado bruto ao dashboard executivo no Power BI.

## Status do Projeto

- [x] **Fase 1:** Planejamento, problema de negócio, KPIs e estrutura do projeto
- [x] **Fase 2:** Construção da base de dados fictícia realista (CSV)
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

## 3. Principais Indicadores (KPIs) e Regras de SLA

- **Total de Chamados** no período
- **Backlog** (Total de chamados atualmente abertos)
- **Média Diária de Incidentes**
- **MTTR (*Mean Time to Resolution*):** Tempo Médio de Resolução (em horas)
- **Taxa de Cumprimento de SLA (%)** e **Quantidade de SLAs Estourados**

### Metas de SLA adotadas

| Prioridade | Meta de Resolução (SLA) |
|---|---|
| Crítica | 2 horas |
| Alta | 4 horas |
| Média | 6 horas |
| Baixa | 8 horas |

---

## 4. Base de Dados (`data/raw/chamados_ti_brutos.csv`)

Base fictícia realista de **1.520 registros** (1.500 chamados únicos de Jan/2025 a Dez/2025 + 20 duplicatas controladas), gerada com semente fixa (`random.seed(42)`) pelo script [`scripts/gerar_base_chamados.py`](scripts/gerar_base_chamados.py) para garantir reprodutibilidade.

| Coluna | Descrição |
|---|---|
| `id_chamado` | Identificador do incidente (ex.: `INC100001`) |
| `data_abertura` | Data e hora de abertura do chamado |
| `data_fechamento` | Data e hora de encerramento (vazio para chamados em aberto) |
| `status` | Situação do chamado (`Fechado`, `Em Andamento`, `Aberto`) |
| `prioridade` | Urgência do incidente (`Crítica`, `Alta`, `Média`, `Baixa`) |
| `categoria` | Área principal do incidente (ex.: `Active Directory / Acessos`, `Rede / VPN`) |
| `subcategoria` | Detalhamento técnico do problema |
| `canal_abertura` | Canal utilizado (`Portal ServiceNow`, `Telefone`, `Chat`, `E-mail`) |
| `equipe_responsavel` | Fila/grupo responsável pelo atendimento |
| `analista_responsavel` | Técnico atribuído ao chamado |
| `departamento_solicitante` | Área solicitante da empresa |
| `satisfacao_usuario` | Nota CSAT de 1 a 5 (quando respondida pelo usuário) |

> **Como gerar novamente a base bruta:**
> ```bash
> python scripts/gerar_base_chamados.py
> ```

---

## 5. Tecnologias Utilizadas

- **Python & Pandas:** geração da base, limpeza e tratamento de dados
- **SQL & SQLite:** armazenamento estruturado e consultas analíticas
- **Jupyter Notebook:** Análise Exploratória de Dados (EDA)
- **Power BI:** modelagem e construção do dashboard interativo
- **Git & GitHub:** versionamento e documentação

---

## 6. Estrutura do Projeto

```text
dashboard-chamados-ti/
├── data/
│   ├── raw/
│   │   └── chamados_ti_brutos.csv   # Base bruta original (1.520 registros)
│   └── processed/                   # Dados limpos e prontos para análise e Power BI
├── scripts/
│   └── gerar_base_chamados.py       # Script gerador da base fictícia realista
├── notebooks/                       # Notebooks de Análise Exploratória (EDA)
├── sql/                             # Consultas SQL e banco SQLite
├── powerbi/                         # Arquivo do dashboard (.pbix)
├── assets/                          # Imagens do dashboard para documentação
├── .gitignore                       # Arquivos temporários ignorados pelo Git
└── README.md                        # Documentação principal do projeto
```

---

*Documentação em construção — será atualizada conforme o avanço de cada fase do projeto.*
