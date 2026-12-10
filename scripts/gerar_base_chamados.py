"""
Gerador de Base Fictícia Realista de Chamados de Suporte Técnico (TI)
====================================================================
Projeto: Dashboard de Análise de Chamados de Suporte Técnico
Autor: Portfólio de Análise de Dados

Objetivo:
    Criar um arquivo CSV simulando uma exportação real de sistema ITSM
    (como o ServiceNow), com padrões realistas de operação e inconsistências
    controladas para prática de limpeza e tratamento de dados com Pandas.

Regras de SLA adotadas no projeto:
    - Crítica : 2 horas
    - Alta    : 4 horas
    - Média   : 6 horas
    - Baixa   : 8 horas
"""

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

# ---------------------------------------------------------------------------
# BLOCO 1: Configurações iniciais e regras de negócio
# ---------------------------------------------------------------------------

# Fixa a "semente" aleatória para garantir reprodutibilidade (mesmos dados sempre)
random.seed(42)

TOTAL_CHAMADOS = 1500
DATA_INICIO = datetime(2025, 1, 1, 8, 0, 0)
DATA_FIM = datetime(2025, 12, 31, 18, 0, 0)

# Metas de SLA em horas (definidas na Fase 2)
METAS_SLA_HORAS = {
    "Crítica": 2,
    "Alta": 4,
    "Média": 6,
    "Baixa": 8,
}

# Categorias com seus respectivos pesos de frequência, subcategorias,
# equipe responsável e faixa típica de resolução (em horas)
CATALOGO_CATEGORIAS = {
    "Active Directory / Acessos": {
        "peso": 30,
        "equipe": "Service Desk N1",
        "subcategorias": [
            "Reset de Senha",
            "Conta Bloqueada",
            "Solicitação de Acesso",
            "Permissão em Pasta de Rede",
        ],
        "tempo_min_h": 0.3,
        "tempo_max_h": 4.2,
    },
    "Software / Sistemas": {
        "peso": 24,
        "equipe": "Sistemas Corporativos",
        "subcategorias": [
            "Erro no ERP",
            "Falha de Login no Sistema",
            "Lentidão na Aplicação",
            "Atualização de Software",
        ],
        "tempo_min_h": 1.2,
        "tempo_max_h": 8.5,
    },
    "Rede / VPN": {
        "peso": 18,
        "equipe": "Redes e Infraestrutura",
        "subcategorias": [
            "Queda de VPN",
            "Sem Acesso à Internet",
            "Lentidão na Rede Wi-Fi",
            "Erro de Autenticação VPN",
        ],
        "tempo_min_h": 2.0,
        "tempo_max_h": 11.5,
    },
    "Hardware": {
        "peso": 14,
        "equipe": "Suporte Local N2",
        "subcategorias": [
            "Notebook Não Liga",
            "Monitor com Defeito",
            "Troca de Teclado/Mouse",
            "Problema na Bateria/Carregador",
        ],
        "tempo_min_h": 1.5,
        "tempo_max_h": 9.5,
    },
    "E-mail / Colaboração": {
        "peso": 14,
        "equipe": "Service Desk N1",
        "subcategorias": [
            "Erro no Outlook",
            "Caixa de E-mail Cheia",
            "Problema no Teams",
            "Acesso a Caixa Compartilhada",
        ],
        "tempo_min_h": 0.5,
        "tempo_max_h": 5.5,
    },
}

ANALISTAS_POR_EQUIPE = {
    "Service Desk N1": [
        "Ana Paula",
        "Lucas Ferreira",
        "Mariana Costa",
        "Rafael Oliveira",
    ],
    "Suporte Local N2": ["Bruno Santos", "Thiago Mendes"],
    "Redes e Infraestrutura": ["Carlos Eduardo", "Fernanda Lima"],
    "Sistemas Corporativos": ["Juliana Rocha", "Diego Almeida"],
}

PRIORIDADES = ["Crítica", "Alta", "Média", "Baixa"]
PESOS_PRIORIDADES = [10, 25, 42, 23]

CANAIS_ABERTURA = ["Portal ServiceNow", "Telefone", "Chat", "E-mail"]
PESOS_CANAIS = [48, 22, 18, 12]

DEPARTAMENTOS = [
    "Operações",
    "Comercial",
    "Financeiro",
    "RH",
    "Logística",
    "Jurídico",
    "Marketing",
    "TI",
]
PESOS_DEPARTAMENTOS = [24, 20, 15, 11, 12, 6, 7, 5]


# ---------------------------------------------------------------------------
# BLOCO 2: Funções auxiliares para gerar chamados realistas
# ---------------------------------------------------------------------------


