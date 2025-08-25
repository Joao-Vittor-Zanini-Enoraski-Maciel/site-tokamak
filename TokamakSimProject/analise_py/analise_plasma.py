"""
Módulo para análise de dados de simulação de reator tokamak.

Este módulo fornece ferramentas para carregar, analisar e visualizar dados
de simulações de plasma em reatores tokamak, gerados pelo simulador C++
do projeto TokamakSimProject.

Funções principais:
- carregar_dados: Carrega os dados do arquivo CSV
- estatisticas_basicas: Calcula estatísticas descritivas
- calcular_gradientes: Calcula derivadas temporais das variáveis
- filtrar_por_intervalo: Filtra dados por faixa de valores
- detectar_instabilidades: Identifica momentos com parâmetros fora do ideal
"""

import pandas as pd
import numpy as np
from typing import Dict, Optional

# Constantes para detecção de instabilidades
TEMPERATURA_MINIMA_ESTAVEL = 5e7  # 50 milhões de Kelvin
TEMPERATURA_MAXIMA_ESTAVEL = 2e8  # 200 milhões de Kelvin


def carregar_dados(caminho_csv: str) -> pd.DataFrame:
    """
    Carrega os dados de simulação de um arquivo CSV.

    Args:
        caminho_csv: Caminho para o arquivo CSV contendo os dados da simulação.

    Returns:
        DataFrame pandas com os dados carregados.

    Raises:
        FileNotFoundError: Se o arquivo não for encontrado.
        ValueError: Se o arquivo não tiver o formato esperado.
    """
    try:
        df = pd.read_csv(caminho_csv)
        
        # Verifica se as colunas essenciais estão presentes
        colunas_esperadas = {'tempo', 'temperatura', 'densidade', 'pressao', 'energia'}
        if not colunas_esperadas.issubset(df.columns):
            raise ValueError("O arquivo CSV não contém todas as colunas necessárias")
            
        return df
    
    except FileNotFoundError as e:
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_csv}") from e


def estatisticas_basicas(df: pd.DataFrame) -> Dict[str, Dict[str, float]]:
    """
    Calcula estatísticas básicas para cada variável do plasma.

    Args:
        df: DataFrame com os dados da simulação.

    Returns:
        Dicionário com estatísticas (média, desvio padrão, min, max) para cada variável.
    """
    estatisticas = {}
    
    # Colunas de interesse para análise
    colunas_interesse = ['temperatura', 'densidade', 'pressao', 'energia']
    
    for coluna in colunas_interesse:
        if coluna in df.columns:
            estatisticas[coluna] = {
                'media': df[coluna].mean(),
                'desvio_padrao': df[coluna].std(),
                'minimo': df[coluna].min(),
                'maximo': df[coluna].max(),
                'mediana': df[coluna].median()
            }
    
    return estatisticas


def calcular_gradientes(df: pd.DataFrame, colunas: Optional[list] = None) -> pd.DataFrame:
    """
    Calcula os gradientes (derivadas temporais) das variáveis especificadas.

    Args:
        df: DataFrame com os dados da simulação.
        colunas: Lista de colunas para calcular gradientes. Se None, usa todas as numéricas.

    Returns:
        Novo DataFrame com os gradientes calculados.
    """
    if colunas is None:
        colunas = ['temperatura', 'densidade', 'pressao', 'energia']
    
    df_gradientes = df.copy()
    
    # Calcula a diferença temporal entre pontos consecutivos
    delta_t = np.diff(df['tempo'], prepend=df['tempo'].iloc[0])
    
    for coluna in colunas:
        if coluna in df.columns and coluna != 'tempo':
            # Calcula a derivada numérica
            delta_var = np.diff(df[coluna], prepend=df[coluna].iloc[0])
            df_gradientes[f'gradiente_{coluna}'] = delta_var / delta_t
    
    return df_gradientes


