# 📊 Projeto de Análise de Redes Complexas

Projeto para análise comparativa entre grafos sintéticos (Erdös-Renyi, Barabási-Albert, Watts-Strogatz) e redes reais.

## 🎯 Objetivos

- Análise de modelos de grafos sintéticos
- Comparação com redes reais
- Teste de hipóteses sobre propriedades de redes
- Cálculo eficiente de métricas para grafos grandes (> 5000 nós)

## 📁 Estrutura do Projeto

```
graph-analisis/
│
├── network_metrics.py                 # Módulo principal com métricas
├── example_analysis.py                # Scripts de exemplo básicos
├── generate_synthetic_datasets.py     # Geração de datasets (Fase 2.1)
├── analyze_datasets.py                # Análise e visualização
├── validate_hypotheses.py             # Validação de hipóteses (Fase 2.3)
├── run_pipeline.py                    # Pipeline completo automatizado
│
├── load_real_network.py               # Carregamento de redes reais (Fase 3.1)
├── analyze_real_network.py            # Análise comparativa (Fase 3.2-3.4)
├── run_phase3.py                      # Execução completa da Fase 3
│
├── requirements.txt                   # Dependências Python
├── README.md                          # Este arquivo
├── DATASET_GENERATION.md              # Doc. geração de datasets
└── projeto-passo-a-passo.txt          # Roteiro completo
│
├── synthetic_datasets/                # Datasets gerados
│   ├── synthetic_graphs_dataset.csv
│   ├── synthetic_graphs_dataset.json
│   └── synthetic_graphs_dataset.pkl
│
├── hypothesis_validation/             # Resultados hipóteses (Fase 2.3)
│   ├── hypothesis_a_er_clustering.png
│   ├── hypothesis_b_assortativity.png
│   ├── hypothesis_c_small_world.png
│   └── hypothesis_validation_report.txt
│
└── real_network_analysis/             # Análises Fase 3
    ├── [network_name]_degree_distribution.png
    ├── [network_name]_report.txt
    └── ...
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

### 🚀 Quick Start - Pipeline Completo

Para executar **tudo de uma vez** (geração + análise):

```bash
python run_pipeline.py
```

Este script interativo permite:
1. Executar pipeline completo (gerar 540 grafos + análises)
2. Apenas gerar datasets
3. Apenas analisar datasets existentes
4. Ver estatísticas rápidas

**Tempo total estimado:** 20-40 minutos para pipeline completo.

---

### 📊 Geração de Datasets Sintéticos (Fase 2.1)

Gerar 540 grafos sintéticos com variação sistemática de parâmetros:

```bash
python generate_synthetic_datasets.py
```

**O que faz:**
- Gera 90 grafos Erdös-Renyi (3 tamanhos × 3 probs × 10 seeds)
- Gera 90 grafos Barabási-Albert (3 tamanhos × 3 m × 10 seeds)
- Gera 360 grafos Watts-Strogatz (3 tamanhos × 3 k × 4 p × 10 seeds)
- Calcula todas as métricas para cada grafo
- Salva em CSV, JSON e Pickle

**Resultado:** Dataset completo em `synthetic_datasets/`

---

### 📈 Análise e Visualização

Analisar datasets gerados e testar hipóteses:

```bash
python analyze_datasets.py
```

**O que faz:**
- Carrega dataset de `synthetic_datasets/`
- Gera gráficos comparativos entre modelos
- Testes estatísticos completos
- Cria relatório estatístico

**Resultado:** Gráficos e relatórios em `analysis_results/`

---

### 🔬 Validação Detalhada de Hipóteses (Passo 2.3)

Para validação específica das 3 hipóteses com análises textuais:

```bash
python validate_hypotheses.py
```

**O que faz:**
- ✅ **Hipótese A:** Testa decaimento linear do clustering em ER
  - Ajuste linear N vs Clustering
  - Análise de R² e significância
  - Conclusão para cada valor de p
  
- ✅ **Hipótese B:** Compara assortatividade BA vs ER
  - Teste t de Student
  - Boxplots e histogramas
  - Interpretação estatística
  
- ✅ **Hipótese C:** Identifica zona crítica Small World
  - Métricas normalizadas
  - Trade-off L vs C
  - Faixa crítica de p

**Resultado:** Gráficos específicos e relatório em `hypothesis_validation/`

---

### 🌍 Análise de Rede Real (Fase 3)

Para análise completa de uma rede real:

```bash
python run_phase3.py
```

**O que faz:**
- 📥 **Passo 3.1:** Carrega rede real (menu interativo com 5 redes disponíveis)
  - Karate Club (34 nós)
  - US Power Grid (4941 nós)
  - Facebook (4039 nós)
  - Email-Eu-Core (1005 nós)
  - CA-GrQc (5242 nós)
  
- 🧬 **Passo 3.2:** Gera gêmeos sintéticos (ER, BA, WS) com mesmo N e ⟨k⟩
  
- 🔬 **Passo 3.3:** Classifica topologia da rede real
  - Análise de distribuição de grau (log-log)
  - Comparação com modelos
  - Classificação: Scale-Free, Small-World ou Random
  
- 🎯 **Passo 3.4:** Identifica vértices mais importantes
  - Degree Centrality (hubs)
  - Betweenness Centrality (pontes)
  - Closeness Centrality (centralidade)
  - Top 3 vértices com justificativa

**Resultado:** Gráficos comparativos e relatório em `real_network_analysis/`

---

### 🔬 Exemplo Rápido - Análise Individual

```python
from network_metrics import NetworkMetrics, create_barabasi_albert

