# 🚀 GUIA RÁPIDO - Como Usar o Projeto

## ✅ Status: PROJETO 100% COMPLETO

Todas as 4 fases foram implementadas e testadas!

---

## 📋 Opções de Execução

### Opção 1: Análise Completa Individual (RECOMENDADO)
Execute análise topológica + qualitativa + relatório final de uma vez:

```bash
python run_complete_analysis.py
```

**Escolha uma rede:**
- `1` - Karate Club (34 nós) ⚡ Rápido (1-2 min)
- `2` - ego-Twitter (81k nós) ⏰ Muito lento (30-60 min)
- `3` - Facebook (4k nós) ⏱️ Moderado (10 min)
- `4` - Email-Eu-Core (1k nós) ⚡ Rápido (2-3 min)
- `5` - CA-GrQc (5k nós) ⏱️ Moderado (10-15 min)

**Resultado:** Análise completa com todos os relatórios e gráficos!

---

### Opção 2: Executar por Fases

#### Fase 3: Análise de Rede Real
```bash
python run_phase3.py
```
Gera: classificação topológica + top vértices

#### Fase 4: Relatório Final
```bash
python run_phase4.py
```
Gera: análise qualitativa + PDF com gráficos + relatório final

---

### Opção 3: Análise de Hipóteses (Fase 2)
```bash
# Gerar 540 grafos sintéticos
python generate_synthetic_datasets.py

# Validar 3 hipóteses estatisticamente
python validate_hypotheses.py
```

---

## 📁 Onde Encontrar os Resultados

### Relatório Principal
📄 **`final_report/relatorio_final.txt`**
- Análise completa das 4 fases
- Hipóteses validadas
- Classificação da rede real
- Top 3 vértices
- Análise qualitativa (robustez, difusão, navegabilidade)

### Gráficos Compilados
📊 **`final_report/all_plots.pdf`**
- Todos os gráficos em um único PDF

### Análise da Rede Real
📁 **`real_network_analysis/`**
- `[network]_degree_distribution.png` - Comparação Real vs Sintéticos
- `[network]_report.txt` - Relatório individual

### Validação de Hipóteses
📁 **`hypothesis_validation/`** (se executou Fase 2)
- `hypothesis_a_er_clustering.png` - Regressão linear
- `hypothesis_b_assortativity.png` - Teste t
- `hypothesis_c_small_world.png` - Trade-off L vs C

---

## 💡 Exemplos de Uso Rápido

### Analisar Karate Club (Mais Rápido)
```bash
echo "1" | python run_complete_analysis.py
```

### Analisar Email Network (Balanceado)
```bash
echo "4" | python run_complete_analysis.py
```

### Usar Biblioteca no Seu Código
```python
from network_metrics import NetworkMetrics
import networkx as nx

# Criar ou carregar seu grafo
G = nx.karate_club_graph()

# Calcular métricas
nm = NetworkMetrics(G)
metrics = nm.compute_all_metrics()

print(f"Clustering: {metrics['clustering']['avg_clustering_coefficient']}")
print(f"Caminho médio: {metrics['path_metrics']['avg_shortest_path']}")
```

---

## 🎯 Checklist de Verificação

Após executar, verifique se estes arquivos existem:

- [ ] `final_report/relatorio_final.txt`
- [ ] `final_report/all_plots.pdf`
- [ ] `final_report/executive_summary.md`
- [ ] `real_network_analysis/[network]_degree_distribution.png`
- [ ] `real_network_analysis/[network]_report.txt`

---

## ⚡ Dicas

### Para Execução Rápida
- Use **Karate Club** (opção 1) para testar - leva 1-2 minutos
- Evite **Twitter** (opção 2) a menos que tenha tempo - leva 30-60 minutos

### Para Melhor Análise
- Use **Email-Eu-Core** (opção 4) - balanceamento perfeito entre tamanho e tempo
- Ou **Facebook** (opção 3) se quiser rede social maior

### Para Redes Grandes
- O código automaticamente usa **amostragem** para N > 5000
- Betweenness usa apenas 15% dos nós
- Isso mantém execução razoável

---

## 📊 O Que Você Vai Obter

### 1. Classificação Topológica
A rede será classificada como:
- **Scale-Free** (lei de potência, hubs)
- **Small-World** (alto clustering + caminho curto)
- **Random** (distribuição homogênea)

### 2. Vértices Importantes
Top 3 nós mais importantes com justificativas:
- Hub (alto grau)
- Ponte (alta betweenness)
- Central (alta closeness)

### 3. Análise Qualitativa
- **Robustez:** Tolerância a falhas vs ataques
- **Difusão:** Velocidade de propagação de informação
- **Navegabilidade:** Facilidade de busca/roteamento

### 4. Comparação Visual
Gráficos comparando a rede real com 3 modelos sintéticos equivalentes

---

## 🆘 Troubleshooting

### "Demora muito tempo"
- Use rede menor (Karate ou Email)
- Ou aguarde - pode levar até 1 hora para redes grandes

### "Arquivo não encontrado"
- Execute `python run_phase3.py` primeiro
- Depois `python run_phase4.py`

### "Erro de importação"
- Instale dependências: `pip install -r requirements.txt`

---

## 📚 Documentação Completa

- **README.md** - Visão geral e instalação
- **PHASE3_GUIDE.md** - Guia detalhado da Fase 3
- **PROJECT_COMPLETE.md** - Status completo do projeto
- **QUICKSTART.md** - Início rápido

---

## 🎓 Para Entender o Código

### Módulos Principais
- `network_metrics.py` - Biblioteca de métricas
- `load_real_network.py` - Carrega redes reais
- `analyze_real_network.py` - Análise topológica
- `qualitative_analysis.py` - Análise qualitativa
- `final_report_generator.py` - Gera relatórios

### Scripts de Execução
- `run_complete_analysis.py` - Tudo em um
- `run_phase3.py` - Só topológica
- `run_phase4.py` - Só relatório

---

## ✨ Resultado Final

Após executar, você terá:
- ✅ Classificação da rede (Scale-Free/Small-World/Random)
- ✅ Top 3 nós mais importantes
- ✅ Análise de robustez, difusão e navegabilidade
- ✅ Gráficos comparativos em PDF
- ✅ Relatório completo em texto

**Tudo pronto para apresentação ou entrega acadêmica!**

---

**🎉 Projeto desenvolvido e testado - pronto para uso!**
