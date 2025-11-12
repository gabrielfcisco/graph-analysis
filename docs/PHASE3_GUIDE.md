# 🌍 Guia Completo - Fase 3: Análise de Rede Real

Este documento descreve em detalhes a **Fase 3** do projeto de análise de redes complexas.

## 📋 Visão Geral

A Fase 3 consiste em:
1. **Passo 3.1:** Carregar uma rede real
2. **Passo 3.2:** Gerar grafos sintéticos "gêmeos" (ER, BA, WS)
3. **Passo 3.3:** Classificar a topologia da rede real
4. **Passo 3.4:** Identificar os vértices mais importantes

## 🚀 Execução Rápida

```bash
python run_phase3.py
```

Este script executa **todos os 4 passos** de forma automática e interativa.

---

## 📥 Passo 3.1: Carregamento de Rede Real

### Redes Disponíveis

O sistema oferece **5 redes reais pré-configuradas**:

| Rede | Nós | Arestas | Domínio | Fonte |
|------|-----|---------|---------|-------|
| **Karate Club** | 34 | 78 | Social | Zachary (1977) |
| **US Power Grid** | 4941 | 6594 | Infraestrutura | Watts & Strogatz |
| **Facebook** | 4039 | 88234 | Social | SNAP Stanford |
| **Email-Eu-Core** | 1005 | 25571 | Comunicação | SNAP Stanford |
| **CA-GrQc** | 5242 | 14496 | Colaboração | SNAP Stanford |

### Como usar

#### Opção 1: Menu Interativo
```python
from load_real_network import RealNetworkLoader

loader = RealNetworkLoader()
result = loader.load_interactive()

if result:
    G, network_id, info = result
    print(f"Carregado: {network_id}")
    print(f"Nós: {info['num_nodes']}")
```

#### Opção 2: Carregamento Direto
```python
loader = RealNetworkLoader()

# Carregar rede específica
G, info = loader.load_karate_club()
# ou
G, info = loader.load_us_power_grid()
# ou
G, info = loader.load_facebook_combined()
```

#### Opção 3: Rede Customizada
```python
loader = RealNetworkLoader()
G, info = loader.load_from_edgelist(
    'minha_rede.txt',
    delimiter=' ',
    network_id='MinhaRede'
)
```

### Processamento Automático

Todas as redes são automaticamente processadas:
- ✅ **Extraída maior componente conexa (LCC)**
- ✅ **Nós renumerados** (0 a N-1)
- ✅ **Convertida para não-direcionada**
- ✅ **Download automático** (se necessário)

---

## 🧬 Passo 3.2: Geração de Gêmeos Sintéticos

O sistema gera **3 grafos sintéticos** que "imitam" a rede real:

### Objetivo
Criar grafos com:
- **Mesmo número de nós (N)** da rede real
- **Grau médio (⟨k⟩) mais próximo possível**

### Modelos Gerados

#### 1. Erdös-Renyi (ER)
```
p = ⟨k⟩ / (N - 1)
```
- **Característica:** Distribuição de grau aleatória
- **Uso:** Baseline para comparação

#### 2. Barabási-Albert (BA)
```
m = max(1, int(⟨k⟩ / 2))
```
- **Característica:** Scale-Free (lei de potência)
- **Uso:** Teste de presença de hubs

#### 3. Watts-Strogatz (WS)
```
k = round(⟨k⟩)  # deve ser par
p = 0.1
```
- **Característica:** Small-World (alto clustering + caminho curto)
- **Uso:** Teste de propriedades de mundo pequeno

### Exemplo de Output

```
🧬 PASSO 3.2: GERANDO GÊMEOS SINTÉTICOS

Parâmetros alvo:
   N = 4039
   ⟨k⟩ = 43.69

1️⃣  Gerando Erdös-Renyi...
   ✓ ER criado: p=0.010820, ⟨k⟩=43.72

2️⃣  Gerando Barabási-Albert...
   ✓ BA criado: m=21, ⟨k⟩=41.99

3️⃣  Gerando Watts-Strogatz...
   ✓ WS criado: k=44, p=0.1, ⟨k⟩=44.00
```

