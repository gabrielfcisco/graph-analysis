#!/usr/bin/env python3
"""
Script de teste rápido - Gera dataset pequeno para validação.
Use este script para testar o sistema sem esperar 30 minutos.
"""

from generate_synthetic_datasets import SyntheticDatasetGenerator
from analyze_datasets import DatasetAnalyzer
import os


def quick_test():
    """Executa teste rápido com dataset reduzido."""
    
    print("="*70)
    print("🧪 TESTE RÁPIDO - Dataset Reduzido")
    print("="*70)
    print("\nConfigurações:")
    print("  - Tamanhos: [100, 200]")
    print("  - 3 instâncias por configuração")
    print("  - Total estimado: ~27 grafos")
    print("  - Tempo estimado: 2-5 minutos")
    print("="*70)
    
    input("\nPressione Enter para continuar...")
    
    # Criar gerador com configurações reduzidas
    generator = SyntheticDatasetGenerator(
        output_dir='synthetic_datasets_test',
        n_instances=3
    )
    
    print("\n📊 Gerando datasets de teste...\n")
    
    # Parâmetros reduzidos
    ER_SIZES = [100, 200]
    ER_PROBS = [0.01, 0.02]
    
    BA_SIZES = [100, 200]
    BA_M_VALUES = [2, 3]
    
    WS_SIZES = [100, 200]
    WS_K_VALUES = [4, 6]
    WS_PROBS = [0.01, 0.1]
    
    # Gerar datasets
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
    df = generator.save_results('test_dataset')
    
    # Mostrar informações
    generator.print_dataset_info()
    
    print("\n" + "="*70)
    print("✅ Dataset de teste gerado com sucesso!")
    print("="*70)
    
    # Perguntar se quer analisar
    print("\n🔍 Deseja executar análise do dataset de teste?")
    response = input("(s/n): ").lower()
    
    if response == 's':
        print("\n📈 Executando análise...\n")
        
        # Criar diretório de análise de teste
        test_output_dir = 'analysis_results_test'
        os.makedirs(test_output_dir, exist_ok=True)
        
        # Criar analisador personalizado
        analyzer = DatasetAnalyzer('synthetic_datasets_test/test_dataset.csv')
        analyzer.output_dir = test_output_dir
        
        # Executar análises
        analyzer.analyze_all()
        
        print("\n✅ Análise de teste concluída!")
        print(f"Resultados em: {test_output_dir}/")
    
    print("\n" + "🎉"*35)
    print("TESTE RÁPIDO CONCLUÍDO!")
    print("🎉"*35)
    
    print("\n💡 Para executar o dataset completo:")
    print("   python run_pipeline.py")
    print("   ou")
    print("   python generate_synthetic_datasets.py")


if __name__ == "__main__":
    try:
        quick_test()
    except KeyboardInterrupt:
        print("\n\n⚠️  Teste interrompido pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro durante o teste: {e}")
        import traceback
        traceback.print_exc()
