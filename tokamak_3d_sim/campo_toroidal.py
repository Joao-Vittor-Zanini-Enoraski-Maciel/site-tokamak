import numpy as np
import pyvista as pv

def criar_campo_toroidal(num_linhas=30):
    """
    Cria linhas representando o campo magnético toroidal de um Tokamak.
    
    Args:
        num_linhas (int): Número de linhas de campo a serem geradas (default=30)
        
    Returns:
        pyvista.PolyData: Objeto contendo todas as linhas do campo toroidal
    """
    R = 5.0  # Raio principal do toroide
    r = 0.8  # Raio das linhas de campo
    
    # Gerar ângulos para as linhas de campo
    theta = np.linspace(0, 2*np.pi, num_linhas, endpoint=False)
    
    # Criar container para todas as linhas
    all_lines = pv.PolyData()
    
    for phi in theta:
        # Gerar pontos para uma linha de campo circular
        t = np.linspace(0, 2*np.pi, 100)
        x = (R + r * np.cos(phi)) * np.cos(t)
        y = (R + r * np.cos(phi)) * np.sin(t)
        z = r * np.sin(phi) * np.ones_like(t)
        
        # Criar array de pontos
        points = np.column_stack((x, y, z))
        
        # Criar linha a partir dos pontos
        line = pv.lines_from_points(points, close=True)
        
        # Adicionar linha ao conjunto total
        all_lines += line
    
    return all_lines

if __name__ == "__main__":
    # Criar e visualizar o campo toroidal
    campo = criar_campo_toroidal()
    
    plotter = pv.Plotter()
    plotter.add_mesh(campo, color='blue', line_width=1.5)
    plotter.add_title("Linhas do Campo Toroidal", font_size=16)
    plotter.show_grid()
    plotter.show()