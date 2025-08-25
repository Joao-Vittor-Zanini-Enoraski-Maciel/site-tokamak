"""
Ponto de entrada principal do projeto TokamakSimProject (Versão Atualizada).

Este script integra todos os módulos de análise para executar um pipeline completo:
1. Carregamento e pré-processamento de dados
2. Análise estatística
3. Detecção de instabilidades
4. Visualização de resultados
5. Geração de alertas

Módulos integrados:
- analise_plasma: Análise básica dos dados do plasma
- gerar_graficos: Visualização dos resultados (atualizado)
- alertas_instabilidade: Detecção e reporte de anomalias
"""

import pandas as pd
import os
import numpy as np
from typing import Dict, Any, List
from datetime import datetime

# Configurações globais
PASTA_GRAFICOS = "graficos"
PASTA_RESULTADOS = "resultados"

def carregar_modulos():
    """Carrega os módulos necessários com tratamento de erros."""
    try:
        from analise_plasma import (
            carregar_dados,
            estatisticas_basicas,
            calcular_gradientes,
            detectar_instabilidades,
            resumir_instabilidades,
            TEMPERATURA_MINIMA_ESTAVEL,
            TEMPERATURA_MAXIMA_ESTAVEL
        )
        from gerar_graficos import gerar_todos_graficos
        from alertas_instabilidade import (
            gerar_alertas,
            salvar_alertas,
            exibir_resumo_alertas
        )
        return (carregar_dados, estatisticas_basicas, calcular_gradientes,
                detectar_instabilidades, resumir_instabilidades,
                gerar_todos_graficos, gerar_alertas,
                salvar_alertas, exibir_resumo_alertas)
    except ImportError as e:
        print(f"\nErro ao carregar módulos: {str(e)}")
        print("Verifique se todos os arquivos necessários estão no diretório:")
        print(os.listdir())
        raise

def criar_diretorios_necessarios() -> None:
    """Cria os diretórios necessários para saída de dados."""
    for diretorio in [PASTA_GRAFICOS, PASTA_RESULTADOS]:
        if not os.path.exists(diretorio):
            os.makedirs(diretorio)
            print(f"Diretório criado: {diretorio}")

def exibir_estatisticas(estatisticas: Dict[str, Dict[str, float]]) -> None:
    """Exibe estatísticas formatadas na saída padrão."""
    print("\n=== ESTATÍSTICAS BÁSICAS ===")
    for variavel, dados in estatisticas.items():
        print(f"\nVariável: {variavel.upper()}")
        print("-" * 30)
        for stat, valor in dados.items():
            print(f"{stat.replace('_', ' ').title():<15}: {valor:.4e}")

def exibir_resumo_instabilidades(resumo: Dict[str, Any]) -> None:
    """Exibe o resumo de instabilidades de forma detalhada."""
    print("\n=== RESUMO DE INSTABILIDADES ===")
    print(f"Total de instabilidades: {resumo['total_instabilidades']}")
    
    if resumo['total_instabilidades'] > 0:
        print("\nDetalhes por tipo:")
        for tipo, dados in resumo['tipos'].items():
            print(f"\n• {tipo.replace('_', ' ').title()}:")
            print(f"  - Ocorrências: {dados['contagem']}")
            print(f"  - Temperatura média: {dados['temperatura_media']:.2e} K")
            print(f"  - Duração total: {dados['duracao_total']:.4f} s")
            print(f"  - Primeira ocorrência: {dados['primeira_ocorrencia']:.4f} s")
            print(f"  - Última ocorrência: {dados['ultima_ocorrencia']:.4f} s")

def verificar_dados(df: pd.DataFrame) -> None:
    """Realiza verificações básicas nos dados carregados."""
    colunas_necessarias = {'tempo', 'temperatura', 'densidade', 'pressao', 'energia'}
    if not colunas_necessarias.issubset(df.columns):
        missing = colunas_necessarias - set(df.columns)
        raise ValueError(f"Colunas necessárias não encontradas: {missing}")
    
    if df.isnull().values.any():
        raise ValueError("Dados contêm valores nulos/NaN")
    
    if len(df) == 0:
        raise ValueError("DataFrame está vazio")

def executar_analise_completa(arquivo_csv: str = "dados_simulacao.csv") -> None:
    """Executa o pipeline completo de análise."""
    print(f"\nDiretório atual: {os.getcwd()}")
    print(f"Arquivos no diretório: {os.listdir()}")
    
    # Carregar funções dos módulos
    (carregar_dados, estatisticas_basicas, calcular_gradientes,
     detectar_instabilidades, resumir_instabilidades,
     gerar_todos_graficos, gerar_alertas,
     salvar_alertas, exibir_resumo_alertas) = carregar_modulos()
    
    # 1. Configuração inicial
    print("\n[1/5] Configurando ambiente...")
    criar_diretorios_necessarios()
    
    # 2. Carregamento e verificação de dados
    print("\n[2/5] Carregando e verificando dados...")
    df = carregar_dados(arquivo_csv)
    verificar_dados(df)
    print(f"Dados carregados: {len(df)} registros (de {df['tempo'].min():.2f}s a {df['tempo'].max():.2f}s)")
    
    # 3. Análise estatística
    print("\n[3/5] Realizando análise estatística...")
    stats = estatisticas_basicas(df)
    exibir_estatisticas(stats)
    
    # 4. Cálculos avançados
    print("\n[4/5] Calculando gradientes e detectando instabilidades...")
    df_grad = calcular_gradientes(df)
    instabilidades = detectar_instabilidades(df)
    resumo = resumir_instabilidades(df)
    exibir_resumo_instabilidades(resumo)
    
    # 5. Geração de gráficos (usando a nova função unificada)
    print("\n[5/5] Gerando visualizações...")
    gerar_todos_graficos(df)
    
    # 6. Geração de alertas
    print("\n[6/6] Gerando alertas...")
    alertas = gerar_alertas(df)
    exibir_resumo_alertas(alertas)
    salvar_alertas(alertas, f"{PASTA_RESULTADOS}/alertas.csv")
    
    print("\n Análise concluída com sucesso!")

def main():
    """Função principal com tratamento robusto de erros."""
    try:
        print("="*50)
        print("TokamakSimProject - Análise de Dados de Plasma")
        print("="*50)
        
        executar_analise_completa()
        
    except FileNotFoundError:
        print("\n Erro: Arquivo 'dados_simulacao.csv' não encontrado no diretório atual.")
        print(f"Diretório atual: {os.getcwd()}")
        print(f"Arquivos disponíveis: {os.listdir()}")
    except pd.errors.EmptyDataError:
        print("\n Erro: O arquivo de dados está vazio ou mal formatado")
    except ValueError as e:
        print(f"\n Erro nos dados: {str(e)}")
    except Exception as e:
        print(f"\n Erro inesperado: {str(e)}")
        print("\nStack trace completo para depuração:")
        import traceback
        traceback.print_exc()
    finally:
        print("\nOperação finalizada.")

if __name__ == "__main__":
    main()