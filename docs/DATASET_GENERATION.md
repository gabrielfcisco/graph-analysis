# 🧪 Geração e Análise de Datasets Sintéticos

Este módulo gera datasets completos de grafos sintéticos com variação sistemática de parâmetros e múltiplas instâncias para análise estatística.

## 📋 Visão Geral

O sistema gera **10 instâncias** de cada configuração de parâmetros para garantir significância estatística, seguindo as especificações do projeto.

## 🎯 Modelos Implementados

### 1. **Erdös-Renyi (ER)** - Grafos Aleatórios
- **Parâmetros variados:**
  - Tamanho (N): 500, 1000, 2000
  - Probabilidade (p): 0.005, 0.01, 0.02
- **Total:** 3 × 3 = 9 configurações × 10 instâncias = **90 grafos**

### 2. **Barabási-Albert (BA)** - Redes Livres de Escala
- **Parâmetros variados:**
  - Tamanho (N): 500, 1000, 2000
  - Arestas por passo (m): 2, 3, 5
- **Total:** 3 × 3 = 9 configurações × 10 instâncias = **90 grafos**

### 3. **Watts-Strogatz (WS)** - Small World
- **Parâmetros variados:**
  - Tamanho (N): 500, 1000, 2000
  - Grau inicial (k): 4, 6, 8
  - Prob. rewiring (p): 0.01, 0.05, 0.1, 0.3
- **Total:** 3 × 3 × 4 = 36 configurações × 10 instâncias = **360 grafos**

## 🚀 Uso

### Geração de Datasets

```bash
python generate_synthetic_datasets.py
```

Isso irá:
1. Gerar todos os grafos sintéticos (540 grafos no total)
2. Calcular todas as métricas para cada grafo
3. Salvar resultados em múltiplos formatos:
   - **CSV**: Para análise em planilhas
   - **JSON**: Para interoperabilidade
   - **Pickle**: Para carregamento rápido em Python

**Tempo estimado:** ~15-30 minutos (depende do hardware)

### Análise dos Dados

```bash
python analyze_datasets.py
```

Isso irá:
1. Carregar o dataset gerado
2. Gerar gráficos comparativos
3. Testar as 3 hipóteses
4. Criar relatório estatístico

## 📊 Métricas Calculadas

Para cada grafo, são calculadas:

### Básicas
- Número de nós e arestas
- Densidade
- Estatísticas de grau (média, mediana, desvio padrão, min, max)

### Estruturais
- Coeficiente de clustering (local médio e global)
- Caminho médio mais curto
- Diâmetro da rede
- Assortatividade de grau

### Componentes
- Número de componentes conexos
- Tamanho do maior componente
- Proporção do maior componente

## 📁 Estrutura de Saída

```
synthetic_datasets/
├── synthetic_graphs_dataset.csv      # Dataset completo
├── synthetic_graphs_dataset.json     # Formato JSON
├── synthetic_graphs_dataset.pkl      # Formato Pickle
└── synthetic_graphs_dataset_summary.csv  # Estatísticas resumidas

analysis_results/
├── metrics_by_size.png               # Métricas vs tamanho
├── model_comparison_boxplots.png     # Comparação entre modelos
├── hypothesis_a_er_clustering.png    # Teste Hipótese A
├── hypothesis_b_assortativity.png    # Teste Hipótese B
├── hypothesis_c_small_world.png      # Teste Hipótese C
└── statistical_report.txt            # Relatório completo
```

## 🔬 Hipóteses Testadas

### Hipótese A: Clustering vs Aleatoriedade
**Pergunta:** "O coeficiente de clustering em grafos ER decai conforme N aumenta?"

**Análise:**
- Plota N vs Clustering para diferentes valores de p
- Ajusta linha de tendência
- Verifica se o decaimento é linear

### Hipótese B: Assortatividade em Escala
**Pergunta:** "Redes BA são desassortativas enquanto ER são neutras?"

**Análise:**
- Compara distribuições de assortatividade entre BA e ER
- Teste estatístico t de Student
- Visualização por tamanho de rede

### Hipótese C: Small World Trade-off
**Pergunta:** "Existe uma faixa crítica de p no WS onde o caminho diminui sem sacrificar clustering?"

**Análise:**
- Plota p vs Caminho Médio e Clustering simultaneamente
- Identifica faixa crítica (normalmente 0.01 < p < 0.1)
- Visualiza trade-off em gráficos de duplo eixo

## 💡 Uso Programático

### Carregar Dataset Gerado

