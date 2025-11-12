# 🚀 Guia de Início Rápido

Este guia mostra como executar o projeto passo a passo.

---

## ⚡ Opção 1: Teste Rápido (2-5 minutos)

Para testar o sistema sem esperar muito:

```bash
python quick_test.py
```

Isso irá:
- Gerar ~27 grafos pequenos (n=100, 200)
- Calcular todas as métricas
- Perguntar se você quer analisar
- Gerar gráficos de teste

**Ideal para:** Verificar se tudo está funcionando.

---

## 🎯 Opção 2: Pipeline Completo (20-40 minutos)

Para executar a análise completa do projeto:

```bash
python run_pipeline.py
```

Escolha a **Opção 1** no menu.

Isso irá:
1. Gerar 540 grafos sintéticos (15-30 min)
2. Calcular todas as métricas
3. Analisar e gerar gráficos (2-5 min)
4. Testar as 3 hipóteses
5. Criar relatório estatístico

**Ideal para:** Executar o projeto completo.

---

## 📋 Pré-requisitos

### 1. Instalar Python 3.8+

Verifique sua versão:
```bash
python3 --version
```

### 2. Instalar Dependências

```bash
pip install -r requirements.txt
```

Ou instalar manualmente:
```bash
pip install networkx pandas numpy matplotlib seaborn scipy tqdm
```

### 3. Verificar Instalação

Execute o teste rápido:
```bash
python quick_test.py
```

---

## 📊 Opção 3: Execução Manual

### Passo 1: Gerar Datasets

```bash
python generate_synthetic_datasets.py
```

**Tempo:** 15-30 minutos  
**Output:** `synthetic_datasets/synthetic_graphs_dataset.csv`

### Passo 2: Analisar Datasets

```bash
python analyze_datasets.py
```

**Tempo:** 2-5 minutos  
**Output:** `analysis_results/*.png` e `statistical_report.txt`

---

## 🔍 Opção 4: Exploração Interativa

### Análise Individual

```python
from network_metrics import NetworkMetrics, create_barabasi_albert

# Criar e analisar um grafo
G = create_barabasi_albert(n=1000, m=3, seed=42)
nm = NetworkMetrics(G)
metrics = nm.compute_all_metrics()

print(metrics)
```

### Carregar Dataset Gerado

```python
import pandas as pd

# Carregar
df = pd.read_csv('synthetic_datasets/synthetic_graphs_dataset.csv')

# Filtrar
er_data = df[df['model'] == 'Erdos-Renyi']
large_graphs = df[df['n'] == 2000]

# Estatísticas
print(df.groupby('model')['avg_clustering'].mean())
```

---

## 📁 Estrutura de Resultados

Após execução completa:

```
graph-analisis/
├── synthetic_datasets/              # Datasets gerados
│   ├── synthetic_graphs_dataset.csv (principal)
│   ├── synthetic_graphs_dataset.json
│   └── synthetic_graphs_dataset.pkl
│
└── analysis_results/                # Análises
    ├── metrics_by_size.png
    ├── model_comparison_boxplots.png
    ├── hypothesis_a_er_clustering.png
    ├── hypothesis_b_assortativity.png
    ├── hypothesis_c_small_world.png
    └── statistical_report.txt
```

---

## ⚙️ Customização

### Modificar Parâmetros do Dataset

Edite `generate_synthetic_datasets.py`, linha ~550:

```python
# Erdös-Renyi
ER_SIZES = [500, 1000, 2000, 5000]  # Adicione tamanhos
ER_PROBS = [0.005, 0.01, 0.02]      # Adicione probabilidades

# Barabási-Albert  
BA_M_VALUES = [2, 3, 5, 10]         # Adicione valores de m

# Watts-Strogatz
WS_PROBS = [0.01, 0.05, 0.1, 0.3]   # Adicione probs de rewiring
```

### Ajustar Número de Instâncias

```python
N_INSTANCES = 10  # Padrão: 10 seeds por configuração
```

---

## 🐛 Troubleshooting

### Problema: "Módulo não encontrado"

**Solução:**
```bash
pip install -r requirements.txt
```

### Problema: "Dataset não encontrado"

**Solução:** Execute a geração primeiro:
```bash
python generate_synthetic_datasets.py
```

### Problema: "Muito lento"

**Soluções:**
1. Use `quick_test.py` para teste
2. Reduza tamanhos dos grafos
3. Reduza número de instâncias
4. Use hardware mais potente

### Problema: "Memória insuficiente"

**Soluções:**
1. Reduza tamanhos máximos (ex: max 1000)
2. Processe em lotes menores
3. Aumente `sample_ratio` para grafos grandes

---

## 📈 Métricas de Performance

| Configuração | Tempo Estimado |
|--------------|----------------|
| Teste rápido (quick_test.py) | 2-5 minutos |
| Dataset completo (540 grafos) | 15-30 minutos |
| Análise | 2-5 minutos |
| **Total** | **~20-40 minutos** |

**Hardware de referência:** MacBook Pro M1/M2 ou similar

---

## 💡 Dicas

1. **Primeira vez?** Execute `quick_test.py` primeiro
2. **Erro de instalação?** Use ambiente virtual:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Quer personalizar?** Leia `DATASET_GENERATION.md`
4. **Dúvidas sobre métricas?** Veja `README.md`

---

## 📚 Documentação

- **README.md** - Visão geral completa
- **DATASET_GENERATION.md** - Detalhes de geração
- **PROJECT_SUMMARY.md** - Status e resumo
- **QUICKSTART.md** - Este arquivo

---

## ✅ Checklist de Execução

- [ ] Python 3.8+ instalado
- [ ] Dependências instaladas (`pip install -r requirements.txt`)
- [ ] Teste rápido executado (`python quick_test.py`)
- [ ] Pipeline completo executado (`python run_pipeline.py`)
- [ ] Resultados verificados em `analysis_results/`
- [ ] Gráficos revisados
- [ ] Relatório estatístico lido

---

## 🎯 Próximos Passos (Fase 3)

Após completar a Fase 2:

1. Carregar rede real (US Power Grid, Email, etc.)
2. Gerar grafos sintéticos "gêmeos"
3. Comparar distribuições
4. Classificar topologia
5. Gerar relatório final

---

## 🆘 Suporte

**Problemas?** Verifique:
1. Todas as dependências instaladas?
2. Python 3.8+ sendo usado?
3. Dataset foi gerado antes de analisar?

**Dúvidas sobre o código?**
- Todos os arquivos têm docstrings
- Exemplos de uso em `example_analysis.py`
- Comentários inline explicativos

---

**Boa análise! 🚀**
