"""
Módulo para detecção e reporte de alertas de instabilidade em simulações de plasma tokamak.

Funcionalidades:
- Detecção automática de instabilidades em variáveis críticas
- Geração de alertas estruturados
- Salvamento em arquivo CSV
- Resumo estatístico dos alertas
"""

import pandas as pd
from typing import List, Dict
import os
from datetime import datetime

# Limites e parâmetros para detecção de alertas
TEMPERATURA_MIN = 5e7  # 50 milhões de Kelvin (limite inferior estável)
TEMPERATURA_MAX = 2e8  # 200 milhões de Kelvin (limite superior estável)
PRESSAO_DELTA_CRITICO = 1e5  # Variação crítica de pressão (Pa/s)
DENSIDADE_DELTA_CRITICO = 1e20  # Variação crítica de densidade (partículas/m³/s)
ENERGIA_QUEDA_RELATIVA = 0.2  # 20% de queda relativa em um passo de tempo


def gerar_alertas(df: pd.DataFrame) -> List[Dict]:
    """
    Analisa os dados de simulação e gera alertas de instabilidade.

    Args:
        df: DataFrame com os dados da simulação (deve conter colunas: tempo, temperatura, 
            densidade, pressao, energia)

    Returns:
        Lista de dicionários contendo os alertas detectados, cada um com:
        - tempo: valor temporal do alerta
        - variavel: variável relacionada
        - tipo: categoria do alerta
        - valor: valor da variável no momento
        - mensagem: descrição do alerta
    """
    alertas = []
    
    # Verifica se o DataFrame contém as colunas necessárias
    colunas_necessarias = {'tempo', 'temperatura', 'densidade', 'pressao', 'energia'}
    if not colunas_necessarias.issubset(df.columns):
        raise ValueError("DataFrame não contém todas as colunas necessárias")
    
    # Calcula diferenças entre passos consecutivos
    diffs = df[['temperatura', 'densidade', 'pressao', 'energia']].diff()
    
    for i in range(1, len(df)):
        # Verifica temperatura
        temp_atual = df.at[i, 'temperatura']
        
        if temp_atual < TEMPERATURA_MIN:
            alertas.append({
                'tempo': df.at[i, 'tempo'],
                'variavel': 'temperatura',
                'tipo': 'baixa',
                'valor': temp_atual,
                'mensagem': f'Temperatura abaixo do limite mínimo estável ({TEMPERATURA_MIN:.1e} K)'
            })
        elif temp_atual > TEMPERATURA_MAX:
            alertas.append({
                'tempo': df.at[i, 'tempo'],
                'variavel': 'temperatura',
                'tipo': 'alta',
                'valor': temp_atual,
                'mensagem': f'Temperatura acima do limite máximo estável ({TEMPERATURA_MAX:.1e} K)'
            })
        
        # Verifica variações abruptas de pressão
        delta_pressao = diffs.at[i, 'pressao']
        if abs(delta_pressao) > PRESSAO_DELTA_CRITICO:
            alertas.append({
                'tempo': df.at[i, 'tempo'],
                'variavel': 'pressao',
                'tipo': 'aumento_abrupto' if delta_pressao > 0 else 'queda_abrupta',
                'valor': df.at[i, 'pressao'],
                'mensagem': f'Variação abrupta de pressão: {delta_pressao:.1e} Pa/s'
            })
        
        # Verifica variações abruptas de densidade
        delta_densidade = diffs.at[i, 'densidade']
        if abs(delta_densidade) > DENSIDADE_DELTA_CRITICO:
            alertas.append({
                'tempo': df.at[i, 'tempo'],
                'variavel': 'densidade',
                'tipo': 'aumento_abrupto' if delta_densidade > 0 else 'queda_abrupta',
                'valor': df.at[i, 'densidade'],
                'mensagem': f'Variação abrupta de densidade: {delta_densidade:.1e} partículas/m³/s'
            })
        
        # Verifica quedas relativas de energia
        energia_anterior = df.at[i-1, 'energia']
        if energia_anterior > 0:  # Evita divisão por zero
            delta_energia_rel = diffs.at[i, 'energia'] / energia_anterior
            if delta_energia_rel < -ENERGIA_QUEDA_RELATIVA:
                alertas.append({
                    'tempo': df.at[i, 'tempo'],
                    'variavel': 'energia',
                    'tipo': 'queda_rapida',
                    'valor': df.at[i, 'energia'],
                    'mensagem': f'Queda rápida de energia: {delta_energia_rel:.1%} em um passo de tempo'
                })
    
    return alertas


