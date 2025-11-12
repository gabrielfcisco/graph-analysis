"""
Script de exemplo para análise de redes complexas.
Demonstra o uso das funções modulares do network_metrics.py
"""

import networkx as nx
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from network_metrics import (
    NetworkMetrics,
    create_erdos_renyi,
    create_barabasi_albert,
    create_watts_strogatz,
    summary_dataframe
)

# Configurar estilo dos gráficos
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)


def example_single_network_analysis():
    """Exemplo 1: Análise completa de uma única rede."""
    print("=" * 60)
    print("EXEMPLO 1: Análise de uma Rede Barabási-Albert")
    print("=" * 60)
    
    # Criar rede
    G = create_barabasi_albert(n=2000, m=3, seed=42)
    print(f"\nRede criada: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas")
    
    # Calcular métricas
    nm = NetworkMetrics(G, sample_ratio=0.15)
    metrics = nm.compute_all_metrics()
    
    # Exibir resumo
    print("\n--- Informações Básicas ---")
    for key, value in metrics['basic_info'].items():
        print(f"{key}: {value}")
    
    print("\n--- Métricas de Grau ---")
    for key, value in metrics['degree_metrics'].items():
        print(f"{key}: {value:.4f}")
    
    print("\n--- Clustering ---")
    for key, value in metrics['clustering'].items():
        print(f"{key}: {value}")
    
    print("\n--- Métricas de Caminho ---")
    for key, value in metrics['path_metrics'].items():
        print(f"{key}: {value}")
    
    print("\n--- Assortatividade ---")
    print(f"Coeficiente de Assortatividade: {metrics['assortativity']['degree_assortativity']:.4f}")
    
    print("\n--- Top 5 Nós por Centralidade ---")
    print("\nDegree Centrality:")
    for node, value in metrics['centrality']['degree_centrality'][:5]:
        print(f"  Nó {node}: {value:.4f}")
    
    # Plotar distribuição de grau
    plot_degree_distribution(G, "Barabási-Albert (n=2000, m=3)")
    
    return metrics


def example_compare_models():
    """Exemplo 2: Comparação entre os 3 modelos de grafos."""
    print("\n" + "=" * 60)
    print("EXEMPLO 2: Comparação entre Modelos")
    print("=" * 60)
    
    n = 1000
    results = []
    
    # Erdös-Renyi
    print("\nAnalisando Erdös-Renyi...")
    G_er = create_erdos_renyi(n=n, p=0.006, seed=42)
    nm_er = NetworkMetrics(G_er)
    metrics_er = nm_er.compute_all_metrics()
    results.append({
        'model': 'Erdös-Renyi',
        'avg_degree': metrics_er['degree_metrics']['avg_degree'],
        'clustering': metrics_er['clustering']['avg_clustering_coefficient'],
        'avg_path': metrics_er['path_metrics']['avg_shortest_path'],
        'assortativity': metrics_er['assortativity']['degree_assortativity']
    })
    
    # Barabási-Albert
    print("Analisando Barabási-Albert...")
    G_ba = create_barabasi_albert(n=n, m=3, seed=42)
    nm_ba = NetworkMetrics(G_ba)
    metrics_ba = nm_ba.compute_all_metrics()
    results.append({
        'model': 'Barabási-Albert',
        'avg_degree': metrics_ba['degree_metrics']['avg_degree'],
        'clustering': metrics_ba['clustering']['avg_clustering_coefficient'],
        'avg_path': metrics_ba['path_metrics']['avg_shortest_path'],
        'assortativity': metrics_ba['assortativity']['degree_assortativity']
    })
    
    # Watts-Strogatz
    print("Analisando Watts-Strogatz...")
    G_ws = create_watts_strogatz(n=n, k=6, p=0.1, seed=42)
    nm_ws = NetworkMetrics(G_ws)
    metrics_ws = nm_ws.compute_all_metrics()
    results.append({
        'model': 'Watts-Strogatz',
        'avg_degree': metrics_ws['degree_metrics']['avg_degree'],
        'clustering': metrics_ws['clustering']['avg_clustering_coefficient'],
        'avg_path': metrics_ws['path_metrics']['avg_shortest_path'],
        'assortativity': metrics_ws['assortativity']['degree_assortativity']
    })
    
    # Criar DataFrame comparativo
    df_comparison = pd.DataFrame(results)
    print("\n--- Tabela Comparativa ---")
    print(df_comparison.to_string(index=False))
    
    # Plotar comparação
    plot_model_comparison(df_comparison)
    
    return df_comparison


