"""
Módulo para análise qualitativa de redes (Fase 4.1).
Análise de robustez, difusão, preservação e navegabilidade.
"""

import networkx as nx
import numpy as np
from typing import Dict, Tuple, List
import os


class QualitativeAnalyzer:
    """
    Classe para análise qualitativa de redes complexas.
    """
    
    def __init__(self, G: nx.Graph, network_name: str, classification: dict, metrics: dict):
        """
        Inicializa o analisador qualitativo.
        
        Args:
            G: Grafo da rede
            network_name: Nome da rede
            classification: Resultado da classificação topológica
            metrics: Métricas calculadas
        """
        self.G = G
        self.network_name = network_name
        self.classification = classification
        self.metrics = metrics
        self.topology = classification['category']
        
        print("\n" + "="*80)
        print(f"📊 ANÁLISE QUALITATIVA: {network_name}")
        print("="*80)
        print(f"Topologia identificada: {self.topology}")
    
    # ==================== ANÁLISE DE ROBUSTEZ ====================
    
    def analyze_robustness(self) -> Dict:
        """
        Analisa robustez da rede contra falhas e ataques.
        """
        print("\n" + "─"*80)
        print("🛡️  ANÁLISE DE ROBUSTEZ")
        print("─"*80)
        
        N = self.G.number_of_nodes()
        M = self.G.number_of_edges()
        
        # Análise baseada na topologia
        results = {
            'topology': self.topology,
            'vulnerability_assessment': '',
            'failure_tolerance': '',
            'attack_tolerance': '',
            'critical_nodes': [],
            'recommendation': ''
        }
        
        if self.topology == 'Scale-Free':
            print("\n🎯 Rede Scale-Free detectada")
            print("\n✅ ROBUSTEZ A FALHAS ALEATÓRIAS:")
            print("   • ALTA - Maioria dos nós tem baixo grau")
            print("   • Falhas aleatórias raramente atingem hubs")
            print("   • Rede permanece conectada mesmo com perda de ~80% dos nós")
            
            print("\n⚠️  VULNERABILIDADE A ATAQUES DIRECIONADOS:")
            print("   • BAIXA - Remoção de poucos hubs fragmenta a rede")
            print("   • Ataque coordenado aos top 5-10% nós desconecta componentes")
            print("   • Hubs são pontos únicos de falha")
            
            results['failure_tolerance'] = 'ALTA'
            results['attack_tolerance'] = 'BAIXA'
            results['vulnerability_assessment'] = (
                "Robusto a falhas aleatórias mas vulnerável a ataques direcionados. "
                "Proteção dos hubs é crítica para manter conectividade."
            )
            results['recommendation'] = (
                "Implementar redundância nos hubs principais. "
                "Considerar backup de nós de alto grau."
            )
            
        elif self.topology == 'Small-World':
            print("\n🌐 Rede Small-World detectada")
            print("\n✅ ROBUSTEZ BALANCEADA:")
            print("   • Moderada a falhas aleatórias")
            print("   • Clustering local preserva conectividade")
            print("   • Atalhos permitem rotas alternativas")
            
            print("\n⚠️  VULNERABILIDADE MODERADA:")
            print("   • Nós ponte entre clusters são críticos")
            print("   • Perda de atalhos aumenta distâncias mas não fragmenta")
            
            results['failure_tolerance'] = 'MODERADA'
            results['attack_tolerance'] = 'MODERADA'
            results['vulnerability_assessment'] = (
                "Robustez balanceada. Estrutura local (clusters) proporciona resiliência, "
                "mas nós ponte são críticos para manter caminhos curtos."
            )
            results['recommendation'] = (
                "Monitorar nós com alta betweenness centrality. "
                "Garantir múltiplas rotas entre clusters."
            )
            
        else:  # Random
            print("\n🎲 Rede Aleatória detectada")
            print("\n✅ ROBUSTEZ HOMOGÊNEA:")
            print("   • Todos os nós têm importância similar")
            print("   • Degrada de forma previsível e linear")
            print("   • Sem pontos únicos de falha")
            
            print("\n⚠️  VULNERABILIDADE UNIFORME:")
            print("   • Qualquer conjunto de nós afeta proporcionalmente")
            print("   • Sem nós especialmente críticos ou robustos")
            
            results['failure_tolerance'] = 'MODERADA'
            results['attack_tolerance'] = 'MODERADA'
            results['vulnerability_assessment'] = (
                "Robustez homogênea. Não há nós especialmente críticos, "
                "mas também não há redundância estruturada."
            )
            results['recommendation'] = (
                "Monitorar densidade geral da rede. "
                "Falhas distribuídas têm impacto proporcional."
            )
        
        # Análise de densidade
        density = nx.density(self.G)
        print(f"\n📊 Densidade: {density:.4f}")
        if density > 0.1:
            print("   → Alta densidade aumenta robustez geral")
        elif density < 0.01:
            print("   → Baixa densidade reduz robustez")
        
        return results
    
    # ==================== ANÁLISE DE DIFUSÃO ====================
    
    def analyze_diffusion(self) -> Dict:
        """
        Analisa velocidade e facilidade de difusão de informação.
        """
        print("\n" + "─"*80)
        print("📡 ANÁLISE DE DIFUSÃO DE INFORMAÇÃO")
        print("─"*80)
        
        metrics = self.metrics['Real']
        avg_path = metrics['path_metrics']['avg_shortest_path']
        diameter = metrics['path_metrics']['diameter']
        clustering = metrics['clustering']['avg_clustering_coefficient']
        
        results = {
            'avg_path': avg_path,
            'diameter': diameter,
            'speed_assessment': '',
            'reach_assessment': '',
            'diffusion_pattern': ''
        }
        
        print(f"\n📏 Caminho médio: {avg_path:.2f}")
        print(f"📏 Diâmetro: {diameter}")
        print(f"🔗 Clustering: {clustering:.4f}")
        
        # Velocidade de difusão
        print("\n🚀 VELOCIDADE DE DIFUSÃO:")
        if avg_path < 3:
            print("   • MUITO RÁPIDA - Informação atinge toda rede em poucos saltos")
            results['speed_assessment'] = 'MUITO RÁPIDA'
        elif avg_path < 6:
            print("   • RÁPIDA - Difusão eficiente (propriedade Small World)")
            results['speed_assessment'] = 'RÁPIDA'
        else:
            print("   • MODERADA - Requer múltiplos saltos")
            results['speed_assessment'] = 'MODERADA'
        
        # Alcance
        print("\n🎯 ALCANCE GLOBAL:")
        if diameter < 10:
            print("   • ALTO - Qualquer nó alcança qualquer outro rapidamente")
            results['reach_assessment'] = 'ALTO'
        elif diameter < 20:
            print("   • MODERADO - Alcance possível mas requer mais tempo")
            results['reach_assessment'] = 'MODERADO'
        else:
            print("   • BAIXO - Rede fragmentada ou muito esparsa")
            results['reach_assessment'] = 'BAIXO'
        
        # Padrão de difusão baseado em topologia
        print("\n📊 PADRÃO DE DIFUSÃO:")
        if self.topology == 'Scale-Free':
            print("   • Difusão HIERÁRQUICA")
            print("   • Hubs agem como super-spreaders")
            print("   • Propagação rápida via hubs, depois para periferia")
            print("   • 📌 Epidemias se espalham facilmente (sem limiar epidêmico)")
            results['diffusion_pattern'] = 'HIERÁRQUICA via hubs'
            
        elif self.topology == 'Small-World':
            print("   • Difusão BALANCEADA")
            print("   • Clusters locais + atalhos globais")
            print("   • Propagação local rápida, saltos longos via atalhos")
            print("   • 📌 Difusão eficiente sem dependência de poucos nós")
            results['diffusion_pattern'] = 'BALANCEADA (local + atalhos)'
            
        else:  # Random
            print("   • Difusão HOMOGÊNEA")
            print("   • Propagação uniforme em todas as direções")
            print("   • Sem aceleração estrutural")
            print("   • 📌 Difusão previsível e linear")
            results['diffusion_pattern'] = 'HOMOGÊNEA'
        
        # Preservação de informação
        print("\n🛡️  PRESERVAÇÃO LOCAL:")
        if clustering > 0.3:
            print("   • ALTA - Clusters podem formar 'câmaras de eco'")
            print("   • Grupos locais preservam e reforçam informação")
            print("   • Informação circula internamente antes de se espalhar")
        else:
            print("   • BAIXA - Informação se espalha globalmente sem retenção local")
        
        return results
    
    # ==================== ANÁLISE DE NAVEGABILIDADE ====================
    
    def analyze_navigability(self) -> Dict:
        """
        Analisa facilidade de navegação e busca na rede.
        """
        print("\n" + "─"*80)
        print("🧭 ANÁLISE DE NAVEGABILIDADE")
        print("─"*80)
        
        metrics = self.metrics['Real']
        avg_path = metrics['path_metrics']['avg_shortest_path']
        clustering = metrics['clustering']['avg_clustering_coefficient']
        
        results = {
            'navigability_score': '',
            'search_efficiency': '',
            'routing_strategy': ''
        }
        
        print(f"\n📍 Métricas de navegação:")
        print(f"   • Caminho médio: {avg_path:.2f}")
        print(f"   • Clustering: {clustering:.4f}")
        
        # Avaliação de navegabilidade
        print("\n🗺️  FACILIDADE DE NAVEGAÇÃO:")
        
        if self.topology == 'Small-World':
            print("   • FÁCIL ⭐⭐⭐")
            print("   • Propriedade Small World otimiza navegação")
            print("   • Busca local + saltos longos ocasionais")
            print("   • Poucos passos para qualquer destino")
            results['navigability_score'] = 'FÁCIL'
            results['search_efficiency'] = 'ALTA'
            results['routing_strategy'] = (
                "Greedy routing eficiente. Começar busca local, "
                "usar atalhos quando disponíveis."
            )
            
        elif self.topology == 'Scale-Free':
            print("   • MODERADA ⭐⭐")
            print("   • Navegação via hubs é eficiente")
            print("   • Estratégia: alcançar hub próximo, depois destino")
            print("   • Dependência de conhecer localização dos hubs")
            results['navigability_score'] = 'MODERADA'
            results['search_efficiency'] = 'MODERADA'
            results['routing_strategy'] = (
                "Hub-based routing. Identificar e rotear via hubs principais. "
                "Requer conhecimento da topologia."
            )
            
        else:  # Random
            print("   • DIFÍCIL ⭐")
            print("   • Sem estrutura para otimizar busca")
            print("   • Navegação aleatória ou busca exaustiva")
            print("   • Eficiência similar a busca cega")
            results['navigability_score'] = 'DIFÍCIL'
            results['search_efficiency'] = 'BAIXA'
            results['routing_strategy'] = (
                "Flooding ou busca em largura. "
                "Sem otimização estrutural disponível."
            )
        
        # Estimativa de complexidade de busca
        N = self.G.number_of_nodes()
        print(f"\n📊 Complexidade de busca estimada:")
        print(f"   • Tamanho da rede: {N} nós")
        if self.topology == 'Small-World':
            print(f"   • Saltos necessários: O(log N) ≈ {np.log(N):.1f}")
            print("   • ✅ Escala logarítmica - muito eficiente")
        elif self.topology == 'Scale-Free':
            print(f"   • Saltos necessários: O(log log N) ≈ {np.log(np.log(N+1)):.1f}")
            print("   • ✅ Ultra-eficiente via hubs")
        else:
            print(f"   • Saltos necessários: O(√N) ≈ {np.sqrt(N):.1f}")
            print("   • ⚠️  Menos eficiente")
        
        return results
    
    # ==================== ANÁLISE COMPLETA ====================
    
    def full_qualitative_analysis(self) -> Dict:
        """
        Executa análise qualitativa completa.
        """
        print("\n" + "🔬"*40)
        print("ANÁLISE QUALITATIVA COMPLETA - FASE 4.1")
        print("🔬"*40)
        
        results = {
            'network_name': self.network_name,
            'topology': self.topology,
            'robustness': self.analyze_robustness(),
            'diffusion': self.analyze_diffusion(),
            'navigability': self.analyze_navigability()
        }
        
        print("\n" + "✅"*40)
        print("ANÁLISE QUALITATIVA FINALIZADA!")
        print("✅"*40)
        
        return results
    
    def generate_qualitative_report(self, results: Dict, output_dir: str = 'final_report'):
        """
        Gera relatório textual da análise qualitativa.
        """
        os.makedirs(output_dir, exist_ok=True)
        
        lines = []
        lines.append("="*80)
        lines.append("RELATÓRIO DE ANÁLISE QUALITATIVA")
        lines.append(f"Rede: {self.network_name}")
        lines.append("="*80)
        lines.append("")
        
        # Robustez
        lines.append("1. ANÁLISE DE ROBUSTEZ")
        lines.append("-"*80)
        rob = results['robustness']
        lines.append(f"Topologia: {rob['topology']}")
        lines.append(f"Tolerância a falhas: {rob['failure_tolerance']}")
        lines.append(f"Tolerância a ataques: {rob['attack_tolerance']}")
        lines.append(f"\nAvaliação: {rob['vulnerability_assessment']}")
        lines.append(f"Recomendação: {rob['recommendation']}")
        lines.append("")
        
        # Difusão
        lines.append("2. ANÁLISE DE DIFUSÃO")
        lines.append("-"*80)
        dif = results['diffusion']
        lines.append(f"Velocidade: {dif['speed_assessment']}")
        lines.append(f"Alcance: {dif['reach_assessment']}")
        lines.append(f"Padrão: {dif['diffusion_pattern']}")
        lines.append(f"Caminho médio: {dif['avg_path']:.2f}")
        lines.append(f"Diâmetro: {dif['diameter']}")
        lines.append("")
        
        # Navegabilidade
        lines.append("3. ANÁLISE DE NAVEGABILIDADE")
        lines.append("-"*80)
        nav = results['navigability']
        lines.append(f"Navegabilidade: {nav['navigability_score']}")
        lines.append(f"Eficiência de busca: {nav['search_efficiency']}")
        lines.append(f"Estratégia: {nav['routing_strategy']}")
        lines.append("")
        
        report_path = os.path.join(output_dir, 
                                   f'{self.network_name}_qualitative_analysis.txt')
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
        
        print(f"\n✅ Relatório qualitativo salvo: {report_path}")
        return report_path


def main():
    """Exemplo de uso."""
    from load_real_network import RealNetworkLoader
    from analyze_real_network import RealNetworkAnalyzer
    
    # Carregar rede
    loader = RealNetworkLoader()
    G, info = loader.load_karate_club()
    G, _ = loader.prepare_for_analysis(G)
    
    # Análise topológica
    analyzer = RealNetworkAnalyzer(G, 'Karate_Club')
    analyzer.generate_synthetic_twins()
    analyzer.compute_all_metrics()
    classification = analyzer.classify_topology()
    
    # Análise qualitativa
    qual_analyzer = QualitativeAnalyzer(G, 'Karate_Club', 
                                       classification, analyzer.metrics)
    results = qual_analyzer.full_qualitative_analysis()
    qual_analyzer.generate_qualitative_report(results)


if __name__ == "__main__":
    main()
