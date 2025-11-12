#!/usr/bin/env python3
"""
Script completo para executar análise com qualitativa própria.
Combina Fase 3 + Fase 4 com análise qualitativa detalhada.
"""

from load_real_network import RealNetworkLoader
from analyze_real_network import RealNetworkAnalyzer
from qualitative_analysis import QualitativeAnalyzer
from final_report_generator import FinalReportGenerator


def full_analysis_with_qualitative(network_choice: int = 1):
    """
    Executa análise completa incluindo qualitativa própria.
    
    Args:
        network_choice: Número da rede (1=Karate, 2=Twitter, etc.)
    """
    
    print("\n" + "🌟"*40)
    print("ANÁLISE COMPLETA: FASE 3 + FASE 4 COM QUALITATIVA")
    print("🌟"*40)
    
    # ==================== FASE 3 ====================
    
    print("\n" + "="*80)
    print("PARTE 1: ANÁLISE TOPOLÓGICA (FASE 3)")
    print("="*80)
    
    # Carregar rede
    loader = RealNetworkLoader()
    
    if network_choice == 1:
        print("\n📥 Carregando Karate Club...")
        G = loader.load_karate_club()
        network_name = 'Karate_Club'
    elif network_choice == 2:
        print("\n📥 Carregando ego-Twitter...")
        G = loader.load_ego_twitter()
        network_name = 'ego_Twitter'
    elif network_choice == 3:
        print("\n📥 Carregando Facebook...")
        G = loader.load_facebook_combined()
        network_name = 'Facebook'
    elif network_choice == 4:
        print("\n📥 Carregando Email-Eu-Core...")
        G = loader.load_email_eu_core()
        network_name = 'Email'
    else:
        print("\n📥 Carregando CA-GrQc...")
        G = loader.load_ca_grqc()
        network_name = 'Collaboration'
    
    if not G:
        print("❌ Erro ao carregar rede")
        return None
    
    # Preparar rede
    G, prep_info = loader.prepare_for_analysis(G)
    
    # Análise topológica
    print("\n🔬 Executando análise topológica...")
    analyzer = RealNetworkAnalyzer(G, network_name)
    results = analyzer.full_analysis(generate_twins=True)
    
    print("\n✅ Fase 3 completa!")
    
    # ==================== FASE 4.1 ====================
    
    print("\n" + "="*80)
    print("PARTE 2: ANÁLISE QUALITATIVA (FASE 4.1)")
    print("="*80)
    
    qual_analyzer = QualitativeAnalyzer(
        G, 
        network_name, 
        results['classification'],
        analyzer.metrics
    )
    
    qual_results = qual_analyzer.full_qualitative_analysis()
    qual_report_path = qual_analyzer.generate_qualitative_report(qual_results)
    
    print("\n✅ Análise qualitativa completa!")
    
    # ==================== FASE 4.2-4.4 ====================
    
    print("\n" + "="*80)
    print("PARTE 3: RELATÓRIO FINAL (FASE 4.2-4.4)")
    print("="*80)
    
    generator = FinalReportGenerator()
    final_results = generator.generate_complete_report(
        network_name,
        results['classification'],
        results['centralities'],
        qual_results
    )
    
    # ==================== RESUMO ====================
    
    print("\n" + "="*80)
    print("🎉 ANÁLISE COMPLETA FINALIZADA!")
    print("="*80)
    
    print(f"\n📊 Rede analisada: {network_name}")
    print(f"   Nós: {analyzer.N}")
    print(f"   Arestas: {analyzer.M}")
    
    print(f"\n🔬 Classificação: {results['classification']['category'].upper()}")
    
    print(f"\n⭐ Top 3 vértices:")
    for i, (node, score) in enumerate(results['centralities']['combined'][:3], 1):
        print(f"   {i}. Nó {node} (Score: {score:.4f})")
    
    print(f"\n📈 Robustez: {qual_results['robustness']['failure_tolerance']}")
    print(f"📡 Difusão: {qual_results['diffusion']['speed_assessment']}")
    print(f"🧭 Navegabilidade: {qual_results['navigability']['navigability_score']}")
    
    print("\n📁 Arquivos gerados:")
    print(f"   • real_network_analysis/{network_name}_*.png")
    print(f"   • real_network_analysis/{network_name}_report.txt")
    print(f"   • final_report/{network_name}_qualitative_analysis.txt")
    print(f"   • final_report/relatorio_final.txt")
    print(f"   • final_report/all_plots.pdf")
    print(f"   • final_report/executive_summary.md")
    
    print("\n✅ Todos os arquivos salvos!")
    
    return {
        'network': network_name,
        'topological': results,
        'qualitative': qual_results,
        'final_report': final_results
    }


def main():
    """Menu interativo."""
    
    print("\n" + "="*80)
    print("🌐 ANÁLISE COMPLETA DE REDE REAL")
    print("="*80)
    
    print("\nEscolha uma rede:")
    print("  1. Karate Club (34 nós) - Rápido, recomendado")
    print("  2. ego-Twitter (81k nós) - Muito lento (~30-60 min)")
    print("  3. Facebook (4k nós) - Moderado (~10 min)")
    print("  4. Email-Eu-Core (1k nós) - Rápido (~2 min)")
    print("  5. CA-GrQc (5k nós) - Moderado (~10 min)")
    
    try:
        choice = int(input("\nEscolha (1-5): "))
        if choice < 1 or choice > 5:
            print("❌ Escolha inválida")
            return
    except:
        print("❌ Entrada inválida")
        return
    
    # Executar análise
    results = full_analysis_with_qualitative(choice)
    
    if results:
        print("\n" + "🎉"*40)
        print("ANÁLISE FINALIZADA COM SUCESSO!")
        print("🎉"*40)
        print("\n📖 Leia o relatório final em:")
        print("   final_report/relatorio_final.txt")


if __name__ == "__main__":
    main()
