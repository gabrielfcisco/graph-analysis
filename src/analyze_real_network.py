"""
Módulo para comparação entre rede real e grafos sintéticos.
Fase 3.2, 3.3 e 3.4: Geração de gêmeos, classificação e análise de centralidades.
"""

import networkx as nx
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from network_metrics import NetworkMetrics
from scipy import stats
import os


class RealNetworkAnalyzer:
    """
    Classe para análise comparativa de rede real com modelos sintéticos.
    """
    
    def __init__(self, real_graph: nx.Graph, network_name: str = "Real Network"):
        """
        Inicializa o analisador.
        
        Args:
            real_graph: Grafo da rede real
            network_name: Nome identificador da rede
        """
        self.G_real = real_graph
        self.network_name = network_name
        self.output_dir = 'real_network_analysis'
        os.makedirs(self.output_dir, exist_ok=True)
        
        print("="*80)
        print(f"🌍 ANÁLISE DE REDE REAL: {network_name}")
        print("="*80)
        
        # Calcular métricas básicas da rede real
        self.N = self.G_real.number_of_nodes()
        self.M = self.G_real.number_of_edges()
        self.avg_degree = 2 * self.M / self.N
        
        print(f"\n📊 Propriedades da rede real:")
        print(f"   Nós (N): {self.N}")
        print(f"   Arestas (M): {self.M}")
        print(f"   Grau médio (⟨k⟩): {self.avg_degree:.2f}")
        print(f"   Densidade: {nx.density(self.G_real):.6f}")
        
        # Armazenar grafos sintéticos e métricas
        self.synthetic_graphs = {}
        self.metrics = {}
    
    # ==================== PASSO 3.2: GÊMEOS SINTÉTICOS ====================
    
    def generate_synthetic_twins(self, seed: int = 42):
        """
        Gera grafos sintéticos "gêmeos" com mesmo N e ⟨k⟩ da rede real.
        """
        print("\n" + "="*80)
        print("🧬 PASSO 3.2: GERANDO GÊMEOS SINTÉTICOS")
        print("="*80)
        
        print(f"\nParâmetros alvo:")
        print(f"   N = {self.N}")
        print(f"   ⟨k⟩ = {self.avg_degree:.2f}")
        
        # 1. Erdös-Renyi
        print("\n1️⃣  Gerando Erdös-Renyi...")
        p_er = self.avg_degree / (self.N - 1)
        self.G_er = nx.erdos_renyi_graph(self.N, p_er, seed=seed)
        er_avg_degree = 2 * self.G_er.number_of_edges() / self.N
        print(f"   ✓ ER criado: p={p_er:.6f}, ⟨k⟩={er_avg_degree:.2f}")
        self.synthetic_graphs['ER'] = self.G_er
        
        # 2. Barabási-Albert
        print("\n2️⃣  Gerando Barabási-Albert...")
        m_ba = max(1, int(self.avg_degree / 2))
        self.G_ba = nx.barabasi_albert_graph(self.N, m_ba, seed=seed)
        ba_avg_degree = 2 * self.G_ba.number_of_edges() / self.N
        print(f"   ✓ BA criado: m={m_ba}, ⟨k⟩={ba_avg_degree:.2f}")
        self.synthetic_graphs['BA'] = self.G_ba
        
        # 3. Watts-Strogatz
        print("\n3️⃣  Gerando Watts-Strogatz...")
        k_ws = int(np.round(self.avg_degree))
        if k_ws % 2 != 0:
            k_ws += 1  # k deve ser par
        k_ws = max(2, min(k_ws, self.N - 1))
        
        p_ws = 0.1  # Probabilidade típica de rewiring para small world
        self.G_ws = nx.watts_strogatz_graph(self.N, k_ws, p_ws, seed=seed)
        ws_avg_degree = 2 * self.G_ws.number_of_edges() / self.N
        print(f"   ✓ WS criado: k={k_ws}, p={p_ws}, ⟨k⟩={ws_avg_degree:.2f}")
        self.synthetic_graphs['WS'] = self.G_ws
        
        print("\n✅ Todos os gêmeos sintéticos gerados!")
        
        return self.synthetic_graphs
    
    # ==================== PASSO 3.3: CLASSIFICAÇÃO TOPOLÓGICA ====================
    
    def compute_all_metrics(self):
        """Calcula métricas para rede real e sintéticos."""
        print("\n" + "="*80)
        print("📊 CALCULANDO MÉTRICAS COMPLETAS")
        print("="*80)
        
        all_graphs = {'Real': self.G_real, **self.synthetic_graphs}
        
        for name, G in all_graphs.items():
            print(f"\n🔍 Analisando: {name}...")
            nm = NetworkMetrics(G, sample_ratio=0.15)
            metrics = nm.compute_all_metrics()
            self.metrics[name] = metrics
            
            print(f"   ✓ Métricas calculadas")
        
        print("\n✅ Todas as métricas computadas!")
        return self.metrics
    
    def classify_topology(self):
        """
        Classifica a topologia da rede real como Scale-Free, Small-World ou Random.
        """
        print("\n" + "="*80)
        print("🔬 PASSO 3.3: CLASSIFICAÇÃO TOPOLÓGICA")
        print("="*80)
        
        if 'Real' not in self.metrics:
            print("⚠️  Calculando métricas primeiro...")
            self.compute_all_metrics()
        
        real_metrics = self.metrics['Real']
        
        # Critérios de classificação
        clustering = real_metrics['clustering']['avg_clustering_coefficient']
        path_length = real_metrics['path_metrics']['avg_shortest_path']
        assortativity = real_metrics['assortativity']['degree_assortativity']
        
        print(f"\n📊 Métricas da rede real:")
        print(f"   Clustering: {clustering:.4f}")
        print(f"   Caminho médio: {path_length:.4f}")
        print(f"   Assortatividade: {assortativity:.4f}")
        
        # Plotar distribuição de grau (Log-Log)
        self._plot_degree_distribution_comparison()
        
        # Análise de distribuição de grau
        degree_analysis = self._analyze_degree_distribution()
        
        # Decisão de classificação
        classification = self._make_classification_decision(
            clustering, path_length, assortativity, degree_analysis
        )
        
        print("\n" + "="*80)
        print("🎯 CLASSIFICAÇÃO FINAL")
        print("="*80)
        print(f"\n📌 A rede '{self.network_name}' é classificada como:")
        print(f"\n   ➤ {classification['category'].upper()}")
        print(f"\n📝 Justificativa:")
        for reason in classification['reasons']:
            print(f"   • {reason}")
        
        print(f"\n📈 Similaridade com modelos:")
        for model, score in classification['similarity_scores'].items():
            print(f"   {model}: {score:.2%}")
        
        self.classification = classification
        return classification
    
    def _plot_degree_distribution_comparison(self):
        """Plota distribuição de grau: Real vs Sintéticos (Log-Log)."""
        print("\n📊 Gerando plot comparativo de distribuição de grau...")
        
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))
        
        colors = {'Real': 'black', 'ER': '#4ECDC4', 'BA': '#FF6B6B', 'WS': '#95E1D3'}
        markers = {'Real': 'o', 'ER': 's', 'BA': '^', 'WS': 'D'}
        
        all_graphs = {'Real': self.G_real, **self.synthetic_graphs}
        
        for name, G in all_graphs.items():
            degrees = [d for n, d in G.degree()]
            degree_counts = pd.Series(degrees).value_counts().sort_index()
            
            # Linear
            ax = axes[0]
            ax.plot(degree_counts.index, degree_counts.values, 
                   marker=markers[name], markersize=6, linewidth=2, 
                   alpha=0.7, label=name, color=colors[name])
            
            # Log-Log
            ax = axes[1]
            ax.scatter(degree_counts.index, degree_counts.values,
                      marker=markers[name], s=50, alpha=0.7, 
                      label=name, color=colors[name])
        
        # Configurar subplot linear
        axes[0].set_xlabel('Grau (k)', fontsize=13, fontweight='bold')
        axes[0].set_ylabel('Frequência', fontsize=13, fontweight='bold')
        axes[0].set_title('Distribuição de Grau - Escala Linear', 
                         fontsize=14, fontweight='bold')
        axes[0].legend(fontsize=11, loc='best')
        axes[0].grid(True, alpha=0.3)
        
        # Configurar subplot log-log
        axes[1].set_xscale('log')
        axes[1].set_yscale('log')
        axes[1].set_xlabel('Grau (k) [log]', fontsize=13, fontweight='bold')
        axes[1].set_ylabel('Frequência [log]', fontsize=13, fontweight='bold')
        axes[1].set_title('Distribuição de Grau - Escala Log-Log', 
                         fontsize=14, fontweight='bold')
        axes[1].legend(fontsize=11, loc='best')
        axes[1].grid(True, alpha=0.3, which='both')
        
        plt.suptitle(f'Comparação: {self.network_name} vs Modelos Sintéticos',
                    fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        
        save_path = os.path.join(self.output_dir, 
                                f'{self.network_name}_degree_distribution.png')
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Gráfico salvo: {save_path}")
        plt.close()
    
    def _analyze_degree_distribution(self):
        """Analisa se a distribuição de grau segue lei de potência."""
        degrees = np.array([d for n, d in self.G_real.degree()])
        degree_counts = pd.Series(degrees).value_counts().sort_index()
        
        # Tentar ajuste de lei de potência (log-log linear)
        x = np.log10(degree_counts.index.values[degree_counts.values > 0])
        y = np.log10(degree_counts.values[degree_counts.values > 0])
        
        if len(x) > 3:
            slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
            
            return {
                'power_law_slope': slope,
                'power_law_r_squared': r_value**2,
                'is_power_law': (r_value**2 > 0.8 and slope < -1),
                'degree_std': degrees.std(),
                'degree_max': degrees.max()
            }
        
        return {
            'is_power_law': False,
            'degree_std': degrees.std(),
            'degree_max': degrees.max()
        }
    
    def _make_classification_decision(self, clustering, path_length, 
                                     assortativity, degree_analysis):
        """Toma decisão de classificação baseada em critérios."""
        
        reasons = []
        scores = {'Scale-Free': 0, 'Small-World': 0, 'Random': 0}
        
        # Critério 1: Distribuição de grau
        if degree_analysis['is_power_law']:
            scores['Scale-Free'] += 3
            reasons.append(f"Distribuição de grau segue lei de potência "
                          f"(R²={degree_analysis['power_law_r_squared']:.3f})")
        else:
            scores['Random'] += 1
        
        # Critério 2: Clustering alto + caminho curto = Small World
        er_clustering = self.metrics.get('ER', {}).get('clustering', {}).get(
            'avg_clustering_coefficient', 0.01)
        
        if clustering > 3 * er_clustering and path_length < 10:
            scores['Small-World'] += 2
            reasons.append(f"Clustering alto ({clustering:.3f}) + caminho curto "
                          f"({path_length:.2f}) → Small World")
        
        # Critério 3: Assortatividade
        if assortativity < -0.1:
            scores['Scale-Free'] += 1
            reasons.append(f"Desassortativo ({assortativity:.3f}) → Típico de Scale-Free")
        elif abs(assortativity) < 0.1:
            scores['Random'] += 1
        
        # Critério 4: Heterogeneidade de grau
        if degree_analysis['degree_std'] > self.avg_degree:
            scores['Scale-Free'] += 1
            reasons.append(f"Alta heterogeneidade de grau → Hubs presentes")
        
        # Calcular similaridades
        total_score = sum(scores.values())
        similarity_scores = {k: v/total_score if total_score > 0 else 0 
                           for k, v in scores.items()}
        
        # Determinar categoria vencedora
        category = max(scores, key=scores.get)
        
        return {
            'category': category,
            'reasons': reasons,
            'scores': scores,
            'similarity_scores': similarity_scores,
            'metrics_used': {
                'clustering': clustering,
                'path_length': path_length,
                'assortativity': assortativity,
                'power_law_fit': degree_analysis['power_law_r_squared'] 
                    if 'power_law_r_squared' in degree_analysis else None
            }
        }
    
    # ==================== PASSO 3.4: ANÁLISE DE CENTRALIDADES ====================
    
    def analyze_centralities(self, top_k: int = 3):
        """
        Calcula e analisa as 3 centralidades principais.
        Lista os top-k vértices mais importantes.
        """
        print("\n" + "="*80)
        print("🎯 PASSO 3.4: ANÁLISE DE IMPORTÂNCIA DOS VÉRTICES")
        print("="*80)
        
        print(f"\nCalculando centralidades para a rede real...")
        
        # 1. Degree Centrality
        print("   1/3 Degree Centrality...")
        degree_cent = nx.degree_centrality(self.G_real)
        
        # 2. Betweenness Centrality
        print("   2/3 Betweenness Centrality...")
        if self.N > 5000:
            k_sample = max(int(self.N * 0.15), 10)
            betweenness_cent = nx.betweenness_centrality(self.G_real, k=k_sample)
            print(f"       (usando amostragem: {k_sample} nós)")
        else:
            betweenness_cent = nx.betweenness_centrality(self.G_real)
        
        # 3. Closeness Centrality
        print("   3/3 Closeness Centrality...")
        closeness_cent = nx.closeness_centrality(self.G_real)
        
        # Eigenvector (opcional)
        try:
            eigenvector_cent = nx.eigenvector_centrality(self.G_real, max_iter=1000)
        except:
            eigenvector_cent = None
            print("       (Eigenvector não convergiu, usando apenas 3 métricas)")
        
        # Identificar top-k por cada métrica
        top_degree = sorted(degree_cent.items(), key=lambda x: x[1], reverse=True)[:top_k]
        top_betweenness = sorted(betweenness_cent.items(), key=lambda x: x[1], reverse=True)[:top_k]
        top_closeness = sorted(closeness_cent.items(), key=lambda x: x[1], reverse=True)[:top_k]
        
        # Calcular score combinado
        combined_scores = {}
        for node in self.G_real.nodes():
            score = (
                degree_cent[node] +
                betweenness_cent[node] +
                closeness_cent[node]
            )
            if eigenvector_cent:
                score += eigenvector_cent.get(node, 0)
            combined_scores[node] = score / (4 if eigenvector_cent else 3)
        
        top_combined = sorted(combined_scores.items(), key=lambda x: x[1], reverse=True)[:top_k]
        
        # Imprimir resultados
        print("\n" + "─"*80)
        print("📊 TOP VÉRTICES POR CENTRALIDADE")
        print("─"*80)
        
        print(f"\n🏆 Top {top_k} - Degree Centrality (Hubs):")
        for i, (node, score) in enumerate(top_degree, 1):
            print(f"   {i}. Nó {node}: {score:.6f}")
        
        print(f"\n🌉 Top {top_k} - Betweenness Centrality (Pontes):")
        for i, (node, score) in enumerate(top_betweenness, 1):
            print(f"   {i}. Nó {node}: {score:.6f}")
        
        print(f"\n📍 Top {top_k} - Closeness Centrality (Centralidade):")
        for i, (node, score) in enumerate(top_closeness, 1):
            print(f"   {i}. Nó {node}: {score:.6f}")
        
        print(f"\n⭐ Top {top_k} - Score Combinado:")
        for i, (node, score) in enumerate(top_combined, 1):
            print(f"   {i}. Nó {node}: {score:.6f}")
            
            # Análise individual do nó
            degree = self.G_real.degree(node)
            neighbors = list(self.G_real.neighbors(node))
            
            print(f"      → Grau: {degree}")
            print(f"      → Degree centrality: {degree_cent[node]:.4f}")
            print(f"      → Betweenness: {betweenness_cent[node]:.4f}")
            print(f"      → Closeness: {closeness_cent[node]:.4f}")
            
            # Justificativa
            if degree_cent[node] > 0.5:
                print(f"      ✓ Hub principal da rede")
            if betweenness_cent[node] > 0.1:
                print(f"      ✓ Ponte crucial entre comunidades")
            if closeness_cent[node] > 0.5:
                print(f"      ✓ Bem posicionado globalmente")
        
        centrality_results = {
            'degree': top_degree,
            'betweenness': top_betweenness,
            'closeness': top_closeness,
            'combined': top_combined,
            'all_scores': {
                'degree': degree_cent,
                'betweenness': betweenness_cent,
                'closeness': closeness_cent
            }
        }
        
        self.centralities = centrality_results
        return centrality_results
    
    # ==================== ANÁLISE COMPLETA ====================
    
    def full_analysis(self, generate_twins: bool = True):
        """Executa análise completa da Fase 3."""
        print("\n" + "🚀"*40)
        print("INICIANDO ANÁLISE COMPLETA - FASE 3")
        print("🚀"*40)
        
        # Passo 3.2
        if generate_twins:
            self.generate_synthetic_twins()
        
        # Calcular métricas
        self.compute_all_metrics()
        
        # Passo 3.3
        classification = self.classify_topology()
        
        # Passo 3.4
        centralities = self.analyze_centralities()
        
        # Gerar relatório
        self.generate_report()
        
        print("\n" + "✅"*40)
        print("ANÁLISE COMPLETA FINALIZADA!")
        print("✅"*40)
        
        return {
            'classification': classification,
            'centralities': centralities,
            'metrics': self.metrics
        }
    
    def generate_report(self):
        """Gera relatório completo da análise."""
        print("\n📄 Gerando relatório...")
        
        lines = []
        lines.append("="*80)
        lines.append(f"RELATÓRIO DE ANÁLISE - REDE REAL: {self.network_name}")
        lines.append("="*80)
        lines.append("")
        
        # Informações básicas
        lines.append("INFORMAÇÕES BÁSICAS")
        lines.append("-"*80)
        lines.append(f"Nome: {self.network_name}")
        lines.append(f"Nós: {self.N}")
        lines.append(f"Arestas: {self.M}")
        lines.append(f"Grau médio: {self.avg_degree:.2f}")
        lines.append("")
        
        # Classificação
        if hasattr(self, 'classification'):
            lines.append("CLASSIFICAÇÃO TOPOLÓGICA")
            lines.append("-"*80)
            lines.append(f"Categoria: {self.classification['category']}")
            lines.append("\nJustificativa:")
            for reason in self.classification['reasons']:
                lines.append(f"  • {reason}")
            lines.append("")
        
        # Centralidades
        if hasattr(self, 'centralities'):
            lines.append("TOP 3 VÉRTICES MAIS IMPORTANTES")
            lines.append("-"*80)
            for i, (node, score) in enumerate(self.centralities['combined'][:3], 1):
                lines.append(f"\n{i}. Nó {node} (Score: {score:.4f})")
                lines.append(f"   - Justificativa: Vértice crucial na rede")
        
        report_path = os.path.join(self.output_dir, 
                                   f'{self.network_name}_report.txt')
        with open(report_path, 'w') as f:
            f.write('\n'.join(lines))
        
        print(f"✓ Relatório salvo: {report_path}")


def main():
    """Exemplo de uso."""
    from load_real_network import RealNetworkLoader
    
    # Carregar rede
    loader = RealNetworkLoader()
    result = loader.load_interactive()
    
    if result:
        G, network_id, info = result
        
        # Análise completa
        analyzer = RealNetworkAnalyzer(G, network_id)
        results = analyzer.full_analysis()
        
        return analyzer, results
    
    return None


if __name__ == "__main__":
    main()
