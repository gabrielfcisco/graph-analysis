# 📁 Estrutura do Projeto

## 🗂️ Organização de Pastas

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

---

## 🚀 Como Usar

### Análise Completa (Recomendado)
```bash
python scripts/run_complete_analysis.py
```

### Por Fases
```bash
# Fase 2: Gerar datasets e validar hipóteses
python src/generate_synthetic_datasets.py
python src/validate_hypotheses.py

# Fase 3: Analisar rede real
python scripts/run_phase3.py

# Fase 4: Gerar relatório final
python scripts/run_phase4.py
```

---

## 📊 Principais Arquivos de Resultado

### 🎯 Leia Primeiro
**`results/final_report/relatorio_final.txt`**
- Relatório consolidado completo
- Todas as 4 fases
- Análise da rede Facebook

### 📈 Gráficos
**`results/final_report/all_plots.pdf`**
- Compilação de todos os gráficos
- Hipóteses + Análise da rede real

### 🔬 Análise Detalhada da Rede
**`results/real_network_analysis/Facebook_report.txt`**
- Classificação topológica
- Top 3 vértices mais importantes
- Métricas detalhadas

**`results/real_network_analysis/Facebook_qualitative_analysis.txt`**
- Robustez à falhas
- Difusão de informação
- Navegabilidade

---

## 📦 Módulos Principais

### Core (src/)
- **`network_metrics.py`** - Biblioteca base (20+ métricas)
- **`load_real_network.py`** - 5 redes reais disponíveis
- **`analyze_real_network.py`** - Classificação + centralidades

### Análise (src/)
- **`validate_hypotheses.py`** - 3 hipóteses com testes estatísticos
- **`qualitative_analysis.py`** - Robustez, difusão, navegabilidade
- **`final_report_generator.py`** - Compilação de resultados

---

## 🎓 Estatísticas do Projeto

| Item | Quantidade |
|------|------------|
| **Módulos Python** | 10 |
| **Scripts de execução** | 4 |
| **Documentos** | 7 |
| **Linhas de código** | ~4500 |
| **Grafos analisados** | 540+ |
| **Redes reais** | 5 |
| **Gráficos gerados** | 10+ |

---

## 🧹 Limpeza Realizada

### ✅ Removidos
- Arquivos duplicados (PHASE3_COMPLETE.md, PROJECT_SUMMARY.md, INVENTORY.md)
- Cache Python (__pycache__/, *.pyc)
- Scripts temporários

### ✅ Organizados
- Código em `src/`
- Scripts em `scripts/`
- Documentação em `docs/`
- Resultados em `results/`
- Dados em `data/`

---

## 📍 Localização Rápida

**Precisa de...** | **Veja:**
---|---
Executar análise | `scripts/run_complete_analysis.py`
Ver resultados | `results/final_report/relatorio_final.txt`
Entender o código | `src/network_metrics.py`
Ler documentação | `docs/QUICK_GUIDE.md`
Ver gráficos | `results/final_report/all_plots.pdf`
Dados da rede | `results/real_network_analysis/Facebook_report.txt`

---

**✨ Estrutura limpa e organizada! ✨**
