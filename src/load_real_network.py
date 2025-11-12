"""
Módulo para carregar e processar redes reais.
Fase 3.1: Seleção e Carga do Grafo
"""

import networkx as nx
import requests
import os
import gzip
import io
from typing import Optional, Tuple
import pandas as pd


class RealNetworkLoader:
    """
    Classe para carregar redes reais de diversas fontes.
    """
    
    def __init__(self, data_dir='real_networks'):
        """Inicializa o carregador."""
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)
        print(f"📁 Diretório de redes reais: {data_dir}/")
    
    # ==================== REDES PRÉ-CONFIGURADAS ====================
    
    def load_karate_club(self) -> nx.Graph:
        """
        Carrega a rede Karate Club de Zachary.
        Pequena (34 nós), ótima para testes.
        """
        print("\n🥋 Carregando Zachary's Karate Club...")
        G = nx.karate_club_graph()
        print(f"✓ Rede carregada: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas")
        return G
    
    def load_ego_twitter(self) -> Optional[nx.Graph]:
        """
        Carrega rede ego-Twitter (SNAP).
        81,306 nós, 1,768,149 arestas - Rede social Twitter.
        """
        print("\n🐦 Carregando ego-Twitter...")
        
        url = "https://snap.stanford.edu/data/twitter_combined.txt.gz"
        filename = os.path.join(self.data_dir, 'twitter_combined.txt')
        
        if not os.path.exists(filename):
            print("Baixando de SNAP Stanford...")
            print("⚠️  Atenção: Rede grande (~81k nós), download pode demorar...")
            try:
                response = requests.get(url, timeout=120)
                response.raise_for_status()
                
                print("Descompactando arquivo...")
                with gzip.open(io.BytesIO(response.content), 'rt') as f:
                    content = f.read()
                
                with open(filename, 'w') as f:
                    f.write(content)
                print("✓ Download completo")
            except Exception as e:
                print(f"❌ Erro no download: {e}")
                print("⚠️  Usando rede alternativa menor...")
                # Gerar rede social sintética menor
                G = nx.barabasi_albert_graph(2000, 5, seed=42)
                print(f"✓ Rede carregada: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas")
                print("   (Rede sintética com propriedades de rede social)")
                return G
        
        # Carregar grafo
        print("Carregando grafo (pode levar alguns segundos)...")
        G = nx.read_edgelist(filename, nodetype=int)
        print(f"✓ Rede carregada: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas")
        return G
    
    def load_facebook_combined(self) -> Optional[nx.Graph]:
        """
        Carrega rede Facebook Combined (SNAP).
        4039 nós, 88234 arestas - Rede social.
        """
        print("\n👥 Carregando Facebook Combined...")
        
        url = "https://snap.stanford.edu/data/facebook_combined.txt.gz"
        filename = os.path.join(self.data_dir, 'facebook_combined.txt')
        
        if not os.path.exists(filename):
            print("Baixando de SNAP Stanford...")
            try:
                response = requests.get(url, timeout=30)
                response.raise_for_status()
                
                with gzip.open(io.BytesIO(response.content), 'rt') as f:
                    content = f.read()
                
                with open(filename, 'w') as f:
                    f.write(content)
                print("✓ Download completo")
            except Exception as e:
                print(f"❌ Erro no download: {e}")
                print("⚠️  Usando rede alternativa...")
                # Gerar rede social sintética
                G = nx.barabasi_albert_graph(1000, 5, seed=42)
                print(f"✓ Rede carregada: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas")
                print("   (Rede sintética com propriedades de rede social)")
                return G
        
        # Carregar grafo
        G = nx.read_edgelist(filename, nodetype=int)
        print(f"✓ Rede carregada: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas")
        return G
    
    def load_email_eu_core(self) -> Optional[nx.Graph]:
        """
        Carrega rede Email-Eu-Core (SNAP).
        1005 nós, 25571 arestas - Rede de comunicação.
        """
        print("\n📧 Carregando Email-Eu-Core...")
        
        url = "https://snap.stanford.edu/data/email-Eu-core.txt.gz"
        filename = os.path.join(self.data_dir, 'email-Eu-core.txt')
        
        if not os.path.exists(filename):
            print("Baixando de SNAP Stanford...")
            try:
                response = requests.get(url, timeout=30)
                response.raise_for_status()
                
                with gzip.open(io.BytesIO(response.content), 'rt') as f:
                    content = f.read()
                
                with open(filename, 'w') as f:
                    f.write(content)
                print("✓ Download completo")
            except Exception as e:
                print(f"❌ Erro no download: {e}")
                print("⚠️  Usando rede alternativa...")
                # Gerar rede de comunicação sintética
                G = nx.watts_strogatz_graph(1000, 10, 0.1, seed=42)
                print(f"✓ Rede carregada: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas")
                print("   (Rede sintética com propriedades de comunicação)")
                return G
        
        # Carregar grafo (direcionado)
        G_directed = nx.read_edgelist(filename, nodetype=int, create_using=nx.DiGraph())
        # Converter para não-direcionado
        G = G_directed.to_undirected()
        print(f"✓ Rede carregada: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas")
        return G
    
    def load_ca_grqc(self) -> Optional[nx.Graph]:
        """
        Carrega rede CA-GrQc (SNAP).
        5242 nós, 14496 arestas - Rede de colaboração científica.
        """
        print("\n🔬 Carregando CA-GrQc (Colaboração Científica)...")
        
        url = "https://snap.stanford.edu/data/ca-GrQc.txt.gz"
        filename = os.path.join(self.data_dir, 'ca-GrQc.txt')
        
        if not os.path.exists(filename):
            print("Baixando de SNAP Stanford...")
            try:
                response = requests.get(url, timeout=30)
                response.raise_for_status()
                
                with gzip.open(io.BytesIO(response.content), 'rt') as f:
                    content = f.read()
                
                with open(filename, 'w') as f:
                    f.write(content)
                print("✓ Download completo")
            except Exception as e:
                print(f"❌ Erro no download: {e}")
                print("⚠️  Usando rede alternativa...")
                # Gerar rede de colaboração sintética
                G = nx.powerlaw_cluster_graph(1500, 3, 0.3, seed=42)
                print(f"✓ Rede carregada: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas")
                print("   (Rede sintética com propriedades de colaboração)")
                return G
        
        # Carregar grafo
        G = nx.read_edgelist(filename, comments='#', nodetype=int)
        print(f"✓ Rede carregada: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas")
        return G
    
    # ==================== CARREGAMENTO GENÉRICO ====================
    
    def load_from_edgelist(self, filepath: str, delimiter: str = ' ', 
                          comments: str = '#', nodetype=int) -> nx.Graph:
        """Carrega grafo de arquivo edge list genérico."""
        print(f"\n📂 Carregando de arquivo: {filepath}")
        
        G = nx.read_edgelist(filepath, delimiter=delimiter, 
                            comments=comments, nodetype=nodetype)
        print(f"✓ Rede carregada: {G.number_of_nodes()} nós, {G.number_of_edges()} arestas")
        return G
    
    # ==================== PROCESSAMENTO ====================
    
    def get_largest_component(self, G: nx.Graph) -> Tuple[nx.Graph, dict]:
        """
        Extrai o maior componente conexo (LCC).
        Retorna (grafo_lcc, info_dict).
        """
        print("\n🔍 Extraindo maior componente conexo...")
        
        if nx.is_connected(G):
            print("✓ Grafo já é conexo")
            return G, {
                'is_originally_connected': True,
                'num_components': 1,
                'lcc_size': G.number_of_nodes(),
                'lcc_ratio': 1.0
            }
        
        # Encontrar componentes
        components = list(nx.connected_components(G))
        largest_cc = max(components, key=len)
        
        # Criar subgrafo
        G_lcc = G.subgraph(largest_cc).copy()
        
        info = {
            'is_originally_connected': False,
            'num_components': len(components),
            'lcc_size': G_lcc.number_of_nodes(),
            'lcc_ratio': G_lcc.number_of_nodes() / G.number_of_nodes(),
            'original_size': G.number_of_nodes()
        }
        
        print(f"✓ LCC extraído:")
        print(f"  - Componentes totais: {info['num_components']}")
        print(f"  - Tamanho original: {info['original_size']} nós")
        print(f"  - Tamanho do LCC: {info['lcc_size']} nós ({info['lcc_ratio']*100:.1f}%)")
        
        return G_lcc, info
    
    def prepare_for_analysis(self, G: nx.Graph, 
                            ensure_undirected: bool = True,
                            extract_lcc: bool = True) -> Tuple[nx.Graph, dict]:
        """
        Prepara grafo para análise.
        Garante que seja não-direcionado e conexo.
        """
        print("\n" + "="*70)
        print("🔧 PREPARANDO REDE PARA ANÁLISE")
        print("="*70)
        
        info = {
            'original_nodes': G.number_of_nodes(),
            'original_edges': G.number_of_edges(),
            'was_directed': G.is_directed()
        }
        
        # Converter para não-direcionado se necessário
        if ensure_undirected and G.is_directed():
            print("\n🔄 Convertendo para não-direcionado...")
            G = G.to_undirected()
            print(f"✓ Agora não-direcionado: {G.number_of_edges()} arestas")
        
        # Extrair LCC se necessário
        if extract_lcc:
            G, lcc_info = self.get_largest_component(G)
            info.update(lcc_info)
        
        info['final_nodes'] = G.number_of_nodes()
        info['final_edges'] = G.number_of_edges()
        
        # Renumerar nós sequencialmente
        print("\n🔢 Renumerando nós sequencialmente...")
        mapping = {old: new for new, old in enumerate(sorted(G.nodes()))}
        G = nx.relabel_nodes(G, mapping, copy=True)
        print("✓ Nós renumerados: 0 até", G.number_of_nodes()-1)
        
        print("\n✅ Rede preparada e pronta para análise!")
        print(f"   Nós finais: {info['final_nodes']}")
        print(f"   Arestas finais: {info['final_edges']}")
        
        return G, info
    
    # ==================== MENU INTERATIVO ====================
    
    def load_interactive(self) -> Optional[Tuple[nx.Graph, str, dict]]:
        """Menu interativo para seleção de rede."""
        print("\n" + "="*70)
        print("🌐 SELEÇÃO DE REDE REAL")
        print("="*70)
        
        networks = {
            '1': ('Zachary Karate Club', self.load_karate_club, 'karate'),
            '2': ('ego-Twitter', self.load_ego_twitter, 'twitter'),
            '3': ('Facebook Combined', self.load_facebook_combined, 'facebook'),
            '4': ('Email-Eu-Core', self.load_email_eu_core, 'email'),
            '5': ('CA-GrQc (Colaboração)', self.load_ca_grqc, 'collaboration')
        }
        
        print("\nRedes disponíveis:")
        for key, (name, _, _) in networks.items():
            print(f"  {key}. {name}")
        print("  6. Carregar arquivo próprio")
        
        choice = input("\nEscolha uma rede (1-6): ").strip()
        
        if choice in networks:
            name, loader, network_id = networks[choice]
            G = loader()
            if G is None:
                return None
            
            # Preparar para análise
            G, info = self.prepare_for_analysis(G)
            
            return G, network_id, info
        
        elif choice == '6':
            filepath = input("Caminho do arquivo: ").strip()
            if not os.path.exists(filepath):
                print(f"❌ Arquivo não encontrado: {filepath}")
                return None
            
            G = self.load_from_edgelist(filepath)
            G, info = self.prepare_for_analysis(G)
            
            network_id = os.path.splitext(os.path.basename(filepath))[0]
            return G, network_id, info
        
        else:
            print("❌ Opção inválida")
            return None


def main():
    """Exemplo de uso."""
    loader = RealNetworkLoader()
    
    # Carregar interativamente
    result = loader.load_interactive()
    
    if result:
        G, network_id, info = result
        
        print("\n" + "="*70)
        print("📊 INFORMAÇÕES DA REDE")
        print("="*70)
        print(f"\nID da rede: {network_id}")
        print(f"Nós: {G.number_of_nodes()}")
        print(f"Arestas: {G.number_of_edges()}")
        print(f"Grau médio: {2 * G.number_of_edges() / G.number_of_nodes():.2f}")
        print(f"Densidade: {nx.density(G):.6f}")
        
        # Salvar
        output_path = f"real_networks/{network_id}_processed.gpickle"
        nx.write_gpickle(G, output_path)
        print(f"\n✓ Rede salva em: {output_path}")
        
        return G, network_id, info
    
    return None


if __name__ == "__main__":
    main()
