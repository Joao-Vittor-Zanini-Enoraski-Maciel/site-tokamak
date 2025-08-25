#!/usr/bin/env python3
"""
Simulação Visual 3D de um Reator Tokamak

Este script é o ponto de entrada principal que integra todos os componentes:
- Estrutura toroidal metálica
- Plasma no núcleo
- Campos magnéticos toroidal e poloidal
"""

from estrutura_toroidal import criar_estrutura_toroidal
from plasma import criar_plasma
from campo_toroidal import criar_campo_toroidal
from campo_poloidal import criar_campo_poloidal
from interface_visual import mostrar_elementos

def main():
    """Função principal que cria e exibe todos os componentes do Tokamak"""
    print("Iniciando simulação visual do Tokamak...")

    try:
        # Criar todos os componentes
        print("Gerando estrutura toroidal...")
        estrutura = criar_estrutura_toroidal()

        print("Criando plasma...")
        plasma = criar_plasma()

        print("Gerando campo toroidal...")
        campo_toroidal = criar_campo_toroidal(num_linhas=30)

        print("Gerando campo poloidal...")
        campo_poloidal = criar_campo_poloidal(num_linhas=30)

        # Exibir todos os componentes
        print("Renderizando cena 3D...")
        mostrar_elementos(
            mostrar_estrutura=True,
            mostrar_plasma=True,
            mostrar_toroidal=True,
            mostrar_poloidal=True,
            estrutura=estrutura,
            plasma=plasma,
            campo_toroidal=campo_toroidal,
            campo_poloidal=campo_poloidal
        )
    except Exception as e:
        print(f"Erro na simulação: {e}")

if __name__ == "__main__":
    main()
