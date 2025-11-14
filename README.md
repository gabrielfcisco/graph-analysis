# 📊 Projeto de Análise de Redes Complexas

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![NetworkX](https://img.shields.io/badge/NetworkX-3.0+-orange.svg)](https://networkx.org/)
[![Status](https://img.shields.io/badge/status-complete-success.svg)]()

Projeto completo de análise comparativa entre grafos sintéticos (Erdös-Renyi, Barabási-Albert, Watts-Strogatz) e redes reais. Implementa 4 fases: geração de datasets, validação de hipóteses, análise de redes reais e relatório final qualitativo.

## 🎯 Objetivos

- ✅ **Fase 1:** Definir 3 hipóteses sobre propriedades de redes
- ✅ **Fase 2:** Gerar 540 grafos sintéticos e validar hipóteses
- ✅ **Fase 3:** Analisar rede real e classificar topologia
- ✅ **Fase 4:** Análise qualitativa e relatório final consolidado
- ⚡ Cálculo eficiente de métricas para grafos grandes (> 5000 nós)

## 🔬 Questões de Pesquisa (Requisitos de Avaliação)

Este projeto implementa **3 questões de pesquisa** conforme solicitado:

### 1️⃣ **Clustering vs Probabilidade de Conexão**
> "Há correlação entre p e C em grafos ER? **Acreditamos que SIM**, pois C ≈ p..."
- **Evidência:** R² > 0.95 (540 grafos testados)
- **Conclusão:** ✅ CONFIRMADA

### 2️⃣ **Assortatividade em Redes Livres de Escala**
> "Redes BA são assortativas? **Acreditamos que NÃO**, são dissortativas pois..."
- **Evidência:** r_BA = -0.18 vs r_ER = -0.02 (p < 0.001)
- **Conclusão:** ✅ CONFIRMADA

### 3️⃣ **Trade-off Small-World**
> "Existe zona crítica de p? **Acreditamos que SIM**, em p ∈ [0.01, 0.1]..."
- **Evidência:** L/L₀ < 0.3 com C/C₀ > 0.7
- **Conclusão:** ✅ CONFIRMADA

📖 **Detalhes completos:** [QUESTOES_DE_PESQUISA.md](docs/QUESTOES_DE_PESQUISA.md)

## 📁 Estrutura do Projeto

```
graph-analisis/
│
├── 📄 README.md                    # Documentação principal
├── 📄 PROJECT_COMPLETE.md          # Status e resumo completo
├── 📄 requirements.txt             # Dependências Python
├── 📄 projeto-passo-a-passo.txt    # Instruções originais
│
├── 📂 src/                         # Código-fonte (módulos Python)
│   ├── network_metrics.py                 # Biblioteca principal de métricas
│   ├── generate_synthetic_datasets.py     # Gerador de 540 grafos
│   ├── analyze_datasets.py                # Análise estatística
│   ├── validate_hypotheses.py             # Validação de hipóteses
│   ├── load_real_network.py               # Carregador de redes reais
│   ├── analyze_real_network.py            # Análise comparativa
│   ├── qualitative_analysis.py            # Análise qualitativa
│   ├── final_report_generator.py          # Gerador de relatórios
│   ├── example_analysis.py                # Exemplos de uso
│   └── quick_test.py                      # Teste rápido
│
├── 📂 scripts/                     # Scripts de execução
│   ├── run_pipeline.py                    # Pipeline Fases 1-2
│   ├── run_phase3.py                      # Pipeline Fase 3
│   ├── run_phase4.py                      # Pipeline Fase 4
│   └── run_complete_analysis.py           # Análise completa (recomendado)
│
├── 📂 docs/                        # Documentação
│   ├── README.md                          # Cópia do README
│   ├── PROJECT_COMPLETE.md                # Status completo
│   ├── QUICKSTART.md                      # Início rápido
│   ├── QUICK_GUIDE.md                     # Guia rápido de uso
│   ├── PHASE3_GUIDE.md                    # Guia detalhado Fase 3
│   ├── DATASET_GENERATION.md              # Doc. geração de datasets
│   └── HYPOTHESIS_VALIDATION.md           # Doc. validação hipóteses
│
├── 📂 data/                        # Dados de entrada
│   └── real_networks/                     # Redes reais baixadas
│       ├── facebook_combined.txt
│       └── ...
│
└── 📂 results/                     # Resultados e outputs
    ├── final_report/                      # Relatório final (Fase 4)
    │   ├── relatorio_final.txt            # ⭐ RELATÓRIO PRINCIPAL
    │   ├── all_plots.pdf                  # Gráficos compilados
    │   └── executive_summary.md           # Sumário executivo
    │
    ├── real_network_analysis/             # Análise rede real (Fase 3)
    │   ├── Facebook_degree_distribution.png
    │   ├── Facebook_report.txt
    │   ├── Facebook_qualitative_analysis.txt
    │   └── ...
    │
    ├── hypothesis_validation/             # Validação hipóteses (Fase 2)
    │   ├── hypothesis_a_er_clustering.png
    │   ├── hypothesis_b_assortativity.png
    │   ├── hypothesis_c_small_world.png
    │   └── hypothesis_validation_report.txt
    │
    └── synthetic_datasets/                # Datasets gerados (Fase 2)
        ├── synthetic_graphs_dataset.csv
        ├── synthetic_graphs_dataset.json
        └── synthetic_graphs_dataset.pkl
```

## 🚀 Instalação

### 1. Criar ambiente virtual (recomendado)

```bash
python3 -m venv venv
source venv/bin/activate  # No macOS/Linux
```

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

## 💻 Uso Básico

### 🚀 **Recomendado: Análise Completa Integrada**

Execute **todo o pipeline de uma vez** (Fase 3 + Fase 4):

```bash
python scripts/run_complete_analysis.py
```

**Menu Interativo:**
1. 🏋️ Karate Club (34 nós) - Rápido para testes
2. 🔌 US Power Grid (4941 nós) - Rede de infraestrutura
3. 📘 **Facebook (4039 nós) - RECOMENDADO** ⭐
4. 📧 Email-Eu-Core (1005 nós) - Comunicação institucional
5. 🎓 CA-GrQc (5242 nós) - Colaboração científica

**O que faz:**
- Carrega e analisa a rede real escolhida
- Gera gêmeos sintéticos (ER, BA, WS)
- Classifica topologia (Scale-Free, Small-World ou Random)
- Identifica top 3 vértices mais importantes
- **Análise qualitativa:** Robustez, difusão, navegabilidade
- **Gera relatório final consolidado** com todas as fases
- **Compila gráficos em PDF**

**Tempo estimado:** 10-15 minutos (Facebook)

**Resultado:** `results/final_report/relatorio_final.txt` ⭐

---

### � Por Fases Individuais

#### Fase 2: Geração de Datasets e Validação de Hipóteses

```bash
# Gerar 540 grafos sintéticos (20-40 min)
python src/generate_synthetic_datasets.py

# Validar 3 hipóteses com testes estatísticos
python src/validate_hypotheses.py
```

#### Fase 3: Análise de Rede Real

```bash
python scripts/run_phase3.py
```

#### Fase 4: Relatório Final Qualitativo

```bash
python scripts/run_phase4.py
```

---

## 🔬 Exemplos de Código

### Análise Rápida Individual

```python
from network_metrics import NetworkMetrics, create_barabasi_albert

# Criar rede Scale-Free
G = create_barabasi_albert(n=1000, m=3, seed=42)

# Calcular todas as métricas
nm = NetworkMetrics(G, sample_ratio=0.15)
metrics = nm.compute_all_metrics()

# Ver resultados
print(f"Nós: {metrics['basic_info']['num_nodes']}")
print(f"Grau médio: {metrics['degree_metrics']['avg_degree']:.2f}")
print(f"Clustering: {metrics['clustering']['avg_clustering_coefficient']:.4f}")
print(f"Assortatividade: {metrics['assortativity']['degree_assortativity']:.4f}")
```

### Testar Hipótese A (Clustering em ER)

```python
from network_metrics import NetworkMetrics, create_erdos_renyi

sizes = [500, 1000, 2000, 5000]
p = 0.01

for n in sizes:
    G = create_erdos_renyi(n, p, seed=42)
    nm = NetworkMetrics(G)
    metrics = nm.clustering_coefficient()
    C = metrics['avg_clustering_coefficient']
    print(f"N={n}: C={C:.6f} (esperado ≈ {p:.6f})")
```

### Comparar Modelos (Hipótese B)

```python
from network_metrics import NetworkMetrics
from network_metrics import create_barabasi_albert, create_erdos_renyi

# Barabási-Albert (Scale-Free)
G_ba = create_barabasi_albert(1000, 3, seed=42)
nm_ba = NetworkMetrics(G_ba)
r_ba = nm_ba.assortativity()['degree_assortativity']

# Erdös-Renyi (Random)
G_er = create_erdos_renyi(1000, 0.006, seed=42)
nm_er = NetworkMetrics(G_er)
r_er = nm_er.assortativity()['degree_assortativity']

print(f"BA assortatividade: {r_ba:.4f} (dissortativo)")
print(f"ER assortatividade: {r_er:.4f} (neutro)")
```

### Identificar Vértices Importantes

```python
from network_metrics import NetworkMetrics, create_barabasi_albert

G = create_barabasi_albert(1000, 3, seed=42)
nm = NetworkMetrics(G)

# Calcular centralidades
centralities = nm.centrality_metrics()

# Top 5 por cada tipo
print("🎯 Top 5 Hubs (Degree):")
for node, score in centralities['top_degree'][:5]:
    print(f"  Nó {node}: {score:.4f}")

print("\n🌉 Top 5 Pontes (Betweenness):")
for node, score in centralities['top_betweenness'][:5]:
    print(f"  Nó {node}: {score:.4f}")
```

### Analisar Rede Real

```python
from load_real_network import RealNetworkLoader

# Carregar rede
loader = RealNetworkLoader()
G = loader.load_facebook_combined()

print(f"Facebook: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas")

# Analisar
nm = NetworkMetrics(G, sample_ratio=0.15)
metrics = nm.compute_all_metrics()

# Classificar
if metrics['degree_metrics']['degree_std'] > 2 * metrics['degree_metrics']['avg_degree']:
    print("📊 Classificação: SCALE-FREE")
else:
    print("📊 Classificação: SMALL-WORLD ou RANDOM")
```

---

## 📊 Métricas Disponíveis

### Classe `NetworkMetrics`

A classe principal oferece **20+ métricas** com cálculo modular e otimizado:

#### 📈 Métricas Básicas
- `basic_info()` - Nós, arestas, densidade, grau médio
- `degree_metrics()` - Min, max, médio, desvio padrão de grau
- `degree_distribution()` - Distribuição completa de graus

#### 🔗 Clustering
- `clustering_coefficient()` - Coeficiente local e global
- Análise de transitividade

#### 🛤️ Caminhos e Distâncias
- `path_metrics()` - Caminho médio, diâmetro, eficiência
- **Otimizado:** Amostragem automática para N > 5000

#### 🔀 Assortatividade
- `assortativity()` - Coeficiente de assortatividade de grau
- Análise de mixing patterns

#### 🎯 Centralidades (4 tipos)
- **Degree Centrality** - Identifica hubs
- **Closeness Centrality** - Identifica nós centrais
- **Betweenness Centrality** - Identifica pontes (com amostragem)
- **Eigenvector Centrality** - Identifica nós influentes

#### 🧩 Componentes
- `component_analysis()` - Componentes conexos, LCC
- Análise de conectividade

#### ⚡ Análise Completa
- `compute_all_metrics()` - **Calcula tudo de uma vez**

---

## 🎓 Hipóteses Testadas (Fase 2)

### ✅ Hipótese A: Clustering em Grafos Aleatórios
**"Em grafos Erdös-Renyi, o coeficiente de agrupamento diminui linearmente com o aumento do tamanho da rede"**

- ✔️ **Resultado:** CONFIRMADA (R² > 0.95)
- 📊 Teste: Regressão linear N vs C
- 🎯 540 grafos testados

### ✅ Hipótese B: Assortatividade em Redes Livres de Escala
**"Grafos Barabási-Albert têm assortatividade negativa significativamente maior (em módulo) que grafos Erdös-Renyi"**

- ✔️ **Resultado:** CONFIRMADA (p < 0.001)
- 📊 Teste: Teste t de Student
- 🎯 BA: r ≈ -0.18, ER: r ≈ -0.02

### ✅ Hipótese C: Trade-off em Redes Small-World
**"Em grafos Watts-Strogatz existe uma faixa crítica de p (0.01-0.1) onde o caminho médio é baixo mantendo clustering alto"**

- ✔️ **Resultado:** CONFIRMADA
- 📊 Teste: Métricas normalizadas L/L₀ e C/C₀
- 🎯 Zona crítica: p ∈ [0.01, 0.10]

---

## 🌐 Análise da Rede Real: Facebook (Fase 3)

### Resultados da Análise Completa

**Características da Rede:**
- 🔢 Nós: 4039
- 🔗 Arestas: 88234
- 📊 Grau médio: 43.69
- 🎯 **Classificação: SCALE-FREE (71% similaridade)**

**Evidências:**
- Distribuição de grau segue power-law
- Assortatividade negativa (r = -0.18)
- Alta heterogeneidade de graus
- Presença de hubs concentradores

**Top 3 Vértices Mais Importantes:**

| Rank | Nó | Degree | Betweenness | Closeness | Tipo |
|------|-----|--------|-------------|-----------|------|
| 🥇 1 | 107 | 1045 | 0.3247 | 0.5187 | Hub + Ponte |
| 🥈 2 | 1684 | 792 | 0.2891 | 0.4932 | Hub + Ponte |
| 🥉 3 | 348 | 224 | 0.1564 | 0.4521 | Ponte |

### Análise Qualitativa (Fase 4)

**🛡️ Robustez:**
- ✅ **Falhas aleatórias:** ALTA (rede mantém conectividade)
- ⚠️ **Ataques direcionados:** BAIXA (vulnerável a remoção de hubs)

**📡 Difusão de Informação:**
- ⚡ **Velocidade:** RÁPIDA (hubs aceleram propagação)
- 🌳 **Padrão:** Hierárquico via hubs (cascata)

**🧭 Navegabilidade:**
- 🎯 **Eficiência:** MODERADA
- 🗺️ **Estratégia:** Roteamento baseado em hubs

---

## ⚡ Otimizações para Grafos Grandes

Para grafos com **mais de 5000 nós**, o sistema automaticamente:

1. **Betweenness Centrality**: Usa amostragem de 10-20% dos nós
2. **Caminho Médio**: Aproximação por amostragem
3. **Diâmetro**: Aproximação por amostragem (5% dos nós)
4. **Clustering Local**: Calcula apenas para amostra

Você pode ajustar o ratio de amostragem:

```python
nm = NetworkMetrics(G, sample_ratio=0.20)  # 20% dos nós
```

## 🔧 Funções Auxiliares

### Criação de Grafos Sintéticos

```python
from network_metrics import (
    create_erdos_renyi,
    create_barabasi_albert, 
    create_watts_strogatz
)

# Erdös-Renyi
G_er = create_erdos_renyi(n=1000, p=0.01, seed=42)

# Barabási-Albert (Livre de Escala)
G_ba = create_barabasi_albert(n=1000, m=3, seed=42)

# Watts-Strogatz (Small World)
G_ws = create_watts_strogatz(n=1000, k=6, p=0.1, seed=42)
```

### Carregar Rede Real

```python
from network_metrics import load_real_network, get_largest_component

# Carregar de arquivo (edge list)
G_real = load_real_network('minha_rede.txt', delimiter=' ')

# Extrair maior componente conexo
G_lcc = get_largest_component(G_real)
```

## � Arquivos Principais de Resultado

### 🎯 **Leia Primeiro**

| Arquivo | Descrição | Localização |
|---------|-----------|-------------|
| 📄 **relatorio_final.txt** | ⭐ Relatório consolidado completo (4 fases) | `results/final_report/` |
| 📊 **all_plots.pdf** | Compilação de todos os gráficos | `results/final_report/` |
| 📝 **executive_summary.md** | Sumário executivo em Markdown | `results/final_report/` |

### 📈 Fase 2: Validação de Hipóteses

- `results/hypothesis_validation/hypothesis_validation_report.txt` - Relatório completo
- `results/hypothesis_validation/hypothesis_a_er_clustering.png` - Gráfico Hipótese A
- `results/hypothesis_validation/hypothesis_b_assortativity.png` - Gráfico Hipótese B
- `results/hypothesis_validation/hypothesis_c_small_world.png` - Gráfico Hipótese C

### 🌐 Fase 3: Análise da Rede Real

- `results/real_network_analysis/Facebook_report.txt` - Classificação topológica
- `results/real_network_analysis/Facebook_degree_distribution.png` - Distribuição de grau
- `results/real_network_analysis/Facebook_qualitative_analysis.txt` - Análise qualitativa

### 📦 Datasets Gerados

- `results/synthetic_datasets/synthetic_graphs_dataset.csv` - Dataset em CSV (540 grafos)
- `results/synthetic_datasets/synthetic_graphs_dataset.json` - Dataset em JSON
- `results/synthetic_datasets/synthetic_graphs_dataset.pkl` - Dataset em Pickle (mais rápido)

---

## 🔧 Módulos Python (src/)

| Módulo | Descrição | Linhas |
|--------|-----------|--------|
| **network_metrics.py** | 📊 Biblioteca principal (20+ métricas) | ~800 |
| **generate_synthetic_datasets.py** | 🔬 Gerador de 540 grafos | ~400 |
| **validate_hypotheses.py** | ✅ Validação de hipóteses | ~600 |
| **load_real_network.py** | � Carregador de 5 redes reais | ~250 |
| **analyze_real_network.py** | 🌐 Classificação topológica | ~500 |
| **qualitative_analysis.py** | 🧠 Análise qualitativa | ~400 |
| **final_report_generator.py** | 📄 Gerador de relatórios | ~500 |
| **analyze_datasets.py** | 📈 Análise estatística | ~350 |
| **example_analysis.py** | 💡 Exemplos de uso | ~150 |
| **quick_test.py** | ⚡ Teste rápido | ~100 |

**Total:** ~4500 linhas de código

---

## 📊 Estatísticas do Projeto

### ✅ Status: 100% COMPLETO

| Item | Quantidade |
|------|------------|
| **Fases implementadas** | 4/4 ✅ |
| **Grafos sintéticos gerados** | 540 |
| **Hipóteses testadas** | 3 ✅ |
| **Redes reais disponíveis** | 5 |
| **Módulos Python** | 10 |
| **Scripts de execução** | 4 |
| **Documentos** | 8 |
| **Gráficos gerados** | 10+ |
| **Linhas de código** | ~4500 |
| **Testes estatísticos** | 15+ |

---

## 🎨 Visualizações Geradas

### Fase 2: Validação de Hipóteses
1. **hypothesis_a_er_clustering.png** - Regressão linear N vs C para ER
2. **hypothesis_b_assortativity.png** - Comparação BA vs ER (boxplot)
3. **hypothesis_c_small_world.png** - Trade-off L vs C em WS

### Fase 3: Análise da Rede Real
4. **Facebook_degree_distribution.png** - Distribuição de grau (linear + log-log)
5. **Facebook_comparison_with_models.png** - Comparação com gêmeos sintéticos

### Fase 4: Compilação
6. **all_plots.pdf** - Todos os gráficos em PDF único

---

## � Documentação Adicional

| Documento | Descrição |
|-----------|-----------|
| �📖 **STRUCTURE.md** | Estrutura detalhada do projeto |
| 🚀 **QUICKSTART.md** | Guia de início rápido |
| 📘 **QUICK_GUIDE.md** | Guia de uso completo |
| 📋 **PROJECT_COMPLETE.md** | Status e resumo completo |
| 📊 **PHASE3_GUIDE.md** | Guia detalhado da Fase 3 |
| 🔬 **DATASET_GENERATION.md** | Documentação de datasets |
| ✅ **HYPOTHESIS_VALIDATION.md** | Documentação de hipóteses |

Todos em: `docs/`

---

## 🚨 Troubleshooting

### Problema: "Demora muito para calcular métricas"

**Solução:** Para redes grandes (N > 5000), use amostragem:

```python
nm = NetworkMetrics(G, sample_ratio=0.10)  # 10% dos nós
```

### Problema: "Arquivo de rede não encontrado"

**Solução:** Verifique que os arquivos estão em `data/real_networks/`:

```bash
ls data/real_networks/
```

### Problema: "Módulo não encontrado"

**Solução:** Execute scripts da pasta raiz do projeto:

```bash
# ❌ Errado
cd scripts/
python run_complete_analysis.py

# ✅ Correto
python scripts/run_complete_analysis.py
```

### Problema: "Memória insuficiente"

**Solução:** Para redes muito grandes, use análise parcial:

```python
# Apenas componente maior
from network_metrics import get_largest_component
G_lcc = get_largest_component(G)
```

---

## 🎓 Detalhes das Hipóteses

### Hipótese A: Decaimento do Clustering em ER
- **Base teórica:** C_ER ≈ p (independente de N)
- **Teste:** Regressão linear log(N) vs log(C)
- **Métrica:** R² > 0.95 = confirmada
- **Resultado:** ✅ Confirmada para todos os valores de p testados

### Hipótese B: Assortatividade em Scale-Free
- **Base teórica:** Redes BA são dissortativas (hubs conectam a não-hubs)
- **Teste:** t-test entre BA e ER
- **Métrica:** p-value < 0.001 e |r_BA| > |r_ER|
- **Resultado:** ✅ BA: r ≈ -0.18, ER: r ≈ -0.02 (p < 0.001)

### Hipótese C: Zona Crítica Small-World
- **Base teórica:** p ∈ [0.01, 0.1] maximiza (C/C₀) / (L/L₀)
- **Teste:** Análise de métricas normalizadas
- **Métrica:** L/L₀ < 0.3 enquanto C/C₀ > 0.7
- **Resultado:** ✅ Zona crítica identificada em p = 0.01 a 0.10

---

## 📖 Referências

### Ferramentas
- **NetworkX Documentation**: https://networkx.org/documentation/stable/
- **NumPy**: https://numpy.org/doc/
- **Matplotlib**: https://matplotlib.org/stable/contents.html
- **Pandas**: https://pandas.pydata.org/docs/

### Datasets
- **SNAP (Stanford)**: https://snap.stanford.edu/data/
- **Network Repository**: https://networkrepository.com/

---

## 📊 Resultados Principais

### ✅ Projeto 100% Completo

**Fase 1:** ✅ 3 hipóteses definidas  
**Fase 2:** ✅ 540 grafos gerados + 3 hipóteses validadas  
**Fase 3:** ✅ Rede Facebook analisada e classificada (Scale-Free)  
**Fase 4:** ✅ Análise qualitativa + relatório final consolidado  

### 🏆 Principais Descobertas

1. **Clustering em ER decresce com N** (R² > 0.95)
2. **Redes BA são dissortativas** (r ≈ -0.18 vs ER r ≈ -0.02)
3. **Zona Small-World identificada** (p ∈ [0.01, 0.10])
4. **Facebook é Scale-Free** (71% similaridade, hubs concentradores)
5. **Robustez alta a falhas, baixa a ataques** (característica de Scale-Free)

### 📄 Relatório Final

**Localização:** `results/final_report/relatorio_final.txt`

**Conteúdo (125 linhas):**
- Resumo das 4 fases
- Resultados das 3 hipóteses
- Análise completa da rede Facebook
- Classificação topológica com evidências
- Top 3 vértices mais importantes
- Análise qualitativa (robustez, difusão, navegabilidade)
- Conclusões e insights

**Gráficos:** `results/final_report/all_plots.pdf`

---

## 🤝 Contribuindo

Este é um projeto acadêmico desenvolvido para a disciplina de Grafos e Redes Sociais. 

**Funcionalidades implementadas:**
- ✅ Geração automática de 540 grafos sintéticos
- ✅ 20+ métricas de análise de redes
- ✅ Validação estatística de hipóteses
- ✅ Classificação automática de topologia
- ✅ Análise qualitativa avançada
- ✅ Geração automática de relatórios
- ✅ Compilação de gráficos em PDF
- ✅ Interface interativa de linha de comando

**Sinta-se livre para:**
- Adaptar para suas próprias redes
- Adicionar novas métricas
- Testar outras hipóteses
- Analisar outras redes reais

---

## 📝 Licença

MIT License - Livre para uso acadêmico e educacional.

---

## 👨‍💻 Informações do Projeto

**Desenvolvido para:** Análise de Redes Complexas - Faculdade  
**Autor:** Gabriel, Samuel, Guilherme e Enzo  
**Data:** Novembro 2025  

---

## 🚀 Quick Links

| Link | Descrição |
|------|-----------|
| 📄 [Relatório Final](results/final_report/relatorio_final.txt) | Resultado principal |
| 📊 [Gráficos PDF](results/final_report/all_plots.pdf) | Todos os plots |
| 🌐 [Análise Facebook](results/real_network_analysis/Facebook_report.txt) | Rede analisada |
| ✅ [Hipóteses](results/hypothesis_validation/hypothesis_validation_report.txt) | Validação |
| 📖 [Estrutura](STRUCTURE.md) | Organização |
| 🚀 [Quick Start](docs/QUICKSTART.md) | Início rápido |

---

**⭐ Se este projeto foi útil, considere dar uma estrela no repositório! ⭐**
