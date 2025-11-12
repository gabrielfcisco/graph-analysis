"""
Script para Validação Detalhada das Hipóteses (Passo 2.3)

Testa as 3 hipóteses do projeto com análises estatísticas e gráficos conclusivos:
- Hipótese A: Clustering vs Aleatoriedade (ER)
- Hipótese B: Assortatividade em Escala (BA vs ER)
- Hipótese C: Small World Trade-off (WS)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.optimize import curve_fit
import os


class HypothesisValidator:
    """
    Classe para validação das hipóteses com análises estatísticas detalhadas.
    """
    
    def __init__(self, dataset_path='synthetic_datasets/synthetic_graphs_dataset.csv'):
        """Inicializa o validador carregando o dataset."""
        print("="*80)
        print("🔬 VALIDAÇÃO DE HIPÓTESES - Análise de Redes Complexas")
        print("="*80)
        
        self.df = pd.read_csv(dataset_path)
        self.output_dir = 'hypothesis_validation'
        os.makedirs(self.output_dir, exist_ok=True)
        
        print(f"\n✓ Dataset carregado: {len(self.df)} grafos")
        print(f"✓ Diretório de saída: {self.output_dir}/")
        
        # Configurar estilo
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (14, 8)
        
        self.results = {}
    
    # ==================== HIPÓTESE A ====================
    
    def validate_hypothesis_a(self):
        """
        Hipótese A: Clustering vs Aleatoriedade em ER
        
        "O coeficiente de clustering em grafos ER decai linearmente 
        conforme o número de vértices aumenta, mantendo p constante?"
        """
        print("\n" + "="*80)
        print("📊 HIPÓTESE A: Clustering vs Aleatoriedade (Erdös-Renyi)")
        print("="*80)
        
        # Filtrar dados ER
        er_data = self.df[self.df['model'] == 'Erdos-Renyi'].copy()
        
        if len(er_data) == 0:
            print("❌ Nenhum dado Erdös-Renyi encontrado!")
            return None
        
        print(f"\n📈 Analisando {len(er_data)} grafos Erdös-Renyi...")
        
        # Análise por cada valor de p
        p_values = sorted(er_data['p'].unique())
        print(f"Valores de p testados: {p_values}")
        
        results = {}
        
        fig, axes = plt.subplots(1, len(p_values), figsize=(6*len(p_values), 5))
        if len(p_values) == 1:
            axes = [axes]
        
        for idx, p_val in enumerate(p_values):
            ax = axes[idx]
            
            # Filtrar por p
            data_p = er_data[er_data['p'] == p_val]
            
            # Agrupar por tamanho
            stats_by_n = data_p.groupby('n')['avg_clustering'].agg(['mean', 'std', 'count'])
            stats_by_n['se'] = stats_by_n['std'] / np.sqrt(stats_by_n['count'])
            
            x = stats_by_n.index.values
            y = stats_by_n['mean'].values
            yerr = stats_by_n['se'].values
            
            # Plotar dados
            ax.errorbar(x, y, yerr=yerr, 
                       fmt='o', markersize=10, capsize=8, capthick=2,
                       linewidth=2, color='steelblue', alpha=0.8,
                       label='Dados observados')
            
            # Ajuste linear
            slope, intercept, r_value, p_value_stat, std_err = stats.linregress(x, y)
            y_pred = slope * x + intercept
            
            ax.plot(x, y_pred, '--', color='red', linewidth=2, alpha=0.7,
                   label=f'Ajuste linear\n(R²={r_value**2:.4f})')
            
            # Configurar gráfico
            ax.set_xlabel('Tamanho da Rede (N)', fontsize=13, fontweight='bold')
            ax.set_ylabel('Coef. Clustering Médio', fontsize=13, fontweight='bold')
            ax.set_title(f'Erdös-Renyi: p={p_val}\nSlope={slope:.2e}', 
                        fontsize=14, fontweight='bold')
            ax.legend(fontsize=10, loc='best')
            ax.grid(True, alpha=0.3)
            
            # Armazenar resultados
            results[f'p={p_val}'] = {
                'slope': slope,
                'intercept': intercept,
                'r_squared': r_value**2,
                'p_value': p_value_stat,
                'std_err': std_err,
                'interpretation': self._interpret_linear_trend(slope, r_value**2, p_value_stat)
            }
            
            print(f"\n  p = {p_val}:")
            print(f"    Slope (coef. angular): {slope:.6e}")
            print(f"    R² (qualidade do ajuste): {r_value**2:.4f}")
            print(f"    p-value: {p_value_stat:.6f}")
        
        plt.tight_layout()
        save_path = os.path.join(self.output_dir, 'hypothesis_a_er_clustering.png')
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"\n✓ Gráfico salvo: {save_path}")
        plt.close()
        
        # Conclusão
        self._print_hypothesis_a_conclusion(results)
        self.results['hypothesis_a'] = results
        
        return results
    
    def _interpret_linear_trend(self, slope, r_squared, p_value):
        """Interpreta a tendência linear."""
        if p_value < 0.05:
            if slope < 0:
                strength = "forte" if r_squared > 0.8 else "moderado" if r_squared > 0.5 else "fraco"
                return f"Decaimento linear {strength} (negativo significativo)"
            else:
                return "Crescimento linear significativo (contrário ao esperado)"
        else:
            return "Sem tendência linear significativa"
    
    def _print_hypothesis_a_conclusion(self, results):
        """Imprime conclusão da Hipótese A."""
        print("\n" + "─"*80)
        print("📝 CONCLUSÃO - HIPÓTESE A")
        print("─"*80)
        
        print("\n🎯 Hipótese Testada:")
        print("   'O clustering em ER decai linearmente com N (mantendo p constante)?'")
        
        print("\n📊 Resultados:")
        all_negative = all(r['slope'] < 0 for r in results.values())
        all_significant = all(r['p_value'] < 0.05 for r in results.values())
        
        for p_val, res in results.items():
            print(f"\n   {p_val}:")
            print(f"     - Coef. Angular: {res['slope']:.6e}")
            print(f"     - R²: {res['r_squared']:.4f}")
            print(f"     - Interpretação: {res['interpretation']}")
        
        print("\n✅ VEREDITO:")
        if all_negative and all_significant:
            print("   HIPÓTESE CONFIRMADA ✓")
            print("   O clustering em grafos ER decai conforme N aumenta.")
            print("   O decaimento é consistente para diferentes valores de p.")
        elif all_negative:
            print("   HIPÓTESE PARCIALMENTE CONFIRMADA")
            print("   O clustering decai, mas nem todos os ajustes são estatisticamente")
            print("   significativos (pode precisar de mais amostras).")
        else:
            print("   HIPÓTESE NÃO CONFIRMADA")
            print("   O padrão observado não corresponde ao esperado.")
        
        print("\n💡 Explicação Teórica:")
        print("   Em grafos ER, o clustering esperado é C ≈ p (probabilidade de conexão).")
        print("   Para p fixo, C não depende de N teoricamente. Porém, em grafos finitos,")
        print("   efeitos de tamanho finito podem causar pequenas variações.")
    
    # ==================== HIPÓTESE B ====================
    
    def validate_hypothesis_b(self):
        """
        Hipótese B: Assortatividade em Escala
        
        "Redes BA são desassortativas (r < 0) enquanto redes ER são neutras (r ≈ 0)?"
        """
        print("\n" + "="*80)
        print("📊 HIPÓTESE B: Assortatividade em Escala (BA vs ER)")
        print("="*80)
        
        # Filtrar dados
        ba_data = self.df[self.df['model'] == 'Barabasi-Albert'].copy()
        er_data = self.df[self.df['model'] == 'Erdos-Renyi'].copy()
        
        if len(ba_data) == 0 or len(er_data) == 0:
            print("❌ Dados insuficientes!")
            return None
        
        print(f"\n📈 Analisando:")
        print(f"   - {len(ba_data)} grafos Barabási-Albert")
        print(f"   - {len(er_data)} grafos Erdös-Renyi")
        
        # Estatísticas
        ba_assort = ba_data['assortativity'].dropna()
        er_assort = er_data['assortativity'].dropna()
        
        ba_mean = ba_assort.mean()
        ba_std = ba_assort.std()
        er_mean = er_assort.mean()
        er_std = er_assort.std()
        
        print(f"\n📊 Estatísticas de Assortatividade:")
        print(f"   BA: μ = {ba_mean:.4f}, σ = {ba_std:.4f}")
        print(f"   ER: μ = {er_mean:.4f}, σ = {er_std:.4f}")
        
        # Teste t de Student
        t_stat, p_value = stats.ttest_ind(ba_assort, er_assort)
        
        print(f"\n🔬 Teste t de Student:")
        print(f"   t-statistic = {t_stat:.4f}")
        print(f"   p-value = {p_value:.6f}")
        print(f"   Significativo? {'Sim ✓' if p_value < 0.05 else 'Não ✗'} (α=0.05)")
        
        # Visualização
        fig, axes = plt.subplots(1, 3, figsize=(18, 5))
        
        # Subplot 1: Boxplots
        ax1 = axes[0]
        comparison_data = pd.concat([
            pd.DataFrame({'assortativity': ba_assort, 'model': 'BA'}),
            pd.DataFrame({'assortativity': er_assort, 'model': 'ER'})
        ])
        
        sns.boxplot(data=comparison_data, x='model', y='assortativity', 
                   ax=ax1, palette=['#FF6B6B', '#4ECDC4'])
        ax1.axhline(y=0, color='black', linestyle='--', alpha=0.5, linewidth=2,
                   label='Neutro (r=0)')
        ax1.set_xlabel('Modelo', fontsize=13, fontweight='bold')
        ax1.set_ylabel('Assortatividade', fontsize=13, fontweight='bold')
        ax1.set_title('Distribuição de Assortatividade', fontsize=14, fontweight='bold')
        ax1.legend(fontsize=10)
        ax1.grid(True, alpha=0.3, axis='y')
        
        # Subplot 2: Histogramas
        ax2 = axes[1]
        ax2.hist(ba_assort, bins=20, alpha=0.6, label='BA', color='#FF6B6B', edgecolor='black')
        ax2.hist(er_assort, bins=20, alpha=0.6, label='ER', color='#4ECDC4', edgecolor='black')
        ax2.axvline(x=0, color='black', linestyle='--', linewidth=2, alpha=0.5)
        ax2.axvline(x=ba_mean, color='#FF6B6B', linestyle='-', linewidth=2, 
                   label=f'BA: μ={ba_mean:.3f}')
        ax2.axvline(x=er_mean, color='#4ECDC4', linestyle='-', linewidth=2,
                   label=f'ER: μ={er_mean:.3f}')
        ax2.set_xlabel('Assortatividade', fontsize=13, fontweight='bold')
        ax2.set_ylabel('Frequência', fontsize=13, fontweight='bold')
        ax2.set_title('Distribuições Sobrepostas', fontsize=14, fontweight='bold')
        ax2.legend(fontsize=10)
        ax2.grid(True, alpha=0.3, axis='y')
        
        # Subplot 3: Por tamanho
        ax3 = axes[2]
        for model, data, color in [('BA', ba_data, '#FF6B6B'), ('ER', er_data, '#4ECDC4')]:
            stats_by_n = data.groupby('n')['assortativity'].agg(['mean', 'std', 'count'])
            stats_by_n['se'] = stats_by_n['std'] / np.sqrt(stats_by_n['count'])
            
            ax3.errorbar(stats_by_n.index, stats_by_n['mean'], 
                        yerr=stats_by_n['se'],
                        marker='o', markersize=8, capsize=5, capthick=2,
                        linewidth=2, label=model, alpha=0.8, color=color)
        
        ax3.axhline(y=0, color='black', linestyle='--', alpha=0.5, linewidth=2,
                   label='Neutro (r=0)')
        ax3.set_xlabel('Tamanho da Rede (N)', fontsize=13, fontweight='bold')
        ax3.set_ylabel('Assortatividade Média', fontsize=13, fontweight='bold')
        ax3.set_title('Assortatividade vs Tamanho', fontsize=14, fontweight='bold')
        ax3.legend(fontsize=10)
        ax3.grid(True, alpha=0.3)
        
        plt.suptitle('Hipótese B: Assortatividade BA vs ER', 
                    fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        save_path = os.path.join(self.output_dir, 'hypothesis_b_assortativity.png')
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"\n✓ Gráfico salvo: {save_path}")
        plt.close()
        
        # Conclusão
        results = {
            'ba_mean': ba_mean,
            'ba_std': ba_std,
            'er_mean': er_mean,
            'er_std': er_std,
            't_statistic': t_stat,
            'p_value': p_value,
            'significant': p_value < 0.05
        }
        
        self._print_hypothesis_b_conclusion(results)
        self.results['hypothesis_b'] = results
        
        return results
    
    def _print_hypothesis_b_conclusion(self, results):
        """Imprime conclusão da Hipótese B."""
        print("\n" + "─"*80)
        print("📝 CONCLUSÃO - HIPÓTESE B")
        print("─"*80)
        
        print("\n🎯 Hipótese Testada:")
        print("   'Redes BA são desassortativas (r < 0) e redes ER são neutras (r ≈ 0)?'")
        
        print("\n📊 Resultados:")
        print(f"   BA: μ = {results['ba_mean']:.4f} ({'Desassortativo ✓' if results['ba_mean'] < 0 else 'Assortativo'})")
        print(f"   ER: μ = {results['er_mean']:.4f} ({'Neutro ✓' if abs(results['er_mean']) < 0.1 else 'Não neutro'})")
        print(f"   Diferença significativa: {'Sim ✓' if results['significant'] else 'Não ✗'}")
        
        print("\n✅ VEREDITO:")
        ba_desassortative = results['ba_mean'] < -0.05
        er_neutral = abs(results['er_mean']) < 0.1
        
        if ba_desassortative and er_neutral and results['significant']:
            print("   HIPÓTESE CONFIRMADA ✓")
            print("   Redes BA são claramente desassortativas (nós de alto grau")
            print("   conectam-se preferencialmente a nós de baixo grau).")
            print("   Redes ER são aproximadamente neutras.")
        elif ba_desassortative and results['significant']:
            print("   HIPÓTESE PARCIALMENTE CONFIRMADA")
            print("   BA é desassortativo, mas ER não é perfeitamente neutro.")
        else:
            print("   HIPÓTESE NÃO CONFIRMADA")
            print("   Os padrões não correspondem completamente ao esperado.")
        
        print("\n💡 Explicação Teórica:")
        print("   - BA (Livre de Escala): Crescimento preferencial cria hubs.")
        print("     Hubs tendem a conectar-se a nós novos (baixo grau) → r < 0")
        print("   - ER (Aleatório): Conexões aleatórias não favorecem padrões → r ≈ 0")
    
    # ==================== HIPÓTESE C ====================
    
    def validate_hypothesis_c(self):
        """
        Hipótese C: Small World Trade-off
        
        "No modelo WS, existe uma faixa crítica de p onde o caminho médio 
        diminui drasticamente sem sacrificar significativamente o clustering?"
        """
        print("\n" + "="*80)
        print("📊 HIPÓTESE C: Small World Trade-off (Watts-Strogatz)")
        print("="*80)
        
        # Filtrar dados WS
        ws_data = self.df[self.df['model'] == 'Watts-Strogatz'].copy()
        
        if len(ws_data) == 0:
            print("❌ Nenhum dado Watts-Strogatz encontrado!")
            return None
        
        print(f"\n📈 Analisando {len(ws_data)} grafos Watts-Strogatz...")
        
        # Selecionar configuração representativa
        n_val = ws_data['n'].mode()[0]  # Tamanho mais comum
        k_val = ws_data['k'].mode()[0]  # k mais comum
        
        data_subset = ws_data[(ws_data['n'] == n_val) & (ws_data['k'] == k_val)]
        
        print(f"Configuração analisada: N={n_val}, k={k_val}")
        print(f"Número de grafos: {len(data_subset)}")
        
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
        
        # Normalizar
        L_0 = stats[('avg_shortest_path', 'mean')].iloc[0] if stats['p'].iloc[0] < 0.02 else None
        C_0 = stats[('avg_clustering', 'mean')].iloc[0] if stats['p'].iloc[0] < 0.02 else None
        
        if L_0 and C_0:
            stats['L_norm'] = stats[('avg_shortest_path', 'mean')] / L_0
            stats['C_norm'] = stats[('avg_clustering', 'mean')] / C_0
        else:
            stats['L_norm'] = stats[('avg_shortest_path', 'mean')]
            stats['C_norm'] = stats[('avg_clustering', 'mean')]
        
        # Visualização
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))
        
        # Subplot 1: Métricas absolutas
        ax1 = axes[0]
        ax1_twin = ax1.twinx()
        
        line1 = ax1.errorbar(stats['p'], stats[('avg_shortest_path', 'mean')],
                            yerr=stats[('avg_shortest_path', 'se')],
                            marker='o', markersize=10, capsize=6, capthick=2,
                            linewidth=3, color='#2E86AB', alpha=0.8,
                            label='Caminho Médio (L)')
        
        line2 = ax1_twin.errorbar(stats['p'], stats[('avg_clustering', 'mean')],
                                  yerr=stats[('avg_clustering', 'se')],
                                  marker='s', markersize=10, capsize=6, capthick=2,
                                  linewidth=3, color='#A23B72', alpha=0.8,
                                  label='Clustering (C)')
        
        ax1.set_xlabel('Probabilidade de Rewiring (p)', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Caminho Médio', fontsize=13, fontweight='bold', color='#2E86AB')
        ax1_twin.set_ylabel('Coef. Clustering', fontsize=13, fontweight='bold', color='#A23B72')
        ax1.set_title(f'WS: N={n_val}, k={k_val}\nMétricas Absolutas', 
                     fontsize=14, fontweight='bold')
        ax1.set_xscale('log')
        ax1.tick_params(axis='y', labelcolor='#2E86AB')
        ax1_twin.tick_params(axis='y', labelcolor='#A23B72')
        ax1.grid(True, alpha=0.3)
        
        lines = [line1, line2]
        labels = [l.get_label() for l in lines]
        ax1.legend(lines, labels, loc='upper right', fontsize=11)
        
        # Subplot 2: Métricas normalizadas
        ax2 = axes[1]
        ax2.plot(stats['p'], stats['L_norm'], 
                marker='o', markersize=10, linewidth=3, 
                color='#2E86AB', alpha=0.8, label='L/L₀ (Normalizado)')
        ax2.plot(stats['p'], stats['C_norm'], 
                marker='s', markersize=10, linewidth=3,
                color='#A23B72', alpha=0.8, label='C/C₀ (Normalizado)')
        
        # Destacar região crítica
        critical_zone = (stats['p'] >= 0.01) & (stats['p'] <= 0.1)
        if critical_zone.any():
            ax2.axvspan(0.01, 0.1, alpha=0.2, color='yellow', label='Zona Crítica')
        
        ax2.set_xlabel('Probabilidade de Rewiring (p)', fontsize=14, fontweight='bold')
        ax2.set_ylabel('Métrica Normalizada', fontsize=13, fontweight='bold')
        ax2.set_title(f'WS: N={n_val}, k={k_val}\nMétricas Normalizadas', 
                     fontsize=14, fontweight='bold')
        ax2.set_xscale('log')
        ax2.legend(fontsize=11, loc='best')
        ax2.grid(True, alpha=0.3)
        ax2.axhline(y=1.0, color='gray', linestyle='--', alpha=0.5)
        
        plt.suptitle('Hipótese C: Small World Trade-off (Watts-Strogatz)', 
                    fontsize=16, fontweight='bold', y=1.00)
        plt.tight_layout()
        save_path = os.path.join(self.output_dir, 'hypothesis_c_small_world.png')
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"\n✓ Gráfico salvo: {save_path}")
        plt.close()
        
        # Identificar zona crítica
        results = self._identify_critical_zone(stats)
        
        self._print_hypothesis_c_conclusion(results, n_val, k_val)
        self.results['hypothesis_c'] = results
        
        return results
    
    def _identify_critical_zone(self, stats):
        """Identifica a zona crítica do trade-off."""
        # Calcular taxas de mudança
        stats['L_change'] = stats['L_norm'].diff() / stats['p'].diff()
        stats['C_change'] = stats['C_norm'].diff() / stats['p'].diff()
        
        # Encontrar onde L cai mais rápido mas C ainda é alto
        stats['trade_off_score'] = -stats['L_change'] / (1 - stats['C_norm'] + 0.01)
        
        best_idx = stats['trade_off_score'].idxmax()
        best_p = stats.loc[best_idx, 'p']
        
        # Definir faixa crítica
        critical_p_min = max(0.01, best_p * 0.5)
        critical_p_max = min(0.2, best_p * 2)
        
        return {
            'best_p': best_p,
            'critical_range': (critical_p_min, critical_p_max),
            'stats': stats
        }
    
    def _print_hypothesis_c_conclusion(self, results, n, k):
        """Imprime conclusão da Hipótese C."""
        print("\n" + "─"*80)
        print("📝 CONCLUSÃO - HIPÓTESE C")
        print("─"*80)
        
        print("\n🎯 Hipótese Testada:")
        print("   'Existe uma faixa crítica de p no WS onde L diminui drasticamente")
        print("    sem sacrificar significativamente C?'")
        
        print(f"\n📊 Resultados (N={n}, k={k}):")
        print(f"   Melhor p (trade-off ótimo): {results['best_p']:.4f}")
        print(f"   Faixa crítica estimada: {results['critical_range'][0]:.4f} < p < {results['critical_range'][1]:.4f}")
        
        print("\n✅ VEREDITO:")
        if 0.005 < results['best_p'] < 0.15:
            print("   HIPÓTESE CONFIRMADA ✓")
            print("   Existe claramente uma faixa crítica onde o modelo WS exibe")
            print("   propriedades Small World: caminho curto (como aleatório)")
            print("   MAS clustering alto (como regular).")
        else:
            print("   HIPÓTESE PARCIALMENTE CONFIRMADA")
            print("   A transição existe, mas a faixa ótima pode variar com os parâmetros.")
        
        print("\n💡 Explicação Teórica:")
        print("   - p ≈ 0: Rede regular → Alto clustering, alto caminho médio")
        print("   - p ≈ 1: Rede aleatória → Baixo clustering, baixo caminho médio")
        print("   - 0.01 < p < 0.1: SMALL WORLD → Alto clustering, baixo caminho médio")
        print("   Esta zona crítica é o 'fenômeno small world' de Watts & Strogatz!")
    
    # ==================== RELATÓRIO COMPLETO ====================
    
    def generate_full_report(self):
        """Gera relatório completo em texto."""
        print("\n" + "="*80)
        print("📄 GERANDO RELATÓRIO COMPLETO")
        print("="*80)
        
        report_lines = []
        report_lines.append("="*80)
        report_lines.append("RELATÓRIO DE VALIDAÇÃO DE HIPÓTESES")
        report_lines.append("Análise de Redes Complexas - Parte 1")
        report_lines.append("="*80)
        report_lines.append("")
        report_lines.append(f"Data de execução: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append(f"Total de grafos analisados: {len(self.df)}")
        report_lines.append("")
        
        # Hipótese A
        if 'hypothesis_a' in self.results:
            report_lines.append("\n" + "="*80)
            report_lines.append("HIPÓTESE A: Clustering vs Aleatoriedade (Erdös-Renyi)")
            report_lines.append("="*80)
            report_lines.append("")
            report_lines.append("Pergunta de Pesquisa:")
            report_lines.append("'O coeficiente de clustering em grafos ER decai linearmente")
            report_lines.append(" conforme o número de vértices aumenta, mantendo p constante?'")
            report_lines.append("")
            report_lines.append("Resultados:")
            for p_val, res in self.results['hypothesis_a'].items():
                report_lines.append(f"\n{p_val}:")
                report_lines.append(f"  - Coeficiente angular: {res['slope']:.6e}")
                report_lines.append(f"  - R²: {res['r_squared']:.4f}")
                report_lines.append(f"  - p-value: {res['p_value']:.6f}")
                report_lines.append(f"  - Interpretação: {res['interpretation']}")
        
        # Hipótese B
        if 'hypothesis_b' in self.results:
            report_lines.append("\n" + "="*80)
            report_lines.append("HIPÓTESE B: Assortatividade em Escala (BA vs ER)")
            report_lines.append("="*80)
            report_lines.append("")
            report_lines.append("Pergunta de Pesquisa:")
            report_lines.append("'Redes BA são desassortativas (r < 0) enquanto")
            report_lines.append(" redes ER são neutras (r ≈ 0)?'")
            report_lines.append("")
            res = self.results['hypothesis_b']
            report_lines.append("Resultados:")
            report_lines.append(f"  BA: μ = {res['ba_mean']:.4f}, σ = {res['ba_std']:.4f}")
            report_lines.append(f"  ER: μ = {res['er_mean']:.4f}, σ = {res['er_std']:.4f}")
            report_lines.append(f"  Teste t: t = {res['t_statistic']:.4f}, p = {res['p_value']:.6f}")
            report_lines.append(f"  Significativo: {'Sim' if res['significant'] else 'Não'} (α=0.05)")
        
        # Hipótese C
        if 'hypothesis_c' in self.results:
            report_lines.append("\n" + "="*80)
            report_lines.append("HIPÓTESE C: Small World Trade-off (Watts-Strogatz)")
            report_lines.append("="*80)
            report_lines.append("")
            report_lines.append("Pergunta de Pesquisa:")
            report_lines.append("'Existe uma faixa crítica de p no WS onde o caminho médio")
            report_lines.append(" diminui drasticamente sem sacrificar significativamente o clustering?'")
            report_lines.append("")
            res = self.results['hypothesis_c']
            report_lines.append("Resultados:")
            report_lines.append(f"  p ótimo: {res['best_p']:.4f}")
            report_lines.append(f"  Faixa crítica: {res['critical_range'][0]:.4f} < p < {res['critical_range'][1]:.4f}")
        
        # Salvar relatório
        report_path = os.path.join(self.output_dir, 'hypothesis_validation_report.txt')
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(report_lines))
        
        print(f"\n✓ Relatório salvo: {report_path}")
        
        return '\n'.join(report_lines)
    
    # ==================== EXECUÇÃO COMPLETA ====================
    
    def validate_all(self):
        """Executa validação de todas as hipóteses."""
        print("\n🚀 Iniciando validação de todas as hipóteses...\n")
        
        self.validate_hypothesis_a()
        self.validate_hypothesis_b()
        self.validate_hypothesis_c()
        
        report = self.generate_full_report()
        
        print("\n" + "✅"*40)
        print("VALIDAÇÃO COMPLETA!")
        print("✅"*40)
        print(f"\nArquivos gerados em: {self.output_dir}/")
        print("  - hypothesis_a_er_clustering.png")
        print("  - hypothesis_b_assortativity.png")
        print("  - hypothesis_c_small_world.png")
        print("  - hypothesis_validation_report.txt")
        
        return self.results


def main():
    """Função principal."""
    # Criar validador
    validator = HypothesisValidator('synthetic_datasets/synthetic_graphs_dataset.csv')
    
    # Executar validação completa
    results = validator.validate_all()
    
    return results


if __name__ == "__main__":
    main()