---

## 🔬 Passo 3.3: Classificação Topológica

### Objetivo
Determinar se a rede real é:
- **Scale-Free** (livre de escala)
- **Small-World** (mundo pequeno)
- **Random** (aleatória)

### Critérios de Classificação

#### 1. Distribuição de Grau
- **Scale-Free:** Segue lei de potência P(k) ∝ k^(-γ)
  - Plot log-log é aproximadamente linear
  - R² > 0.8 no ajuste linear
  - Slope < -1

#### 2. Clustering vs Caminho Médio
- **Small-World:** 
  - Clustering alto: C >> C_random
  - Caminho curto: L ≈ L_random
  - Tipicamente: C > 3 × C_ER e L < 10

#### 3. Assortatividade
- **Scale-Free:** Geralmente desassortativo (r < -0.1)
- **Random:** Próximo de zero (|r| < 0.1)

#### 4. Heterogeneidade de Grau
- **Scale-Free:** σ_k > ⟨k⟩ (alta variância)
- **Random:** σ_k ≈ √⟨k⟩ (baixa variância)

### Visualização

O sistema gera **2 plots comparativos**:

1. **Escala Linear:** Visão geral da distribuição
2. **Escala Log-Log:** Identificação de lei de potência

**Cores:**
- 🖤 **Preto:** Rede Real
- 🟢 **Verde:** Erdös-Renyi
- 🔴 **Vermelho:** Barabási-Albert
- 🟦 **Azul:** Watts-Strogatz

### Exemplo de Resultado

```
🎯 CLASSIFICAÇÃO FINAL

📌 A rede 'Facebook' é classificada como:

   ➤ SCALE-FREE

📝 Justificativa:
   • Distribuição de grau segue lei de potência (R²=0.892)
   • Desassortativo (-0.184) → Típico de Scale-Free
   • Alta heterogeneidade de grau → Hubs presentes

📈 Similaridade com modelos:
   Scale-Free: 71.43%
   Small-World: 28.57%
   Random: 0.00%
```

---

## 🎯 Passo 3.4: Análise de Centralidades

### Objetivo
Identificar os **Top 3 vértices mais importantes** da rede.

### Métricas Utilizadas

#### 1. Degree Centrality (Grau)
```
C_D(v) = k_v / (N - 1)
```
- **Significado:** Vértices com muitas conexões
- **Interpretação:** **Hubs** - nós altamente conectados

#### 2. Betweenness Centrality (Intermediação)
```
C_B(v) = Σ (σ_st(v) / σ_st)
```
- **Significado:** Vértices que conectam comunidades
- **Interpretação:** **Pontes** - nós críticos para comunicação

#### 3. Closeness Centrality (Proximidade)
```
C_C(v) = (N - 1) / Σ d(v, u)
```
- **Significado:** Vértices próximos de todos os outros
- **Interpretação:** **Bem posicionados** - alcançam a rede rapidamente

### Score Combinado

```
Score(v) = [C_D(v) + C_B(v) + C_C(v)] / 3
```

O sistema ranqueia vértices pelo **score combinado**, garantindo que:
- Hubs importantes sejam identificados
- Pontes cruciais sejam reconhecidas
- Posições estratégicas sejam valorizadas

### Exemplo de Output

```
⭐ Top 3 - Score Combinado:

1. Nó 107: 0.5234
   → Grau: 1045
   → Degree centrality: 0.2587
   → Betweenness: 0.3421
   → Closeness: 0.6345
   ✓ Hub principal da rede
   ✓ Ponte crucial entre comunidades
   ✓ Bem posicionado globalmente

2. Nó 1684: 0.4567
   → Grau: 792
   → Degree centrality: 0.1960
   → Betweenness: 0.2987
   → Closeness: 0.5987
   ✓ Hub principal da rede
   ✓ Ponte crucial entre comunidades

3. Nó 348: 0.3891
   → Grau: 624
   → Degree centrality: 0.1545
   → Betweenness: 0.2456
   → Closeness: 0.5678
   ✓ Ponte crucial entre comunidades
```

