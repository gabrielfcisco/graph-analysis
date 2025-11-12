"""
Módulo para cálculo de métricas de redes complexas.
Otimizado para grafos grandes com amostragem e algoritmos aproximados.
"""

import networkx as nx
import numpy as np
import pandas as pd
from typing import Dict, List, Optional, Union
import warnings


class NetworkMetrics:
    """
    Classe para calcular métricas de redes complexas de forma modular.
    Inclui otimizações para grafos grandes (> 5000 nós).
    """
    
    def __init__(self, graph: nx.Graph, sample_ratio: float = 0.15):
        """
        Inicializa a classe com um grafo NetworkX.
        
        Args:
            graph: Grafo NetworkX (direcionado ou não-direcionado)
            sample_ratio: Proporção de nós para amostragem (padrão: 15%)
        """
        self.graph = graph
        self.sample_ratio = sample_ratio
        self.n_nodes = graph.number_of_nodes()
        self.n_edges = graph.number_of_edges()
        self.use_sampling = self.n_nodes > 5000
        
        if self.use_sampling:
            warnings.warn(f"Grafo grande ({self.n_nodes} nós). Usando amostragem para métricas custosas.")
    
    # ==================== MÉTRICAS BÁSICAS ====================
    
    def basic_info(self) -> Dict[str, Union[int, float]]:
        """Retorna informações básicas do grafo."""
        return {
            'num_nodes': self.n_nodes,
            'num_edges': self.n_edges,
            'density': nx.density(self.graph),
            'is_directed': self.graph.is_directed()
        }
    
    def degree_metrics(self) -> Dict[str, float]:
        """Calcula métricas relacionadas ao grau dos nós."""
        degrees = [d for n, d in self.graph.degree()]
        
        return {
            'avg_degree': np.mean(degrees),
            'median_degree': np.median(degrees),
            'std_degree': np.std(degrees),
            'min_degree': np.min(degrees),
            'max_degree': np.max(degrees)
        }
    
    def degree_distribution(self) -> pd.DataFrame:
        """Retorna a distribuição de graus."""
        degrees = [d for n, d in self.graph.degree()]
        unique, counts = np.unique(degrees, return_counts=True)
        
        df = pd.DataFrame({
            'degree': unique,
            'count': counts,
            'probability': counts / len(degrees)
        })
        return df.sort_values('degree')
    
    # ==================== CLUSTERING ====================
    
    def clustering_coefficient(self) -> Dict[str, float]:
        """
        Calcula coeficientes de agrupamento (clustering).
        Para grafos grandes, usa amostragem.
        """
        if self.use_sampling:
            # Amostragem para grafos grandes
            sample_nodes = self._get_sample_nodes()
            local_clustering = nx.clustering(self.graph, nodes=sample_nodes)
            avg_local = np.mean(list(local_clustering.values()))
            
            # Clustering global aproximado
            global_clustering = self._approximate_global_clustering()
        else:
            # Cálculo completo para grafos pequenos
            avg_local = nx.average_clustering(self.graph)
            global_clustering = nx.transitivity(self.graph)
        
        return {
            'avg_clustering_coefficient': avg_local,
            'global_clustering_coefficient': global_clustering,
            'sampled': self.use_sampling
        }
    
    def _approximate_global_clustering(self) -> float:
        """Aproximação do clustering global para grafos grandes."""
        try:
            return nx.transitivity(self.graph)
        except:
            # Fallback: usa amostra
            sample_nodes = self._get_sample_nodes(ratio=0.1)
            subgraph = self.graph.subgraph(sample_nodes)
            return nx.transitivity(subgraph)
    
    # ==================== CAMINHOS E DISTÂNCIAS ====================
    
    def path_metrics(self) -> Dict[str, Union[float, int]]:
        """
        Calcula métricas de caminho (distância).
        Para grafos grandes, usa amostragem ou aproximações.
        """
        # Verifica se o grafo é conexo
        if not nx.is_connected(self.graph):
            # Usa o maior componente conexo
            largest_cc = max(nx.connected_components(self.graph), key=len)
            working_graph = self.graph.subgraph(largest_cc).copy()
            is_connected = False
        else:
            working_graph = self.graph
            is_connected = True
        
        results = {'is_connected': is_connected}
        
        if self.use_sampling:
            # Amostragem para grafos grandes
            avg_path = self._approximate_avg_path_length(working_graph)
            diameter = self._approximate_diameter(working_graph)
        else:
            # Cálculo exato para grafos pequenos
            try:
                avg_path = nx.average_shortest_path_length(working_graph)
                diameter = nx.diameter(working_graph)
            except:
                avg_path = float('inf')
                diameter = float('inf')
        
        results.update({
            'avg_shortest_path': avg_path,
            'diameter': diameter,
            'sampled': self.use_sampling
        })
        
        return results
    
    def _approximate_avg_path_length(self, graph: nx.Graph) -> float:
        """Aproxima o caminho médio usando amostragem."""
        sample_nodes = self._get_sample_nodes(ratio=0.1)
        path_lengths = []
        
        for source in sample_nodes:
            lengths = nx.single_source_shortest_path_length(graph, source)
            path_lengths.extend(lengths.values())
        
        return np.mean(path_lengths) if path_lengths else float('inf')
    
    def _approximate_diameter(self, graph: nx.Graph) -> int:
        """Aproxima o diâmetro usando amostragem."""
        sample_nodes = self._get_sample_nodes(ratio=0.05)
        max_distance = 0
        
        for source in sample_nodes:
            lengths = nx.single_source_shortest_path_length(graph, source)
            if lengths:
                max_distance = max(max_distance, max(lengths.values()))
        
        return max_distance
    
    # ==================== ASSORTATIVIDADE ====================
    
    def assortativity(self) -> Dict[str, float]:
        """Calcula o coeficiente de assortatividade de grau."""
        try:
            assort = nx.degree_assortativity_coefficient(self.graph)
        except:
            assort = np.nan
        
        return {
            'degree_assortativity': assort
        }
    
    # ==================== CENTRALIDADES ====================
    
    def centrality_metrics(self, top_k: int = 10) -> Dict:
        """
        Calcula múltiplas medidas de centralidade.
        Para grafos grandes, usa amostragem para betweenness.
        
        Args:
            top_k: Número de nós top a retornar para cada métrica
        """
        results = {}
        
        # Degree Centrality (sempre rápido)
        degree_cent = nx.degree_centrality(self.graph)
        results['degree_centrality'] = self._get_top_nodes(degree_cent, top_k)
        
        # Closeness Centrality
        if self.use_sampling:
            sample_nodes = self._get_sample_nodes(ratio=0.2)
            closeness_cent = {n: nx.closeness_centrality(self.graph, n) 
                            for n in sample_nodes}
            results['closeness_centrality_sampled'] = self._get_top_nodes(closeness_cent, top_k)
        else:
            closeness_cent = nx.closeness_centrality(self.graph)
            results['closeness_centrality'] = self._get_top_nodes(closeness_cent, top_k)
        
        # Betweenness Centrality (custoso!)
        if self.use_sampling:
            # Usa amostragem para betweenness
            k_sample = max(int(self.n_nodes * self.sample_ratio), 10)
            betweenness_cent = nx.betweenness_centrality(self.graph, k=k_sample)
            results['betweenness_centrality_sampled'] = self._get_top_nodes(betweenness_cent, top_k)
        else:
            betweenness_cent = nx.betweenness_centrality(self.graph)
            results['betweenness_centrality'] = self._get_top_nodes(betweenness_cent, top_k)
        
        # Eigenvector Centrality
        try:
            eigen_cent = nx.eigenvector_centrality(self.graph, max_iter=1000)
            results['eigenvector_centrality'] = self._get_top_nodes(eigen_cent, top_k)
        except:
            results['eigenvector_centrality'] = "Não convergiu"
        
        return results
    
    # ==================== COMPONENTES E MODULARIDADE ====================
    
    def component_analysis(self) -> Dict:
        """Analisa componentes conexos do grafo."""
        if self.graph.is_directed():
            n_components = nx.number_weakly_connected_components(self.graph)
            components = list(nx.weakly_connected_components(self.graph))
        else:
            n_components = nx.number_connected_components(self.graph)
            components = list(nx.connected_components(self.graph))
        
        component_sizes = [len(c) for c in components]
        
        return {
            'num_components': n_components,
            'largest_component_size': max(component_sizes),
            'largest_component_ratio': max(component_sizes) / self.n_nodes,
            'component_sizes': sorted(component_sizes, reverse=True)[:10]
        }
    
    # ==================== ANÁLISE COMPLETA ====================
    
    def compute_all_metrics(self) -> Dict:
        """Calcula todas as métricas disponíveis."""
        print("Calculando métricas básicas...")
        all_metrics = {}
        
        all_metrics['basic_info'] = self.basic_info()
        all_metrics['degree_metrics'] = self.degree_metrics()
        
        print("Calculando clustering...")
        all_metrics['clustering'] = self.clustering_coefficient()
        
        print("Calculando métricas de caminho...")
        all_metrics['path_metrics'] = self.path_metrics()
        
        print("Calculando assortatividade...")
        all_metrics['assortativity'] = self.assortativity()
        
        print("Calculando componentes...")
        all_metrics['components'] = self.component_analysis()
        
        print("Calculando centralidades...")
        all_metrics['centrality'] = self.centrality_metrics()
        
        print("✓ Todas as métricas calculadas!")
        return all_metrics
    
    # ==================== MÉTODOS AUXILIARES ====================
    
    def _get_sample_nodes(self, ratio: Optional[float] = None) -> List:
        """Retorna uma amostra aleatória de nós."""
        if ratio is None:
            ratio = self.sample_ratio
        
        n_sample = max(int(self.n_nodes * ratio), 10)
        return list(np.random.choice(list(self.graph.nodes()), 
                                    size=min(n_sample, self.n_nodes), 
                                    replace=False))
    
    def _get_top_nodes(self, centrality_dict: Dict, k: int) -> List[tuple]:
        """Retorna os top-k nós de um dicionário de centralidade."""
        sorted_nodes = sorted(centrality_dict.items(), key=lambda x: x[1], reverse=True)
        return sorted_nodes[:k]


