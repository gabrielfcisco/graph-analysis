#!/usr/bin/env python3
"""
Script para executar toda a FASE 3 do projeto.
- Carrega rede real
- Gera gêmeos sintéticos
- Classifica topologia
- Analisa centralidades
"""

from load_real_network import RealNetworkLoader
from analyze_real_network import RealNetworkAnalyzer


def run_phase3():
    """Executa toda a Fase 3 interativamente."""
    
    print("\n" + "🌟"*40)
    print("FASE 3 - ANÁLISE DE REDE REAL")
    print("🌟"*40)
    
    # Passo 3.1: Carregar rede real
    print("\n📥 PASSO 3.1: Carregando rede real...")
    loader = RealNetworkLoader()
    result = loader.load_interactive()
    
    if not result:
        print("\n❌ Nenhuma rede carregada. Abortando.")
        return None
    
    G, network_id, info = result
    
    print(f"\n✅ Rede '{network_id}' carregada com sucesso!")
    print(f"   Nós: {info.get('final_nodes', G.number_of_nodes())}")
    print(f"   Arestas: {info.get('final_edges', G.number_of_edges())}")
    
    # Passos 3.2, 3.3, 3.4: Análise completa
    print("\n🔬 Iniciando análise completa...")
    analyzer = RealNetworkAnalyzer(G, network_id)
    results = analyzer.full_analysis(generate_twins=True)
    
    # Resumo final
    print("\n" + "="*80)
    print("📊 RESUMO DOS RESULTADOS - FASE 3")
    print("="*80)
    
    print(f"\n🌍 Rede analisada: {network_id}")
    print(f"   Nós: {analyzer.N}")
    print(f"   Arestas: {analyzer.M}")
    
    print(f"\n🔬 Classificação: {results['classification']['category'].upper()}")
    
    print(f"\n⭐ Top 3 vértices mais importantes:")
    for i, (node, score) in enumerate(results['centralities']['combined'][:3], 1):
        print(f"   {i}. Nó {node} (Score combinado: {score:.4f})")
    
    print(f"\n📁 Todos os arquivos salvos em: {analyzer.output_dir}/")
    print(f"   • {network_id}_degree_distribution.png")
    print(f"   • {network_id}_report.txt")
    
    print("\n✅ FASE 3 COMPLETA!")
    
    return analyzer, results


if __name__ == "__main__":
    run_phase3()