### Interpretação

**Por que estes vértices são importantes?**

- **Nó 107:** Combina alta conectividade + posição de ponte + localização central
  - Remoção causaria fragmentação da rede
  - Ideal para propagação de informação
  - Controla fluxo entre comunidades

- **Nó 1684:** Alto grau + intermediação
  - Também é hub, mas menos central que #107
  - Importante para robustez da rede

- **Nó 348:** Betweenness alto relativo ao grau
  - Ponte "escondida" - menos óbvia, mas crucial
  - Conecta partes específicas da rede

---

## 📊 Outputs Gerados

Após execução completa, o diretório `real_network_analysis/` contém:

### Arquivos

1. **`[network_name]_degree_distribution.png`**
   - Comparação Real vs Sintéticos
   - Escalas linear e log-log
   - Alta resolução (300 DPI)

2. **`[network_name]_report.txt`**
   - Relatório completo em texto
   - Classificação + justificativa
   - Top 3 vértices + análise

### Exemplo de Estrutura

```
real_network_analysis/
├── Facebook_degree_distribution.png
├── Facebook_report.txt
├── Karate_Club_degree_distribution.png
└── Karate_Club_report.txt
```

---

## 🔧 Uso Avançado

### Análise Programática

```python
from load_real_network import RealNetworkLoader
from analyze_real_network import RealNetworkAnalyzer

# Carregar rede
loader = RealNetworkLoader()
G, network_id, info = loader.load_facebook_combined()

# Análise completa
analyzer = RealNetworkAnalyzer(G, network_id)

# Executar passos individuais
analyzer.generate_synthetic_twins(seed=42)
analyzer.compute_all_metrics()
classification = analyzer.classify_topology()
centralities = analyzer.analyze_centralities(top_k=5)

# Ou tudo de uma vez
results = analyzer.full_analysis()
```

### Personalização

#### Alterar seed dos sintéticos
```python
analyzer.generate_synthetic_twins(seed=123)
```

#### Analisar mais vértices
```python
centralities = analyzer.analyze_centralities(top_k=10)
```

#### Acessar métricas individualmente
```python
real_metrics = analyzer.metrics['Real']
er_metrics = analyzer.metrics['ER']

print(f"Clustering real: {real_metrics['clustering']['avg_clustering_coefficient']}")
print(f"Clustering ER: {er_metrics['clustering']['avg_clustering_coefficient']}")
```

---

## ⚡ Otimizações

Para redes grandes (N > 5000):
- **Betweenness:** Amostragem de 15% dos nós
- **Path metrics:** Aproximação por amostragem
- **Progresso:** Barras de progresso via tqdm

---

## 🎓 Referências

### Redes Reais
- **Karate Club:** Zachary, W. (1977). "An Information Flow Model for Conflict and Fission in Small Groups"
- **SNAP Dataset:** https://snap.stanford.edu/data/

### Classificação
- **Barabási, A.L.** - Network Science, Capítulo 4 (Scale-Free Networks)
- **Watts, D.J. & Strogatz, S.H.** - "Collective dynamics of 'small-world' networks" (1998)
- **Newman, M.E.J.** - "Assortative mixing in networks" (2002)

### Centralidades
- **Freeman, L.C.** - "Centrality in social networks conceptual clarification" (1978)
- **Brandes, U.** - "A faster algorithm for betweenness centrality" (2001)

---

## 💡 Dicas

✅ **Escolha redes adequadas:**
   - Para testes rápidos: Karate Club (34 nós)
   - Para análise robusta: Facebook, Email, CA-GrQc (1000-5000 nós)
   - Evitar: US Power Grid é muito grande para alguns cálculos

✅ **Interprete com contexto:**
   - Redes sociais tendem a ser assortativas
   - Redes tecnológicas tendem a ser desassortativas
   - Classificação depende do domínio

✅ **Verifique conectividade:**
   - Sistema extrai automaticamente LCC
   - Se LCC << N original, rede pode ser fragmentada

---

**Desenvolvido para Fase 3 - Análise de Redes Complexas**  
**Última atualização:** Novembro 2025