def example_varying_parameters():
    """Exemplo 3: Variação de parâmetros (Hipótese A)."""
    print("\n" + "=" * 60)
    print("EXEMPLO 3: Efeito do Tamanho da Rede (Erdös-Renyi)")
    print("=" * 60)
    
    sizes = [100, 200, 500, 1000, 2000]
    p = 0.01  # probabilidade fixa
    results = []
    
    for n in sizes:
        print(f"\nAnalisando n={n}...")
        # Gerar 5 instâncias para média
        clustering_values = []
        
        for seed in range(5):
            G = create_erdos_renyi(n=n, p=p, seed=seed)
            nm = NetworkMetrics(G)
            metrics = nm.clustering_coefficient()
            clustering_values.append(metrics['avg_clustering_coefficient'])
        
        results.append({
            'n': n,
            'avg_clustering': np.mean(clustering_values),
            'std_clustering': np.std(clustering_values)
        })
    
    df_results = pd.DataFrame(results)
    print("\n--- Resultados ---")
    print(df_results.to_string(index=False))
    
    # Plotar
    plot_parameter_variation(df_results)
    
    return df_results


def plot_degree_distribution(G, title):
    """Plota a distribuição de graus em escala log-log."""
    degrees = [d for n, d in G.degree()]
    degree_counts = pd.Series(degrees).value_counts().sort_index()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Linear
    ax1.bar(degree_counts.index, degree_counts.values, alpha=0.7, color='steelblue')
    ax1.set_xlabel('Grau (k)', fontsize=12)
    ax1.set_ylabel('Frequência', fontsize=12)
    ax1.set_title(f'Distribuição de Grau - {title}', fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    
    # Log-Log
    ax2.scatter(degree_counts.index, degree_counts.values, alpha=0.6, color='steelblue', s=50)
    ax2.set_xscale('log')
    ax2.set_yscale('log')
    ax2.set_xlabel('Grau (k) [log]', fontsize=12)
    ax2.set_ylabel('Frequência [log]', fontsize=12)
    ax2.set_title(f'Distribuição Log-Log - {title}', fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3, which='both')
    
    plt.tight_layout()
    plt.savefig('degree_distribution.png', dpi=150, bbox_inches='tight')
    print(f"\nGráfico salvo: degree_distribution.png")
    plt.show()


def plot_model_comparison(df):
    """Plota comparação entre modelos."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    metrics = ['avg_degree', 'clustering', 'avg_path', 'assortativity']
    titles = ['Grau Médio', 'Coeficiente de Clustering', 
              'Caminho Médio', 'Assortatividade']
    
    for ax, metric, title in zip(axes.flat, metrics, titles):
        bars = ax.bar(df['model'], df[metric], alpha=0.7, 
                     color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
        ax.set_ylabel(title, fontsize=11, fontweight='bold')
        ax.set_title(f'{title} por Modelo', fontsize=12, fontweight='bold')
        ax.tick_params(axis='x', rotation=45)
        ax.grid(True, alpha=0.3, axis='y')
        
        # Adicionar valores nas barras
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.3f}',
                   ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('model_comparison.png', dpi=150, bbox_inches='tight')
    print(f"\nGráfico salvo: model_comparison.png")
    plt.show()


def plot_parameter_variation(df):
    """Plota variação de parâmetro."""
    plt.figure(figsize=(10, 6))
    
    plt.errorbar(df['n'], df['avg_clustering'], yerr=df['std_clustering'],
                marker='o', markersize=8, capsize=5, capthick=2,
                linewidth=2, color='steelblue', ecolor='gray', alpha=0.8)
    
    plt.xlabel('Número de Nós (n)', fontsize=13, fontweight='bold')
    plt.ylabel('Coeficiente de Clustering Médio', fontsize=13, fontweight='bold')
    plt.title('Efeito do Tamanho da Rede no Clustering (Erdös-Renyi, p=0.01)',
             fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('parameter_variation.png', dpi=150, bbox_inches='tight')
    print(f"\nGráfico salvo: parameter_variation.png")
    plt.show()


if __name__ == "__main__":
    # Definir seed para reprodutibilidade
    np.random.seed(42)
    
    print("\n🚀 Iniciando Análise de Redes Complexas\n")
    
    # Executar exemplos
    try:
        # Exemplo 1: Análise individual
        metrics_ba = example_single_network_analysis()
        
        # Exemplo 2: Comparação entre modelos
        comparison = example_compare_models()
        
        # Exemplo 3: Variação de parâmetros
        variation = example_varying_parameters()
        
        print("\n✓ Análise concluída com sucesso!")
        print("\nArquivos gerados:")
        print("  - degree_distribution.png")
        print("  - model_comparison.png")
        print("  - parameter_variation.png")
        
    except Exception as e:
        print(f"\n❌ Erro durante a análise: {e}")
        import traceback
        traceback.print_exc()