# Criar rede
G = create_barabasi_albert(n=1000, m=3, seed=42)

# Calcular métricas
nm = NetworkMetrics(G, sample_ratio=0.15)
metrics = nm.compute_all_metrics()

# Ver resultados
print(metrics['degree_metrics'])
print(metrics['clustering'])
```

### 🎨 Exemplo - Visualização Personalizada

```bash
python example_analysis.py
```

## 📊 Métricas Disponíveis

### Classe `NetworkMetrics`

A classe principal oferece métodos modulares para:

#### Métricas Básicas
- `basic_info()` - Informações gerais do grafo
- `degree_metrics()` - Estatísticas de grau
- `degree_distribution()` - Distribuição de graus

#### Clustering
- `clustering_coefficient()` - Coeficiente de agrupamento (local e global)

#### Caminhos e Distâncias
- `path_metrics()` - Caminho médio e diâmetro
- Usa amostragem para grafos > 5000 nós

#### Assortatividade
- `assortativity()` - Coeficiente de assortatividade de grau

#### Centralidades
- `centrality_metrics()` - Múltiplas centralidades:
  - Degree Centrality
  - Closeness Centrality
  - Betweenness Centrality (com amostragem)
  - Eigenvector Centrality

#### Componentes
- `component_analysis()` - Análise de componentes conexos

#### Análise Completa
- `compute_all_metrics()` - Calcula todas as métricas de uma vez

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

## 📈 Análise das Hipóteses (Parte 1)

### Hipótese A: Clustering vs Aleatoriedade
```python
sizes = [500, 1000, 2000, 5000]
p = 0.01
for n in sizes:
    G = create_erdos_renyi(n, p, seed=42)
    nm = NetworkMetrics(G)
    metrics = nm.clustering_coefficient()
    print(f"n={n}: clustering={metrics['avg_clustering_coefficient']:.4f}")
```

### Hipótese B: Assortatividade em Escala
```python
# Barabási-Albert
G_ba = create_barabasi_albert(1000, 3, seed=42)
nm_ba = NetworkMetrics(G_ba)
assort_ba = nm_ba.assortativity()

# Erdös-Renyi
G_er = create_erdos_renyi(1000, 0.006, seed=42)
nm_er = NetworkMetrics(G_er)
assort_er = nm_er.assortativity()

print(f"BA: {assort_ba['degree_assortativity']:.4f}")
print(f"ER: {assort_er['degree_assortativity']:.4f}")
```

### Hipótese C: Small World Trade-off
```python
n, k = 1000, 6
probabilities = [0.0, 0.01, 0.05, 0.1, 0.2, 0.5, 1.0]

for p in probabilities:
    G = create_watts_strogatz(n, k, p, seed=42)
    nm = NetworkMetrics(G)
    metrics_path = nm.path_metrics()
    metrics_clust = nm.clustering_coefficient()
    print(f"p={p}: L={metrics_path['avg_shortest_path']:.2f}, "
          f"C={metrics_clust['avg_clustering_coefficient']:.4f}")
```

## 📚 Exemplos de Output

### Métricas Básicas
```
num_nodes: 1000
num_edges: 2994
density: 0.005994
avg_degree: 5.988
```

### Top Nós por Centralidade
```
Top 5 Degree Centrality:
  Nó 15: 0.1234
  Nó 42: 0.1123
  Nó 87: 0.0987
  ...
```

## 🎨 Visualizações

Os scripts de exemplo geram automaticamente:

1. **degree_distribution.png** - Distribuição de graus (linear e log-log)
2. **model_comparison.png** - Comparação entre os 3 modelos
3. **parameter_variation.png** - Efeito de variação de parâmetros

## 📖 Referências

- **NetworkX Documentation**: https://networkx.org/documentation/stable/
- **Barabási, A.L.** - Network Science (2016)
- **Newman, M.E.J.** - Networks: An Introduction (2010)

## 🤝 Contribuindo

Este é um projeto acadêmico. Sinta-se livre para adaptar conforme suas necessidades.

## 📝 Licença

MIT License - Livre para uso acadêmico e educacional.

---

**Desenvolvido para**: Análise de Redes Complexas - Faculdade  
**Autor**: Gabriel  
**Data**: Novembro 2025
