"""
Script para geração de datasets de grafos sintéticos com variação de parâmetros.
Gera múltiplas instâncias (10 seeds) para cada configuração para significância estatística.

Modelos implementados:
- Erdös-Renyi (ER)
- Barabási-Albert (BA)
- Watts-Strogatz (WS)
"""

import networkx as nx
import pandas as pd
import numpy as np
from network_metrics import NetworkMetrics
import json
import os
from datetime import datetime
from tqdm import tqdm
import pickle


class SyntheticDatasetGenerator:
    """
    Classe para gerar datasets de grafos sintéticos com variação sistemática
    de parâmetros e múltiplas instâncias.
    """
    
    def __init__(self, output_dir='synthetic_datasets', n_instances=10):
        """
        Inicializa o gerador de datasets.
        
        Args:
            output_dir: Diretório para salvar os resultados
            n_instances: Número de instâncias por configuração (padrão: 10)
        """
        self.output_dir = output_dir
        self.n_instances = n_instances
        self.results = []
        
        # Criar diretório se não existir
        os.makedirs(output_dir, exist_ok=True)
        print(f"📁 Diretório de saída: {output_dir}")
        print(f"🔢 Instâncias por configuração: {n_instances}")
    
    def generate_erdos_renyi_dataset(self, sizes=[500, 1000, 2000], 
                                     probabilities=[0.005, 0.01, 0.02]):
        """
        Gera dataset de grafos Erdös-Renyi variando tamanho e probabilidade.
        
        Args:
            sizes: Lista de tamanhos de rede (N)
            probabilities: Lista de probabilidades de conexão (p)
        """
        print("\n" + "="*70)
        print("🎲 GERANDO DATASET: ERDÖS-RENYI (ER)")
        print("="*70)
        
        total_configs = len(sizes) * len(probabilities)
        total_graphs = total_configs * self.n_instances
        
        print(f"Configurações: {total_configs}")
        print(f"Total de grafos: {total_graphs}")
        print(f"Parâmetros:")
        print(f"  - Tamanhos (N): {sizes}")
        print(f"  - Probabilidades (p): {probabilities}")
        
        config_counter = 0
        
        for n in sizes:
            for p in probabilities:
                config_counter += 1
                print(f"\n[{config_counter}/{total_configs}] Configuração: N={n}, p={p}")
                
                for seed in tqdm(range(self.n_instances), desc="  Gerando instâncias"):
                    # Gerar grafo
                    G = nx.erdos_renyi_graph(n, p, seed=seed)
                    
                    # Calcular métricas
                    nm = NetworkMetrics(G, sample_ratio=0.15)
                    metrics = nm.compute_all_metrics()
                    
                    # Armazenar resultados
                    result = {
                        'model': 'Erdos-Renyi',
                        'n': n,
                        'p': p,
                        'm': None,
                        'k': None,
                        'seed': seed,
                        'instance': seed,
                        'timestamp': datetime.now().isoformat(),
                        
                        # Métricas básicas
                        'num_nodes': metrics['basic_info']['num_nodes'],
                        'num_edges': metrics['basic_info']['num_edges'],
                        'density': metrics['basic_info']['density'],
                        
                        # Métricas de grau
                        'avg_degree': metrics['degree_metrics']['avg_degree'],
                        'median_degree': metrics['degree_metrics']['median_degree'],
                        'std_degree': metrics['degree_metrics']['std_degree'],
                        'min_degree': metrics['degree_metrics']['min_degree'],
                        'max_degree': metrics['degree_metrics']['max_degree'],
                        
                        # Clustering
                        'avg_clustering': metrics['clustering']['avg_clustering_coefficient'],
                        'global_clustering': metrics['clustering']['global_clustering_coefficient'],
                        
                        # Caminhos
                        'is_connected': metrics['path_metrics']['is_connected'],
                        'avg_shortest_path': metrics['path_metrics']['avg_shortest_path'],
                        'diameter': metrics['path_metrics']['diameter'],
                        
                        # Assortatividade
                        'assortativity': metrics['assortativity']['degree_assortativity'],
                        
                        # Componentes
                        'num_components': metrics['components']['num_components'],
                        'largest_component_size': metrics['components']['largest_component_size'],
                        'largest_component_ratio': metrics['components']['largest_component_ratio']
                    }
                    
                    self.results.append(result)
        
        print(f"\n✓ Dataset Erdös-Renyi completo: {len(self.results)} grafos gerados")
        return self.results
    
    def generate_barabasi_albert_dataset(self, sizes=[500, 1000, 2000], 
                                         m_values=[2, 3, 5]):
        """
        Gera dataset de grafos Barabási-Albert variando tamanho e m.
        
        Args:
            sizes: Lista de tamanhos de rede (N)
            m_values: Lista de número de arestas a adicionar em cada passo (m)
        """
        print("\n" + "="*70)
        print("📈 GERANDO DATASET: BARABÁSI-ALBERT (BA)")
        print("="*70)
        
        total_configs = len(sizes) * len(m_values)
        total_graphs = total_configs * self.n_instances
        
        print(f"Configurações: {total_configs}")
        print(f"Total de grafos: {total_graphs}")
        print(f"Parâmetros:")
        print(f"  - Tamanhos (N): {sizes}")
        print(f"  - Valores de m: {m_values}")
        
        config_counter = 0
        initial_results_len = len(self.results)
        
        for n in sizes:
            for m in m_values:
                config_counter += 1
                print(f"\n[{config_counter}/{total_configs}] Configuração: N={n}, m={m}")
                
                for seed in tqdm(range(self.n_instances), desc="  Gerando instâncias"):
                    # Gerar grafo
                    G = nx.barabasi_albert_graph(n, m, seed=seed)
                    
                    # Calcular métricas
                    nm = NetworkMetrics(G, sample_ratio=0.15)
                    metrics = nm.compute_all_metrics()
                    
                    # Armazenar resultados
                    result = {
                        'model': 'Barabasi-Albert',
                        'n': n,
                        'p': None,
                        'm': m,
                        'k': None,
                        'seed': seed,
                        'instance': seed,
                        'timestamp': datetime.now().isoformat(),
                        
                        # Métricas básicas
                        'num_nodes': metrics['basic_info']['num_nodes'],
                        'num_edges': metrics['basic_info']['num_edges'],
                        'density': metrics['basic_info']['density'],
                        
                        # Métricas de grau
                        'avg_degree': metrics['degree_metrics']['avg_degree'],
                        'median_degree': metrics['degree_metrics']['median_degree'],
                        'std_degree': metrics['degree_metrics']['std_degree'],
                        'min_degree': metrics['degree_metrics']['min_degree'],
                        'max_degree': metrics['degree_metrics']['max_degree'],
                        
                        # Clustering
                        'avg_clustering': metrics['clustering']['avg_clustering_coefficient'],
                        'global_clustering': metrics['clustering']['global_clustering_coefficient'],
                        
                        # Caminhos
                        'is_connected': metrics['path_metrics']['is_connected'],
                        'avg_shortest_path': metrics['path_metrics']['avg_shortest_path'],
                        'diameter': metrics['path_metrics']['diameter'],
                        
                        # Assortatividade
                        'assortativity': metrics['assortativity']['degree_assortativity'],
                        
                        # Componentes
                        'num_components': metrics['components']['num_components'],
                        'largest_component_size': metrics['components']['largest_component_size'],
                        'largest_component_ratio': metrics['components']['largest_component_ratio']
                    }
                    
                    self.results.append(result)
        
        new_results = len(self.results) - initial_results_len
        print(f"\n✓ Dataset Barabási-Albert completo: {new_results} grafos gerados")
        return self.results
    
    def generate_watts_strogatz_dataset(self, sizes=[500, 1000, 2000], 
                                       k_values=[4, 6, 8],
                                       rewiring_probs=[0.01, 0.05, 0.1, 0.3]):
        """
        Gera dataset de grafos Watts-Strogatz variando tamanho, k e p.
        
        Args:
            sizes: Lista de tamanhos de rede (N)
            k_values: Lista de graus iniciais (k - deve ser par)
            rewiring_probs: Lista de probabilidades de rewiring (p)
        """
        print("\n" + "="*70)
        print("🌐 GERANDO DATASET: WATTS-STROGATZ (WS)")
        print("="*70)
        
        total_configs = len(sizes) * len(k_values) * len(rewiring_probs)
        total_graphs = total_configs * self.n_instances
        
        print(f"Configurações: {total_configs}")
        print(f"Total de grafos: {total_graphs}")
        print(f"Parâmetros:")
        print(f"  - Tamanhos (N): {sizes}")
        print(f"  - Valores de k: {k_values}")
        print(f"  - Probabilidades de rewiring (p): {rewiring_probs}")
        
        config_counter = 0
        initial_results_len = len(self.results)
        
        for n in sizes:
            for k in k_values:
                for p in rewiring_probs:
                    config_counter += 1
                    print(f"\n[{config_counter}/{total_configs}] Configuração: N={n}, k={k}, p={p}")
                    
                    for seed in tqdm(range(self.n_instances), desc="  Gerando instâncias"):
                        # Gerar grafo
                        G = nx.watts_strogatz_graph(n, k, p, seed=seed)
                        
                        # Calcular métricas
                        nm = NetworkMetrics(G, sample_ratio=0.15)
                        metrics = nm.compute_all_metrics()
                        
                        # Armazenar resultados
                        result = {
                            'model': 'Watts-Strogatz',
                            'n': n,
                            'p': p,
                            'm': None,
                            'k': k,
                            'seed': seed,
                            'instance': seed,
                            'timestamp': datetime.now().isoformat(),
                            
                            # Métricas básicas
                            'num_nodes': metrics['basic_info']['num_nodes'],
                            'num_edges': metrics['basic_info']['num_edges'],
                            'density': metrics['basic_info']['density'],
                            
                            # Métricas de grau
                            'avg_degree': metrics['degree_metrics']['avg_degree'],
                            'median_degree': metrics['degree_metrics']['median_degree'],
                            'std_degree': metrics['degree_metrics']['std_degree'],
                            'min_degree': metrics['degree_metrics']['min_degree'],
                            'max_degree': metrics['degree_metrics']['max_degree'],
                            
                            # Clustering
                            'avg_clustering': metrics['clustering']['avg_clustering_coefficient'],
                            'global_clustering': metrics['clustering']['global_clustering_coefficient'],
                            
                            # Caminhos
                            'is_connected': metrics['path_metrics']['is_connected'],
                            'avg_shortest_path': metrics['path_metrics']['avg_shortest_path'],
                            'diameter': metrics['path_metrics']['diameter'],
                            
                            # Assortatividade
                            'assortativity': metrics['assortativity']['degree_assortativity'],
                            
                            # Componentes
                            'num_components': metrics['components']['num_components'],
                            'largest_component_size': metrics['components']['largest_component_size'],
                            'largest_component_ratio': metrics['components']['largest_component_ratio']
                        }
                        
                        self.results.append(result)
        
        new_results = len(self.results) - initial_results_len
        print(f"\n✓ Dataset Watts-Strogatz completo: {new_results} grafos gerados")
        return self.results
    
    def generate_all_datasets(self, 
                            er_sizes=[500, 1000, 2000],
                            er_probs=[0.005, 0.01, 0.02],
                            ba_sizes=[500, 1000, 2000],
                            ba_m_values=[2, 3, 5],
                            ws_sizes=[500, 1000, 2000],
                            ws_k_values=[4, 6, 8],
                            ws_probs=[0.01, 0.05, 0.1, 0.3]):
        """
        Gera todos os datasets de uma vez.
        """
        print("\n" + "🚀"*35)
        print("INICIANDO GERAÇÃO COMPLETA DE DATASETS SINTÉTICOS")
        print("🚀"*35)
        
        start_time = datetime.now()
        
        # Gerar cada modelo
        self.generate_erdos_renyi_dataset(er_sizes, er_probs)
        self.generate_barabasi_albert_dataset(ba_sizes, ba_m_values)
        self.generate_watts_strogatz_dataset(ws_sizes, ws_k_values, ws_probs)
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        print("\n" + "="*70)
        print("✅ GERAÇÃO COMPLETA!")
        print("="*70)
        print(f"Total de grafos gerados: {len(self.results)}")
        print(f"Tempo total: {duration:.2f} segundos ({duration/60:.2f} minutos)")
        print(f"Tempo médio por grafo: {duration/len(self.results):.2f} segundos")
        
        return self.results
    
    def save_results(self, filename='synthetic_graphs_dataset'):
        """
        Salva os resultados em múltiplos formatos.
        """
        print("\n" + "="*70)
        print("💾 SALVANDO RESULTADOS")
        print("="*70)
        
        # Converter para DataFrame
        df = pd.DataFrame(self.results)
        
        # Salvar CSV
        csv_path = os.path.join(self.output_dir, f'{filename}.csv')
        df.to_csv(csv_path, index=False)
        print(f"✓ CSV salvo: {csv_path}")
        
        # Salvar JSON
        json_path = os.path.join(self.output_dir, f'{filename}.json')
        with open(json_path, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"✓ JSON salvo: {json_path}")
        
        # Salvar Pickle (para carregar rapidamente em Python)
        pickle_path = os.path.join(self.output_dir, f'{filename}.pkl')
        with open(pickle_path, 'wb') as f:
            pickle.dump(self.results, f)
        print(f"✓ Pickle salvo: {pickle_path}")
        
        # Salvar estatísticas resumidas
        self.save_summary_statistics(df, filename)
        
        return df
    
    def save_summary_statistics(self, df, filename):
        """
        Salva estatísticas resumidas por configuração.
        """
        summary_path = os.path.join(self.output_dir, f'{filename}_summary.csv')
        
        # Agrupar por modelo e configuração
        if 'k' in df.columns:
            group_cols = ['model', 'n', 'p', 'm', 'k']
        else:
            group_cols = ['model', 'n', 'p', 'm']
        
        # Calcular estatísticas por grupo
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        summary = df.groupby([c for c in group_cols if c in df.columns])[numeric_cols].agg(['mean', 'std', 'min', 'max'])
        
        summary.to_csv(summary_path)
        print(f"✓ Sumário estatístico salvo: {summary_path}")
        
        return summary
    
    def get_dataframe(self):
        """Retorna os resultados como DataFrame."""
        return pd.DataFrame(self.results)
    
    def print_dataset_info(self):
        """Imprime informações sobre o dataset gerado."""
        df = pd.DataFrame(self.results)
        
        print("\n" + "="*70)
        print("📊 INFORMAÇÕES DO DATASET")
        print("="*70)
        
        print(f"\nTotal de grafos: {len(df)}")
        print(f"\nDistribuição por modelo:")
        print(df['model'].value_counts())
        
        print(f"\nDistribuição por tamanho:")
        print(df['n'].value_counts().sort_index())
        
        print(f"\nColunas disponíveis ({len(df.columns)}):")
        for i, col in enumerate(df.columns, 1):
            print(f"  {i:2d}. {col}")
        
        print(f"\nEstatísticas gerais:")
        print(df[['num_nodes', 'num_edges', 'avg_degree', 'avg_clustering', 
                 'avg_shortest_path', 'assortativity']].describe())


