"""
Script para análise e visualização dos datasets sintéticos gerados.
Gera gráficos comparativos e estatísticas por modelo.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
from scipy import stats


class DatasetAnalyzer:
    """
    Classe para análise e visualização de datasets de grafos sintéticos.
    """
    
    def __init__(self, dataset_path='synthetic_datasets/synthetic_graphs_dataset.csv'):
        """
        Inicializa o analisador carregando o dataset.
        
        Args:
            dataset_path: Caminho para o arquivo CSV do dataset
        """
        print(f"📂 Carregando dataset: {dataset_path}")
        self.df = pd.read_csv(dataset_path)
        self.output_dir = 'analysis_results'
        
        # Criar diretório para resultados
        os.makedirs(self.output_dir, exist_ok=True)
        
        print(f"✓ Dataset carregado: {len(self.df)} grafos")
        print(f"   Modelos: {self.df['model'].unique()}")
        print(f"   Tamanhos: {sorted(self.df['n'].unique())}")
        
        # Configurar estilo dos gráficos
        sns.set_style("whitegrid")
        sns.set_palette("husl")
        plt.rcParams['figure.figsize'] = (14, 8)
    
    def plot_metrics_by_size(self, metrics=['avg_clustering', 'avg_shortest_path', 
                                           'assortativity', 'avg_degree']):
        """
        Plota métricas em função do tamanho da rede para cada modelo.
        """
        print("\n📊 Gerando gráficos: Métricas vs Tamanho da Rede")
        
        n_metrics = len(metrics)
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        axes = axes.flatten()
        
        for idx, metric in enumerate(metrics):
            ax = axes[idx]
            
            for model in self.df['model'].unique():
                model_data = self.df[self.df['model'] == model]
                
                # Agrupar por tamanho e calcular média e desvio padrão
                stats_by_size = model_data.groupby('n')[metric].agg(['mean', 'std', 'count'])
                
                # Calcular erro padrão
                stats_by_size['se'] = stats_by_size['std'] / np.sqrt(stats_by_size['count'])
                
                # Plotar com barras de erro
                ax.errorbar(stats_by_size.index, stats_by_size['mean'], 
                           yerr=stats_by_size['se'],
                           marker='o', markersize=8, capsize=5, capthick=2,
                           linewidth=2, label=model, alpha=0.8)
            
            ax.set_xlabel('Tamanho da Rede (N)', fontsize=12, fontweight='bold')
            ax.set_ylabel(self._format_metric_name(metric), fontsize=12, fontweight='bold')
            ax.set_title(f'{self._format_metric_name(metric)} vs Tamanho', 
                        fontsize=13, fontweight='bold')
            ax.legend(fontsize=10)
            ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        save_path = os.path.join(self.output_dir, 'metrics_by_size.png')
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Gráfico salvo: {save_path}")
        plt.close()
    
    def plot_model_comparison_boxplots(self):
        """
        Cria boxplots comparando as métricas entre modelos.
        """
        print("\n📊 Gerando boxplots: Comparação entre Modelos")
        
        metrics = ['avg_clustering', 'avg_shortest_path', 'assortativity', 
                  'avg_degree', 'density']
        
        fig, axes = plt.subplots(2, 3, figsize=(18, 10))
        axes = axes.flatten()
        
        for idx, metric in enumerate(metrics):
            ax = axes[idx]
            
            # Criar boxplot
            sns.boxplot(data=self.df, x='model', y=metric, ax=ax, palette='Set2')
            
            ax.set_xlabel('Modelo', fontsize=11, fontweight='bold')
            ax.set_ylabel(self._format_metric_name(metric), fontsize=11, fontweight='bold')
            ax.set_title(self._format_metric_name(metric), fontsize=12, fontweight='bold')
            ax.tick_params(axis='x', rotation=15)
            ax.grid(True, alpha=0.3, axis='y')
        
        # Remover subplot extra
        fig.delaxes(axes[-1])
        
        plt.tight_layout()
        save_path = os.path.join(self.output_dir, 'model_comparison_boxplots.png')
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Gráfico salvo: {save_path}")
        plt.close()
    
    def plot_er_clustering_hypothesis(self):
        """
        Hipótese A: Clustering vs N para Erdös-Renyi (p constante).
        """
        print("\n📊 Gerando gráfico: Hipótese A (ER Clustering vs N)")
        
        er_data = self.df[self.df['model'] == 'Erdos-Renyi']
        
        fig, axes = plt.subplots(1, len(er_data['p'].unique()), 
                                figsize=(18, 5))
        
        for idx, p_val in enumerate(sorted(er_data['p'].unique())):
            ax = axes[idx]
            
            data_p = er_data[er_data['p'] == p_val]
            stats_by_n = data_p.groupby('n')['avg_clustering'].agg(['mean', 'std', 'count'])
            stats_by_n['se'] = stats_by_n['std'] / np.sqrt(stats_by_n['count'])
            
            # Plotar dados
            ax.errorbar(stats_by_n.index, stats_by_n['mean'], 
                       yerr=stats_by_n['se'],
                       marker='o', markersize=10, capsize=6, capthick=2,
                       linewidth=2, color='steelblue', alpha=0.8)
            
            # Ajustar linha de tendência
            x = stats_by_n.index.values
            y = stats_by_n['mean'].values
            z = np.polyfit(x, y, 1)
            p_fit = np.poly1d(z)
            ax.plot(x, p_fit(x), "--", color='red', alpha=0.6, linewidth=2,
                   label=f'Tendência: y={z[0]:.2e}x+{z[1]:.4f}')
            
            ax.set_xlabel('Tamanho da Rede (N)', fontsize=12, fontweight='bold')
            ax.set_ylabel('Coef. Clustering Médio', fontsize=12, fontweight='bold')
            ax.set_title(f'Erdös-Renyi (p={p_val})', fontsize=13, fontweight='bold')
            ax.legend(fontsize=9)
            ax.grid(True, alpha=0.3)
        
        plt.suptitle('Hipótese A: Clustering vs Tamanho (Erdös-Renyi)', 
                    fontsize=15, fontweight='bold', y=1.02)
        plt.tight_layout()
        save_path = os.path.join(self.output_dir, 'hypothesis_a_er_clustering.png')
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Gráfico salvo: {save_path}")
        plt.close()
    
    def plot_ba_vs_er_assortativity(self):
        """
        Hipótese B: Comparação de assortatividade entre BA e ER.
        """
        print("\n📊 Gerando gráfico: Hipótese B (Assortatividade BA vs ER)")
        
        ba_data = self.df[self.df['model'] == 'Barabasi-Albert']
        er_data = self.df[self.df['model'] == 'Erdos-Renyi']
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        
        # Boxplot
        ax1 = axes[0]
        comparison_data = pd.concat([
            ba_data[['assortativity']].assign(model='BA'),
            er_data[['assortativity']].assign(model='ER')
        ])
        sns.boxplot(data=comparison_data, x='model', y='assortativity', 
                   ax=ax1, palette=['#FF6B6B', '#4ECDC4'])
        ax1.axhline(y=0, color='black', linestyle='--', alpha=0.5, linewidth=1)
        ax1.set_xlabel('Modelo', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Assortatividade', fontsize=12, fontweight='bold')
        ax1.set_title('Distribuição de Assortatividade', fontsize=13, fontweight='bold')
        ax1.grid(True, alpha=0.3, axis='y')
        
        # Comparação por tamanho
        ax2 = axes[1]
        for model, data in [('BA', ba_data), ('ER', er_data)]:
            stats_by_n = data.groupby('n')['assortativity'].agg(['mean', 'std', 'count'])
            stats_by_n['se'] = stats_by_n['std'] / np.sqrt(stats_by_n['count'])
            
            ax2.errorbar(stats_by_n.index, stats_by_n['mean'], 
                        yerr=stats_by_n['se'],
                        marker='o', markersize=8, capsize=5, capthick=2,
                        linewidth=2, label=model, alpha=0.8)
        
        ax2.axhline(y=0, color='black', linestyle='--', alpha=0.5, linewidth=1,
                   label='Neutro (r=0)')
        ax2.set_xlabel('Tamanho da Rede (N)', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Assortatividade Média', fontsize=12, fontweight='bold')
        ax2.set_title('Assortatividade vs Tamanho', fontsize=13, fontweight='bold')
        ax2.legend(fontsize=10)
        ax2.grid(True, alpha=0.3)
        
        plt.suptitle('Hipótese B: Assortatividade em BA vs ER', 
                    fontsize=15, fontweight='bold', y=1.02)
        plt.tight_layout()
        save_path = os.path.join(self.output_dir, 'hypothesis_b_assortativity.png')
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Gráfico salvo: {save_path}")
        plt.close()
    
    def plot_ws_small_world_tradeoff(self):
        """
        Hipótese C: Trade-off entre caminho médio e clustering no WS.
        """
        print("\n📊 Gerando gráfico: Hipótese C (WS Small World Trade-off)")
        
        ws_data = self.df[self.df['model'] == 'Watts-Strogatz']
        
        # Normalizar por valores de rede regular (p=0) se disponível
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        # Para cada combinação de N e k
        plot_idx = 0
        for n_val in sorted(ws_data['n'].unique())[:2]:  # Pegar 2 tamanhos
            for k_val in sorted(ws_data['k'].unique())[:2]:  # Pegar 2 valores de k
                ax = axes[plot_idx // 2, plot_idx % 2]
                
                data_subset = ws_data[(ws_data['n'] == n_val) & (ws_data['k'] == k_val)]
                
                if len(data_subset) == 0:
                    continue
                
                # Agrupar por probabilidade de rewiring
                stats = data_subset.groupby('p').agg({
                    'avg_shortest_path': ['mean', 'std', 'count'],
                    'avg_clustering': ['mean', 'std', 'count']
                }).reset_index()
                
                # Calcular erros padrão
                stats[('avg_shortest_path', 'se')] = (
                    stats[('avg_shortest_path', 'std')] / 
                    np.sqrt(stats[('avg_shortest_path', 'count')])
                )
                stats[('avg_clustering', 'se')] = (
                    stats[('avg_clustering', 'std')] / 
                    np.sqrt(stats[('avg_clustering', 'count')])
                )
                
                # Plot duplo eixo Y
                ax_twin = ax.twinx()
                
                # Caminho médio (azul)
                line1 = ax.errorbar(stats['p'], stats[('avg_shortest_path', 'mean')],
                                   yerr=stats[('avg_shortest_path', 'se')],
                                   marker='o', markersize=8, capsize=5,
                                   linewidth=2, color='#2E86AB', alpha=0.8,
                                   label='Caminho Médio')
                
                # Clustering (vermelho)
                line2 = ax_twin.errorbar(stats['p'], stats[('avg_clustering', 'mean')],
                                        yerr=stats[('avg_clustering', 'se')],
                                        marker='s', markersize=8, capsize=5,
                                        linewidth=2, color='#A23B72', alpha=0.8,
                                        label='Clustering')
                
                ax.set_xlabel('Probabilidade de Rewiring (p)', fontsize=11, fontweight='bold')
                ax.set_ylabel('Caminho Médio', fontsize=11, fontweight='bold', color='#2E86AB')
                ax_twin.set_ylabel('Coef. Clustering', fontsize=11, fontweight='bold', color='#A23B72')
                ax.set_title(f'WS: N={n_val}, k={k_val}', fontsize=12, fontweight='bold')
                
                ax.tick_params(axis='y', labelcolor='#2E86AB')
                ax_twin.tick_params(axis='y', labelcolor='#A23B72')
                
                ax.grid(True, alpha=0.3)
                
                # Combinar legendas
                lines = [line1, line2]
                labels = [l.get_label() for l in lines]
                ax.legend(lines, labels, loc='upper right', fontsize=9)
                
                plot_idx += 1
        
        plt.suptitle('Hipótese C: Trade-off Small World (Watts-Strogatz)', 
                    fontsize=15, fontweight='bold', y=1.00)
        plt.tight_layout()
        save_path = os.path.join(self.output_dir, 'hypothesis_c_small_world.png')
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Gráfico salvo: {save_path}")
        plt.close()
    
    def generate_statistical_report(self):
        """
        Gera relatório estatístico comparando os modelos.
        """
        print("\n📋 Gerando relatório estatístico")
        
        report_lines = []
        report_lines.append("="*80)
        report_lines.append("RELATÓRIO ESTATÍSTICO - ANÁLISE DE GRAFOS SINTÉTICOS")
        report_lines.append("="*80)
        report_lines.append("")
        
        # Estatísticas por modelo
        for model in self.df['model'].unique():
            model_data = self.df[self.df['model'] == model]
            
            report_lines.append(f"\n{'='*80}")
            report_lines.append(f"MODELO: {model}")
            report_lines.append(f"{'='*80}")
            report_lines.append(f"Total de instâncias: {len(model_data)}")
            report_lines.append("")
            
            # Métricas principais
            metrics = ['avg_degree', 'avg_clustering', 'avg_shortest_path', 'assortativity']
            
            report_lines.append("Estatísticas Descritivas:")
            report_lines.append("-" * 80)
            
            for metric in metrics:
                values = model_data[metric].dropna()
                report_lines.append(f"\n{self._format_metric_name(metric)}:")
                report_lines.append(f"  Média: {values.mean():.6f}")
                report_lines.append(f"  Desvio Padrão: {values.std():.6f}")
                report_lines.append(f"  Mediana: {values.median():.6f}")
                report_lines.append(f"  Min: {values.min():.6f}")
                report_lines.append(f"  Max: {values.max():.6f}")
        
        # Testes estatísticos entre modelos
        report_lines.append(f"\n\n{'='*80}")
        report_lines.append("TESTES ESTATÍSTICOS - COMPARAÇÕES ENTRE MODELOS")
        report_lines.append("="*80)
        
        models = self.df['model'].unique()
        for i, model1 in enumerate(models):
            for model2 in models[i+1:]:
                report_lines.append(f"\n{model1} vs {model2}:")
                report_lines.append("-" * 80)
                
                data1 = self.df[self.df['model'] == model1]['assortativity'].dropna()
                data2 = self.df[self.df['model'] == model2]['assortativity'].dropna()
                
                # Teste t
                t_stat, p_value = stats.ttest_ind(data1, data2)
                report_lines.append(f"Assortatividade - Teste t:")
                report_lines.append(f"  t-statistic: {t_stat:.4f}")
                report_lines.append(f"  p-value: {p_value:.6f}")
                report_lines.append(f"  Significativo? {'Sim' if p_value < 0.05 else 'Não'} (α=0.05)")
        
        # Salvar relatório
        report_path = os.path.join(self.output_dir, 'statistical_report.txt')
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(report_lines))
        
        print(f"✓ Relatório salvo: {report_path}")
        
        # Também imprimir na tela
        print("\n" + '\n'.join(report_lines[:50]))  # Primeiras 50 linhas
        
        return report_lines
    
    def analyze_all(self):
        """
        Executa todas as análises e gera todos os gráficos.
        """
        print("\n" + "🎨"*35)
        print("INICIANDO ANÁLISE COMPLETA DO DATASET")
        print("🎨"*35)
        
        self.plot_metrics_by_size()
        self.plot_model_comparison_boxplots()
        self.plot_er_clustering_hypothesis()
        self.plot_ba_vs_er_assortativity()
        self.plot_ws_small_world_tradeoff()
        self.generate_statistical_report()
        
        print("\n" + "✅"*35)
        print("ANÁLISE COMPLETA FINALIZADA!")
        print("✅"*35)
        print(f"\nResultados salvos em: {self.output_dir}/")
        print("Arquivos gerados:")
        for file in os.listdir(self.output_dir):
            print(f"  - {file}")
    
    def _format_metric_name(self, metric):
        """Formata nomes de métricas para visualização."""
        names = {
            'avg_degree': 'Grau Médio',
            'avg_clustering': 'Coef. Clustering',
            'avg_shortest_path': 'Caminho Médio',
            'assortativity': 'Assortatividade',
            'density': 'Densidade',
            'diameter': 'Diâmetro'
        }
        return names.get(metric, metric.replace('_', ' ').title())


def main():
    """Função principal para executar a análise."""
    
    # Criar analisador
    analyzer = DatasetAnalyzer('synthetic_datasets/synthetic_graphs_dataset.csv')
    
    # Executar todas as análises
    analyzer.analyze_all()


if __name__ == "__main__":
    main()