def sortear_data_abertura(backlog: bool = False) -> datetime:
    """Sorteia uma data/hora realista, com maior volume em dias úteis e horário comercial."""
    if backlog:
        # Chamados ainda abertos tendem a ser recentes (últimos 15 dias do ano)
        inicio = datetime(2025, 12, 17, 8, 0, 0)
        delta_dias = (DATA_FIM - inicio).days
        dia_base = inicio + timedelta(days=random.randint(0, delta_dias))
    else:
        # Pesos por dia da semana (0=Seg ... 6=Dom): pico na segunda, baixo no fim de semana
        pesos_semana = {0: 1.35, 1: 1.15, 2: 1.10, 3: 1.05, 4: 1.00, 5: 0.20, 6: 0.15}
        # Pesos por mês: ligeiro aumento em março, agosto e novembro
        pesos_mes = {
            1: 0.90, 2: 0.95, 3: 1.15, 4: 1.00, 5: 1.05, 6: 1.00,
            7: 0.95, 8: 1.18, 9: 1.02, 10: 1.05, 11: 1.20, 12: 0.90,
        }
        total_dias = (DATA_FIM - DATA_INICIO).days

        while True:
            candidato = DATA_INICIO + timedelta(days=random.randint(0, total_dias))
            chance = (pesos_semana[candidato.weekday()] / 1.35) * (
                pesos_mes[candidato.month] / 1.20
            )
            if random.random() <= chance:
                dia_base = candidato
                break

    # 85% dos chamados são abertos em horário comercial (08h às 18h)
    if random.random() < 0.85:
        hora = random.randint(8, 17)
    else:
        hora = random.choice([6, 7, 18, 19, 20, 21, 22])

    minuto = random.randint(0, 59)
    segundo = random.randint(0, 59)

    return dia_base.replace(hour=hora, minute=minuto, second=segundo)


def calcular_tempo_resolucao_horas(categoria: str, prioridade: str) -> float:
    """Calcula um tempo de resolução coerente com a categoria e a prioridade."""
    info = CATALOGO_CATEGORIAS[categoria]
    t_min = info["tempo_min_h"]
    t_max = info["tempo_max_h"]

    # Prioridades mais altas recebem atenção mais rápida (fator multiplicador menor)
    fator_prioridade = {
        "Crítica": 0.55,
        "Alta": 0.75,
        "Média": 0.95,
        "Baixa": 1.10,
    }[prioridade]

    # Distribuição triangular gera valores concentrados em torno de uma média realista
    moda = (t_min + t_max) * 0.42
    tempo_base = random.triangular(t_min, t_max, moda) * fator_prioridade

    # 12% dos casos sofrem imprevistos (escalonamento, falta de peça, instabilidade)
    if random.random() < 0.12:
        tempo_base *= random.uniform(1.4, 2.3)

    return max(0.2, round(tempo_base, 2))


def gerar_chamados(quantidade: int) -> list[dict]:
    """Gera a lista principal de chamados de TI."""
    categorias = list(CATALOGO_CATEGORIAS.keys())
    pesos_categorias = [CATALOGO_CATEGORIAS[c]["peso"] for c in categorias]

    registros = []
    # Aproximadamente 6% dos chamados ficam em aberto / em andamento (backlog)
    qtd_backlog = int(quantidade * 0.06)
    indices_backlog = set(random.sample(range(quantidade), qtd_backlog))

    for i in range(quantidade):
        eh_backlog = i in indices_backlog
        categoria = random.choices(categorias, weights=pesos_categorias, k=1)[0]
        info_cat = CATALOGO_CATEGORIAS[categoria]

        subcategoria = random.choice(info_cat["subcategorias"])
        equipe = info_cat["equipe"]
        analista = random.choice(ANALISTAS_POR_EQUIPE[equipe])
        prioridade = random.choices(PRIORIDADES, weights=PESOS_PRIORIDADES, k=1)[0]
        canal = random.choices(CANAIS_ABERTURA, weights=PESOS_CANAIS, k=1)[0]
        departamento = random.choices(
            DEPARTAMENTOS, weights=PESOS_DEPARTAMENTOS, k=1
        )[0]

        data_abertura = sortear_data_abertura(backlog=eh_backlog)

        if eh_backlog:
            status = random.choice(["Aberto", "Em Andamento"])
            data_fechamento_str = ""
            satisfacao = ""
        else:
            status = "Fechado"
            tempo_h = calcular_tempo_resolucao_horas(categoria, prioridade)
            data_fechamento = data_abertura + timedelta(hours=tempo_h)
            data_fechamento_str = data_fechamento.strftime("%Y-%m-%d %H:%M:%S")

            # 70% dos usuários respondem a pesquisa de satisfação (CSAT 1 a 5)
            if random.random() < 0.70:
                meta_sla = METAS_SLA_HORAS[prioridade]
                if tempo_h <= meta_sla:
                    satisfacao = str(random.choices([3, 4, 5], weights=[10, 35, 55], k=1)[0])
                else:
                    satisfacao = str(random.choices([1, 2, 3, 4], weights=[25, 35, 30, 10], k=1)[0])
            else:
                satisfacao = ""

        registros.append(
            {
                "id_chamado": f"INC{100001 + i}",
                "data_abertura": data_abertura.strftime("%Y-%m-%d %H:%M:%S"),
                "data_fechamento": data_fechamento_str,
                "status": status,
                "prioridade": prioridade,
                "categoria": categoria,
                "subcategoria": subcategoria,
                "canal_abertura": canal,
                "equipe_responsavel": equipe,
                "analista_responsavel": analista,
                "departamento_solicitante": departamento,
                "satisfacao_usuario": satisfacao,
            }
        )

    # Ordena cronologicamente por data de abertura antes de gerar os IDs finais
    registros.sort(key=lambda r: r["data_abertura"])
    for idx, reg in enumerate(registros):
        reg["id_chamado"] = f"INC{100001 + idx}"

    return registros