def main():
    """Função principal para executar a geração completa."""
    
    # Configurações
    N_INSTANCES = 10  # 10 instâncias por configuração
    
    # Parâmetros para Erdös-Renyi
    ER_SIZES = [500, 1000, 2000]
    ER_PROBS = [0.005, 0.01, 0.02]
    
    # Parâmetros para Barabási-Albert
    BA_SIZES = [500, 1000, 2000]
    BA_M_VALUES = [2, 3, 5]
    
    # Parâmetros para Watts-Strogatz
    WS_SIZES = [500, 1000, 2000]
    WS_K_VALUES = [4, 6, 8]
    WS_PROBS = [0.01, 0.05, 0.1, 0.3]
    
    # Criar gerador
    generator = SyntheticDatasetGenerator(
        output_dir='synthetic_datasets',
        n_instances=N_INSTANCES
    )
    
    # Gerar todos os datasets
    results = generator.generate_all_datasets(
        er_sizes=ER_SIZES,
        er_probs=ER_PROBS,
        ba_sizes=BA_SIZES,
        ba_m_values=BA_M_VALUES,
        ws_sizes=WS_SIZES,
        ws_k_values=WS_K_VALUES,
        ws_probs=WS_PROBS
    )
    
    # Salvar resultados
    df = generator.save_results()
    
    # Mostrar informações
    generator.print_dataset_info()
    
    print("\n" + "🎉"*35)
    print("DATASET SINTÉTICO COMPLETO GERADO COM SUCESSO!")
    print("🎉"*35)
    
    return df


if __name__ == "__main__":
    # Executar geração
    df = main()
