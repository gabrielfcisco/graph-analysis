#!/usr/bin/env python3
"""
Script de execução rápida para geração e análise completa de datasets sintéticos.
Execute este script para rodar todo o pipeline de uma vez.
"""

import sys
import os
from datetime import datetime


def print_header(title):
    """Imprime cabeçalho formatado."""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")


def check_dependencies():
    """Verifica se todas as dependências estão instaladas."""
    print_header("VERIFICANDO DEPENDÊNCIAS")
    
    required = ['networkx', 'pandas', 'numpy', 'matplotlib', 'seaborn', 'scipy', 'tqdm']
    missing = []
    
    for package in required:
        try:
            __import__(package)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} - NÃO INSTALADO")
            missing.append(package)
    
    if missing:
        print(f"\n❌ Dependências faltando: {', '.join(missing)}")
        print("\nPara instalar, execute:")
        print("  pip install -r requirements.txt")
        return False
    
    print("\n✅ Todas as dependências instaladas!")
    return True


def run_generation():
    """Executa a geração de datasets."""
    print_header("FASE 1: GERAÇÃO DE DATASETS SINTÉTICOS")
    print("Isso pode levar de 15-30 minutos dependendo do hardware...")
    print("Configuração: 540 grafos (90 ER + 90 BA + 360 WS)")
    
    response = input("\nDeseja continuar? (s/n): ").lower()
    if response != 's':
        print("Geração cancelada.")
        return False
    
    print("\n🚀 Iniciando geração...\n")
    
    try:
        from generate_synthetic_datasets import main as gen_main
        df = gen_main()
        print("\n✅ Geração concluída com sucesso!")
        return True
    except Exception as e:
        print(f"\n❌ Erro durante a geração: {e}")
        import traceback
        traceback.print_exc()
        return False


def run_analysis():
    """Executa a análise dos datasets."""
    print_header("FASE 2: ANÁLISE E VISUALIZAÇÃO")
    
    # Verificar se dataset existe
    if not os.path.exists('synthetic_datasets/synthetic_graphs_dataset.csv'):
        print("❌ Dataset não encontrado!")
        print("Execute a geração primeiro ou verifique o caminho.")
        return False
    
    print("Gerando gráficos e relatórios estatísticos...")
    
    try:
        from analyze_datasets import main as analyze_main
        analyze_main()
        print("\n✅ Análise concluída com sucesso!")
        return True
    except Exception as e:
        print(f"\n❌ Erro durante a análise: {e}")
        import traceback
        traceback.print_exc()
        return False


def run_hypothesis_validation():
    """Executa validação detalhada das hipóteses."""
    print_header("FASE 2.3: VALIDAÇÃO DE HIPÓTESES")
    
    # Verificar se dataset existe
    if not os.path.exists('synthetic_datasets/synthetic_graphs_dataset.csv'):
        print("❌ Dataset não encontrado!")
        print("Execute a geração primeiro ou verifique o caminho.")
        return False
    
    print("Validando as 3 hipóteses com análises estatísticas...")
    
    try:
        from validate_hypotheses import main as validate_main
        validate_main()
        print("\n✅ Validação de hipóteses concluída!")
        return True
    except Exception as e:
        print(f"\n❌ Erro durante a validação: {e}")
        import traceback
        traceback.print_exc()
        return False


def show_results():
    """Mostra resumo dos resultados gerados."""
    print_header("RESULTADOS GERADOS")
    
    print("📁 Datasets:")
    dataset_dir = 'synthetic_datasets'
    if os.path.exists(dataset_dir):
        for file in os.listdir(dataset_dir):
            filepath = os.path.join(dataset_dir, file)
            size_mb = os.path.getsize(filepath) / (1024 * 1024)
            print(f"  ✓ {file} ({size_mb:.2f} MB)")
    else:
        print("  (Nenhum dataset encontrado)")
    
    print("\n📊 Análises:")
    analysis_dir = 'analysis_results'
    if os.path.exists(analysis_dir):
        for file in os.listdir(analysis_dir):
            print(f"  ✓ {file}")
    else:
        print("  (Nenhuma análise encontrada)")


def quick_stats():
    """Mostra estatísticas rápidas do dataset."""
    print_header("ESTATÍSTICAS RÁPIDAS")
    
    try:
        import pandas as pd
        df = pd.read_csv('synthetic_datasets/synthetic_graphs_dataset.csv')
        
        print(f"Total de grafos: {len(df)}")
        print(f"\nDistribuição por modelo:")
        print(df['model'].value_counts().to_string())
        
        print(f"\n\nMétricas médias por modelo:")
        summary = df.groupby('model')[['avg_degree', 'avg_clustering', 
                                       'avg_shortest_path', 'assortativity']].mean()
        print(summary.to_string())
        
    except Exception as e:
        print(f"Não foi possível carregar estatísticas: {e}")


def main():
    """Função principal do pipeline."""
    print("\n" + "🎯"*40)
    print(" "*20 + "PIPELINE COMPLETO")
    print(" "*15 + "Análise de Redes Complexas")
    print("🎯"*40)
    
    print(f"\nData/Hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Verificar dependências
    if not check_dependencies():
        sys.exit(1)
    
    # Menu de opções
    print_header("OPÇÕES DE EXECUÇÃO")
    print("1. Executar tudo (Gerar + Analisar + Validar Hipóteses)")
    print("2. Apenas gerar datasets")
    print("3. Apenas analisar datasets existentes")
    print("4. Apenas validar hipóteses (Passo 2.3)")
    print("5. Mostrar estatísticas rápidas")
    print("6. Sair")
    
    choice = input("\nEscolha uma opção (1-6): ").strip()
    
    if choice == '1':
        # Executar tudo
        start_time = datetime.now()
        
        if run_generation():
            if run_analysis():
                if run_hypothesis_validation():
                    show_results()
                    quick_stats()
                    
                    end_time = datetime.now()
                    duration = (end_time - start_time).total_seconds()
                    print(f"\n⏱️  Tempo total: {duration:.2f} segundos ({duration/60:.2f} minutos)")
                    print("\n✅ Pipeline completo executado com sucesso!")
                else:
                    print("\n⚠️  Geração e análise OK, mas validação de hipóteses falhou.")
            else:
                print("\n⚠️  Geração OK, mas análise falhou.")
        else:
            print("\n❌ Pipeline interrompido na geração.")
    
    elif choice == '2':
        # Apenas gerar
        if run_generation():
            show_results()
            print("\n✅ Geração concluída! Execute opção 3 para analisar.")
    
    elif choice == '3':
        # Apenas analisar
        if run_analysis():
            show_results()
            quick_stats()
    
    elif choice == '4':
        # Apenas validar hipóteses
        if run_hypothesis_validation():
            show_results()
    
    elif choice == '5':
        # Estatísticas
        quick_stats()
    
    elif choice == '6':
        print("\n👋 Até logo!")
        sys.exit(0)
    
    else:
        print("\n❌ Opção inválida!")
        sys.exit(1)
    
    print("\n" + "🎉"*40)
    print(" "*25 + "CONCLUÍDO!")
    print("🎉"*40 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrompido pelo usuário (Ctrl+C)")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Erro inesperado: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