def filtrar_por_intervalo(df: pd.DataFrame, coluna: str, 
                         minimo: Optional[float] = None, 
                         maximo: Optional[float] = None) -> pd.DataFrame:
    """
    Filtra o DataFrame mantendo apenas linhas onde a coluna está no intervalo especificado.

    Args:
        df: DataFrame com os dados da simulação.
        coluna: Nome da coluna para filtrar.
        minimo: Valor mínimo do intervalo (inclusive). Se None, não há limite inferior.
        maximo: Valor máximo do intervalo (inclusive). Se None, não há limite superior.

    Returns:
        DataFrame filtrado.
    """
    mascara = pd.Series(True, index=df.index)
    
    if minimo is not None:
        mascara &= (df[coluna] >= minimo)
    
    if maximo is not None:
        mascara &= (df[coluna] <= maximo)
    
    return df[mascara].copy()


def detectar_instabilidades(df: pd.DataFrame) -> pd.DataFrame:
    """
    Identifica momentos de instabilidade no plasma com base na temperatura.

    Args:
        df: DataFrame com os dados da simulação.

    Returns:
        DataFrame contendo apenas as linhas com instabilidades, com uma coluna adicional
        'tipo_instabilidade' indicando se foi alta ou baixa temperatura.
    """
    # Cria cópia para não modificar o DataFrame original
    df_instabilidades = df.copy()
    
    # Identifica instabilidades
    cond_baixa_temp = df_instabilidades['temperatura'] < TEMPERATURA_MINIMA_ESTAVEL
    cond_alta_temp = df_instabilidades['temperatura'] > TEMPERATURA_MAXIMA_ESTAVEL
    
    # Filtra apenas linhas com instabilidades
    df_instabilidades = df_instabilidades[cond_baixa_temp | cond_alta_temp].copy()
    
    # Adiciona coluna com tipo de instabilidade
    df_instabilidades['tipo_instabilidade'] = np.where(
        cond_baixa_temp[df_instabilidades.index], 
        'temperatura_baixa', 
        'temperatura_alta'
    )
    
    return df_instabilidades


def resumir_instabilidades(df: pd.DataFrame) -> Dict[str, Dict]:
    """
    Gera um resumo estatístico sobre as instabilidades detectadas.

    Args:
        df: DataFrame com os dados da simulação.

    Returns:
        Dicionário com contagem, duração média e outras estatísticas das instabilidades.
    """
    df_instabilidades = detectar_instabilidades(df)
    
    if df_instabilidades.empty:
        return {
            'total_instabilidades': 0,
            'tipos': {}
        }
    
    # Calcula estatísticas por tipo de instabilidade
    resumo = {
        'total_instabilidades': len(df_instabilidades),
        'tipos': {}
    }
    
    for tipo, grupo in df_instabilidades.groupby('tipo_instabilidade'):
        resumo['tipos'][tipo] = {
            'contagem': len(grupo),
            'temperatura_media': grupo['temperatura'].mean(),
            'duracao_total': grupo['tempo'].max() - grupo['tempo'].min(),
            'primeira_ocorrencia': grupo['tempo'].min(),
            'ultima_ocorrencia': grupo['tempo'].max()
        }
    
    return resumo


if __name__ == "__main__":
    # Exemplo de uso do módulo
    try:
        # Carrega os dados (substitua pelo caminho real)
        dados = carregar_dados("dados_simulacao.csv")
        
        # Calcula estatísticas básicas
        stats = estatisticas_basicas(dados)
        print("\nEstatísticas básicas:")
        for var, valores in stats.items():
            print(f"{var}: {valores}")
        
        # Calcula gradientes
        dados_grad = calcular_gradientes(dados)
        print("\nGradientes calculados com sucesso.")
        
        # Filtra por intervalo de temperatura estável
        dados_estaveis = filtrar_por_intervalo(
            dados, 
            'temperatura', 
            TEMPERATURA_MINIMA_ESTAVEL, 
            TEMPERATURA_MAXIMA_ESTAVEL
        )
        print(f"\nDados estáveis: {len(dados_estaveis)}/{len(dados)} linhas")
        
        # Detecta instabilidades
        instabilidades = detectar_instabilidades(dados)
        print(f"\nInstabilidades detectadas: {len(instabilidades)} ocorrências")
        
        # Resumo das instabilidades
        resumo = resumir_instabilidades(dados)
        print("\nResumo de instabilidades:")
        print(resumo)
        
    except Exception as e:
        print(f"Erro durante a análise: {str(e)}")