```python
import pandas as pd

# Carregar CSV
df = pd.read_csv('synthetic_datasets/synthetic_graphs_dataset.csv')

# Filtrar por modelo
er_data = df[df['model'] == 'Erdos-Renyi']
ba_data = df[df['model'] == 'Barabasi-Albert']
ws_data = df[df['model'] == 'Watts-Strogatz']

# Filtrar por tamanho
large_graphs = df[df['n'] == 2000]

# Estatísticas por grupo
stats = df.groupby(['model', 'n'])['avg_clustering'].agg(['mean', 'std'])
print(stats)
```

### Gerar Configuração Personalizada

```python
from generate_synthetic_datasets import SyntheticDatasetGenerator

# Criar gerador
gen = SyntheticDatasetGenerator(output_dir='custom_data', n_instances=20)

# Gerar apenas ER com parâmetros específicos
gen.generate_erdos_renyi_dataset(
    sizes=[1000, 5000], 
    probabilities=[0.001, 0.005]
)

# Salvar
df = gen.save_results('custom_er_dataset')
```

### Análise Customizada

```python
from analyze_datasets import DatasetAnalyzer

# Criar analisador
analyzer = DatasetAnalyzer('synthetic_datasets/synthetic_graphs_dataset.csv')

# Gerar apenas gráficos específicos
analyzer.plot_er_clustering_hypothesis()
analyzer.plot_ba_vs_er_assortativity()

# Obter DataFrame
df = analyzer.df

# Análise customizada
print(df.groupby('model')['assortativity'].describe())
```

## 📈 Exemplos de Resultados Esperados

### Erdös-Renyi (ER)
- **Clustering:** Baixo (~0.01 para p=0.01)
- **Assortatividade:** Próximo de 0 (neutro)
- **Distribuição de grau:** Poisson (pico único)

### Barabási-Albert (BA)
- **Clustering:** Baixo a moderado (~0.01-0.05)
- **Assortatividade:** Negativo (-0.1 a -0.3) - desassortativo
- **Distribuição de grau:** Lei de potência (cauda longa)

### Watts-Strogatz (WS)
- **Clustering:** Alto para p baixo (>0.3), diminui com p
- **Caminho médio:** Alto para p=0, baixo para p>0.01
- **Trade-off:** Região crítica em 0.01 < p < 0.1

## 🔧 Customização

### Modificar Parâmetros

Edite o arquivo `generate_synthetic_datasets.py`:

```python
# Linha ~550 - função main()

# Erdös-Renyi
ER_SIZES = [500, 1000, 2000, 5000]  # Adicione mais tamanhos
ER_PROBS = [0.005, 0.01, 0.02, 0.05]  # Adicione mais probabilidades

# Barabási-Albert
BA_M_VALUES = [2, 3, 5, 10]  # Teste valores maiores de m

# Watts-Strogatz
WS_PROBS = [0.0, 0.01, 0.05, 0.1, 0.2, 0.5, 1.0]  # Mais pontos
```

### Adicionar Métricas

Edite a seção de resultados em cada método `generate_*_dataset()`:

```python
result = {
    # ... métricas existentes ...
    
    # Adicionar nova métrica
    'nova_métrica': calcular_nova_metrica(G),
}
```

## ⚡ Otimizações

- Usa amostragem automática para grafos > 5000 nós
- Progress bars (tqdm) para acompanhamento
- Salvamento incremental possível (modificar código)
- Paralelização futura: usar `multiprocessing`

## 📚 Referências

- **NetworkX**: https://networkx.org/
- **Erdös-Renyi**: Newman (2010), Chapter 12
- **Barabási-Albert**: Barabási & Albert (1999), Science
- **Watts-Strogatz**: Watts & Strogatz (1998), Nature

## ⚠️ Notas Importantes

1. **Memória:** Grafos grandes consomem RAM. Para N>10000, considere processar em lotes.
2. **Tempo:** Cálculo de métricas para 540 grafos pode levar 15-30 minutos.
3. **Seeds:** Usar seeds diferentes garante reprodutibilidade E variabilidade.
4. **Componentes:** Grafos ER com p baixo podem ser desconexos - métricas de caminho consideram apenas o maior componente.

## 🎓 Para o Projeto

Este módulo cobre completamente a **Fase 2.1** do projeto:
- ✅ Geração de datasets com variação de parâmetros
- ✅ Múltiplas instâncias (10) por configuração
- ✅ Três modelos (ER, BA, WS)
- ✅ Extração completa de métricas
- ✅ Preparado para análise das hipóteses

**Próximo passo:** Use `analyze_datasets.py` para validar as hipóteses (Fase 2.3)!