# ---------------------------------------------------------------------------
# BLOCO 3: Injeção de inconsistências controladas (para a Fase 3)
# ---------------------------------------------------------------------------


def injetar_inconsistencias(registros: list[dict]) -> list[dict]:
    """Insere problemas reais e controlados para praticarmos limpeza com Pandas."""
    total = len(registros)
    indices_fechados = [i for i, r in enumerate(registros) if r["status"] == "Fechado"]

    # 1. Textos sem padronização (maiúsculas/minúsculas e espaços extras) - 35 casos
    for idx in random.sample(range(total), 35):
        tipo = random.choice(["cat_lower", "cat_space", "prio_upper", "canal_space"])
        if tipo == "cat_lower":
            registros[idx]["categoria"] = registros[idx]["categoria"].lower()
        elif tipo == "cat_space":
            registros[idx]["categoria"] = f"  {registros[idx]['categoria']}  "
        elif tipo == "prio_upper":
            registros[idx]["prioridade"] = registros[idx]["prioridade"].upper()
        elif tipo == "canal_space":
            registros[idx]["canal_abertura"] = f" {registros[idx]['canal_abertura']} "

    # 2. Datas no formato brasileiro (DD/MM/YYYY HH:MM) misturadas - 25 casos
    for idx in random.sample(range(total), 25):
        dt_ab = datetime.strptime(registros[idx]["data_abertura"], "%Y-%m-%d %H:%M:%S")
        registros[idx]["data_abertura"] = dt_ab.strftime("%d/%m/%Y %H:%M")

    # 3. Datas de fechamento anteriores à data de abertura (erro de registro) - 8 casos
    # Garantimos que sejam registros ainda no formato ISO padrão
    candidatos_iso = [
        i for i in indices_fechados if "-" in registros[i]["data_abertura"]
    ]
    erros_data_invertida = random.sample(candidatos_iso, 8)
    for idx in erros_data_invertida:
        dt_ab = datetime.strptime(registros[idx]["data_abertura"], "%Y-%m-%d %H:%M:%S")
        dt_errada = dt_ab - timedelta(hours=random.uniform(1, 5))
        registros[idx]["data_fechamento"] = dt_errada.strftime("%Y-%m-%d %H:%M:%S")

    # 4. Chamados Fechados sem data de fechamento (inconsistência) - 10 casos
    restantes_fechados = [i for i in indices_fechados if i not in erros_data_invertida]
    for idx in random.sample(restantes_fechados, 10):
        registros[idx]["data_fechamento"] = ""

    # 5. Valores ausentes em colunas operacionais (analista e canal)
    for idx in random.sample(range(total), 12):
        registros[idx]["analista_responsavel"] = ""
    for idx in random.sample(range(total), 10):
        registros[idx]["canal_abertura"] = ""

    # 6. Linhas duplicadas (simulando erro de exportação) - 20 casos
    duplicados = [dict(registros[i]) for i in random.sample(range(total), 20)]
    registros.extend(duplicados)

    return registros


# ---------------------------------------------------------------------------
# BLOCO 4: Exportação para CSV
# ---------------------------------------------------------------------------


def salvar_csv(registros: list[dict], caminho_saida: Path) -> None:
    """Salva a lista de dicionários em um arquivo CSV UTF-8."""
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)
    colunas = list(registros[0].keys())

    with caminho_saida.open(mode="w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=colunas)
        escritor.writeheader()
        escritor.writerows(registros)


def main() -> None:
    # Caminho relativo à pasta raiz do projeto (um nível acima de scripts/)
    raiz_projeto = Path(__file__).resolve().parent.parent
    caminho_csv = raiz_projeto / "data" / "raw" / "chamados_ti_brutos.csv"

    print("Gerando base fictícia de chamados de TI...")
    chamados = gerar_chamados(TOTAL_CHAMADOS)
    chamados_com_ruido = injetar_inconsistencias(chamados)
    salvar_csv(chamados_com_ruido, caminho_csv)

    print(f"Base gerada com sucesso em: {caminho_csv}")
    print(f"Total de linhas gravadas (incluindo duplicadas controladas): {len(chamados_com_ruido)}")


if __name__ == "__main__":
    main()