def salvar_alertas(alertas: List[Dict], caminho_arquivo: str) -> None:
    """
    Salva a lista de alertas em um arquivo CSV.

    Args:
        alertas: Lista de dicionários contendo os alertas
        caminho_arquivo: Caminho para o arquivo de saída

    Raises:
        ValueError: Se a lista de alertas estiver vazia
    """
    if not alertas:
        print("Nenhum alerta para salvar")
        return
    
    # Cria DataFrame a partir da lista de alertas
    df_alertas = pd.DataFrame(alertas)
    
    # Ordena por tempo
    df_alertas.sort_values('tempo', inplace=True)
    
    # Cria diretório se não existir
    diretorio = os.path.dirname(caminho_arquivo)
    if diretorio and not os.path.exists(diretorio):
        os.makedirs(diretorio)
    
    # Salva em CSV
    df_alertas.to_csv(caminho_arquivo, index=False)
    print(f"Alertas salvos em: {caminho_arquivo}")


def exibir_resumo_alertas(alertas: List[Dict]) -> None:
    """
    Exibe um resumo estatístico dos alertas detectados.

    Args:
        alertas: Lista de dicionários contendo os alertas
    """
    if not alertas:
        print("Nenhum alerta detectado")
        return
    
    # Converte para DataFrame para análise
    df_alertas = pd.DataFrame(alertas)
    
    # Calcula estatísticas básicas
    total_alertas = len(alertas)
    tempo_min = df_alertas['tempo'].min()
    tempo_max = df_alertas['tempo'].max()
    
    print("\n=== RESUMO DE ALERTAS ===")
    print(f"Total de alertas: {total_alertas}")
    print(f"Período coberto: {tempo_min} a {tempo_max}")
    
    # Contagem por tipo de alerta
    print("\nAlertas por tipo:")
    contagem_tipos = df_alertas.groupby(['variavel', 'tipo']).size().reset_index(name='contagem')
    print(contagem_tipos.to_string(index=False))
    
    # Calcula tempo médio entre alertas (se houver mais de um)
    if total_alertas > 1:
        tempos = sorted(df_alertas['tempo'])
        intervalos = [tempos[i+1] - tempos[i] for i in range(len(tempos)-1)]
        intervalo_medio = sum(intervalos) / len(intervalos)
        print(f"\nTempo médio entre alertas: {intervalo_medio:.2f} unidades de tempo")


if __name__ == "__main__":
    try:
        # Carrega dados de simulação
        print("Carregando dados de simulação...")
        df = pd.read_csv("dados_simulacao.csv")
        
        # Gera alertas
        print("Analisando dados em busca de instabilidades...")
        alertas = gerar_alertas(df)
        
        # Exibe resumo
        exibir_resumo_alertas(alertas)
        
        # Salva alertas
        salvar_alertas(alertas, "resultados/alertas.csv")
        
        print("\nProcesso concluído com sucesso!")
    
    except FileNotFoundError:
        print("Erro: Arquivo 'dados_simulacao.csv' não encontrado")
    except pd.errors.EmptyDataError:
        print("Erro: Arquivo de dados está vazio ou mal formatado")
    except Exception as e:
        print(f"Erro inesperado: {str(e)}")