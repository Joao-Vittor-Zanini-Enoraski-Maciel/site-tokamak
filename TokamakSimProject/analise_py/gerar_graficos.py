"""
Módulo para geração de gráficos de simulações de plasma em reatores tokamak (tempo em ms).

Melhorias implementadas:
- Tempo convertido para milissegundos em todos os gráficos
- Gráficos individuais para cada variável principal
- Gráficos de taxa de variação para cada variável
- Gráfico de energia elétrica gerada
- Visualização melhorada de pequenas variações
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from typing import List, Optional, Dict, Tuple
import os
from datetime import datetime

# Configurações estéticas dos gráficos
sns.set(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 12
plt.rcParams['lines.linewidth'] = 1.5
plt.rcParams['lines.markersize'] = 3
plt.rcParams['savefig.dpi'] = 300

# Cores para tipos de instabilidade
CORES_INSTABILIDADE = {
    'temperatura_alta': '#ff6b6b',
    'temperatura_baixa': '#5f6caf'
}

# Variáveis principais para plotagem individual
VARIAVEIS_PRINCIPAIS = ['temperatura', 'densidade', 'pressao', 'energia']

def _obter_unidade(variavel: str) -> str:
    """Retorna a unidade de medida apropriada para cada variável física.
    
    Args:
        variavel: Nome da variável (temperatura, densidade, pressao, energia)
        
    Returns:
        String com a unidade correspondente
    """
    unidades = {
        'temperatura': 'K',          # Kelvin
        'densidade': 'part/m³',      # Partículas por metro cúbico
        'pressao': 'Pa',             # Pascal
        'energia': 'J',              # Joule
        'energia_eletrica': 'J',     # Joule
        'taxa_temperatura': 'K/ms',
        'taxa_densidade': 'part/m³/ms',
        'taxa_pressao': 'Pa/ms',
        'taxa_energia': 'J/ms',
        'taxa_energia_eletrica': 'J/ms'  # Equivalente a Watts (W)
    }
    return unidades.get(variavel, 'unidade')

def _preparar_dados_plot(df: pd.DataFrame) -> pd.DataFrame:
    """Prepara DataFrame para plotagem com tempo em ms e cálculos adicionais."""
    df_plot = df.copy()
    df_plot['tempo_ms'] = df_plot['tempo'] * 1000
    
    # Calcula taxas de variação para cada variável principal
    for var in VARIAVEIS_PRINCIPAIS:
        if var in df.columns:
            df_plot[f'taxa_{var}'] = df_plot[var].diff() / df_plot['tempo'].diff()
    
    # Calcula energia elétrica gerada (supondo eficiência de 40%)
    if 'energia' in df.columns:
        df_plot['energia_eletrica'] = df_plot['energia'] * 0.40
        df_plot['taxa_energia_eletrica'] = df_plot['energia_eletrica'].diff() / df_plot['tempo'].diff()
    
    return df_plot


def _configurar_grafico(ax: plt.Axes, titulo: str, xlabel: str, ylabel: str) -> None:
    """Configurações comuns para todos os gráficos."""
    ax.set_title(titulo)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True, which='both', linestyle='--', alpha=0.5)
    plt.tight_layout()

def _salvar_figura(fig: plt.Figure, caminho: str) -> None:
    """Salva figura no caminho especificado, criando diretórios se necessário."""
    diretorio = os.path.dirname(caminho)
    if diretorio and not os.path.exists(diretorio):
        os.makedirs(diretorio)
    fig.savefig(caminho, bbox_inches='tight')
    print(f"Gráfico salvo em: {caminho}")

def plotar_variavel_individual(df: pd.DataFrame, 
                             variavel: str,
                             salvar_em: Optional[str] = None) -> plt.Figure:
    """Plota uma única variável em função do tempo (ms)."""
    if variavel not in df.columns:
        raise ValueError(f"Variável '{variavel}' não encontrada nos dados")
    
    df_plot = _preparar_dados_plot(df)
    fig, ax = plt.subplots()
    
    ax.plot(df_plot['tempo_ms'], df_plot[variavel], 
           marker='o', markersize=3, linestyle='-', 
           linewidth=1.5, alpha=0.8, label=variavel)
    
    _configurar_grafico(ax, 
                       f"Evolução Temporal da {variavel.title()}", 
                       "Tempo (ms)", 
                       f"{variavel.title()} ({_obter_unidade(variavel)})")
    
    if salvar_em:
        _salvar_figura(fig, salvar_em)
    
    return fig

def plotar_taxa_variacao(df: pd.DataFrame, 
                        variavel: str,
                        salvar_em: Optional[str] = None) -> plt.Figure:
    """Plota a taxa de variação de uma variável específica."""
    if variavel not in VARIAVEIS_PRINCIPAIS:
        raise ValueError(f"Variável '{variavel}' não suportada para taxa de variação")
    
    df_plot = _preparar_dados_plot(df)
    coluna_taxa = f'taxa_{variavel}'
    
    if coluna_taxa not in df_plot.columns:
        raise ValueError(f"Taxa de variação para '{variavel}' não calculada")
    
    fig, ax = plt.subplots()
    
    ax.plot(df_plot['tempo_ms'], df_plot[coluna_taxa], 
           marker='o', markersize=3, linestyle='-',
           linewidth=1.5, alpha=0.8, color='purple',
           label=f'Taxa de {variavel}')
    
    _configurar_grafico(ax,
                       f"Taxa de Variação da {variavel.title()}",
                       "Tempo (ms)",
                       f"Δ{variavel.title()}/Δt ({_obter_unidade(variavel)}/ms)")
    
    if salvar_em:
        _salvar_figura(fig, salvar_em)
    
    return fig

def plotar_energia_eletrica(df: pd.DataFrame,
                           salvar_em: Optional[str] = None) -> Tuple[plt.Figure, plt.Figure]:
    """Plota energia elétrica gerada e sua taxa de variação."""
    df_plot = _preparar_dados_plot(df)
    
    if 'energia_eletrica' not in df_plot.columns:
        raise ValueError("Energia elétrica não calculada")
    
    # Gráfico de energia elétrica
    fig1, ax1 = plt.subplots()
    ax1.plot(df_plot['tempo_ms'], df_plot['energia_eletrica'],
            marker='o', markersize=3, linestyle='-',
            linewidth=1.5, alpha=0.8, color='green',
            label='Energia Elétrica Gerada')
    
    _configurar_grafico(ax1,
                       "Energia Elétrica Gerada",
                       "Tempo (ms)",
                       "Energia Elétrica (J)")
    
    # Gráfico de taxa de energia elétrica
    fig2, ax2 = plt.subplots()
    ax2.plot(df_plot['tempo_ms'], df_plot['taxa_energia_eletrica'],
            marker='o', markersize=3, linestyle='-',
            linewidth=1.5, alpha=0.8, color='orange',
            label='Taxa de Geração de Energia')
    
    _configurar_grafico(ax2,
                       "Taxa de Geração de Energia Elétrica",
                       "Tempo (ms)",
                       "Potência Elétrica (J/ms)")
    
    if salvar_em:
        base_name = os.path.splitext(salvar_em)[0]
        _salvar_figura(fig1, f"{base_name}_energia.png")
        _salvar_figura(fig2, f"{base_name}_taxa_energia.png")
    
    return fig1, fig2

def gerar_todos_graficos(df: pd.DataFrame) -> Dict[str, plt.Figure]:
    """Gera todos os gráficos individuais e de taxa de variação."""
    figuras = {}
    df_plot = _preparar_dados_plot(df)
    
    # Gráficos das variáveis principais
    for var in VARIAVEIS_PRINCIPAIS:
        if var in df.columns:
            fig = plotar_variavel_individual(
                df_plot,
                var,
                salvar_em=f"graficos/{var}_vs_tempo.png"
            )
            figuras[f"{var}_temporal"] = fig
            
            # Gráfico de taxa de variação
            fig_taxa = plotar_taxa_variacao(
                df_plot,
                var,
                salvar_em=f"graficos/taxa_{var}_vs_tempo.png"
            )
            figuras[f"taxa_{var}"] = fig_taxa
    
    # Gráficos de energia elétrica
    fig_energia, fig_taxa_energia = plotar_energia_eletrica(
        df_plot,
        salvar_em="graficos/energia_eletrica.png"
    )
    figuras["energia_eletrica"] = fig_energia
    figuras["taxa_energia_eletrica"] = fig_taxa_energia
    
    return figuras

if __name__ == "__main__":
    from analise_plasma import (
        carregar_dados,
        calcular_gradientes,
        detectar_instabilidades,
        TEMPERATURA_MINIMA_ESTAVEL,
        TEMPERATURA_MAXIMA_ESTAVEL
    )
    
    try:
        print("Iniciando geração de gráficos...")
        
        # Carrega dados
        df = carregar_dados("dados_simulacao.csv")
        
        # Gera todos os gráficos individuais e de taxa
        print("\nGerando gráficos individuais e de taxa...")
        gerar_todos_graficos(df)
        
        print("\nProcesso concluído com sucesso!")
        
    except Exception as e:
        print(f"\nErro durante a geração de gráficos: {str(e)}")
    finally:
        plt.close('all')