# ==================== FUNÇÕES DE UTILIDADE ====================

def create_erdos_renyi(n: int, p: float, seed: Optional[int] = None) -> nx.Graph:
    """Cria um grafo Erdös-Renyi."""
    return nx.erdos_renyi_graph(n, p, seed=seed)


def create_barabasi_albert(n: int, m: int, seed: Optional[int] = None) -> nx.Graph:
    """Cria um grafo Barabási-Albert (livre de escala)."""
    return nx.barabasi_albert_graph(n, m, seed=seed)


def create_watts_strogatz(n: int, k: int, p: float, seed: Optional[int] = None) -> nx.Graph:
    """Cria um grafo Watts-Strogatz (small world)."""
    return nx.watts_strogatz_graph(n, k, p, seed=seed)


def load_real_network(filepath: str, delimiter: str = ' ') -> nx.Graph:
    """
    Carrega uma rede real de um arquivo.
    
    Args:
        filepath: Caminho para o arquivo (formato edge list)
        delimiter: Delimitador do arquivo
    """
    return nx.read_edgelist(filepath, delimiter=delimiter)


def get_largest_component(graph: nx.Graph) -> nx.Graph:
    """Retorna o maior componente conexo de um grafo."""
    if graph.is_directed():
        largest_cc = max(nx.weakly_connected_components(graph), key=len)
    else:
        largest_cc = max(nx.connected_components(graph), key=len)
    
    return graph.subgraph(largest_cc).copy()


def summary_dataframe(metrics: Dict) -> pd.DataFrame:
    """Converte o dicionário de métricas em um DataFrame resumido."""
    rows = []
    
    for category, values in metrics.items():
        if isinstance(values, dict):
            for key, value in values.items():
                if not isinstance(value, (list, dict)):
                    rows.append({
                        'category': category,
                        'metric': key,
                        'value': value
                    })
    
    return pd.DataFrame(rows)


if __name__ == "__main__":
    # Exemplo de uso
    print("=== Teste do Módulo NetworkMetrics ===\n")
    
    # Criar um grafo de exemplo
    print("Criando grafo Barabási-Albert (n=1000, m=3)...")
    G = create_barabasi_albert(1000, 3, seed=42)
    
    # Inicializar classe de métricas
    nm = NetworkMetrics(G, sample_ratio=0.15)
    
    # Calcular todas as métricas
    metrics = nm.compute_all_metrics()
    
    # Mostrar resumo
    print("\n=== RESUMO DAS MÉTRICAS ===")
    df = summary_dataframe(metrics)
    print(df.to_string(index=False))
    
    print("\n=== Top 5 Nós por Degree Centrality ===")
    print(metrics['centrality']['degree_centrality'][:5])
