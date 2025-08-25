
import numpy as np
import pyvista as pv

def criar_campo_poloidal(num_linhas=30):
    """
    Cria linhas representando o campo magnético poloidal de um Tokamak.
    
    Args:
        num_linhas (int): Número de linhas de campo a serem geradas (default=30)
        
    Returns:
        pyvista.PolyData: Objeto contendo todas as linhas do campo poloidal
    """
    R = 5.0  # Raio principal do toroide
    r = 0.6  # Raio das linhas poloidais
    
    # Gerar ângulos toroidais uniformemente espaçados
    phi_values = np.linspace(0, 2*np.pi, num_linhas, endpoint=False)
    
    # Criar container para todas as linhas
    all_lines = pv.PolyData()
    
    for phi in phi_values:
        # Gerar pontos para uma linha poloidal (círculo no plano R-Z)
        theta = np.linspace(0, 2*np.pi, 100)
        x_circle = r * np.cos(theta)
        z_circle = r * np.sin(theta)
        
        # Converter para coordenadas cartesianas com posição toroidal phi
        x = (R + x_circle) * np.cos(phi)
        y = (R + x_circle) * np.sin(phi)
        z = z_circle
        
        # Criar array de pontos
        points = np.column_stack((x, y, z))
        
        # Criar linha a partir dos pontos e adicionar ao conjunto
        line = pv.lines_from_points(points, close=True)
        all_lines += line
    
    return all_lines

if __name__ == "__main__":
    # Criar e visualizar o campo poloidal
    campo = criar_campo_poloidal()
    
    plotter = pv.Plotter()
    plotter.add_mesh(campo, color='green', line_width=1.5)
    plotter.add_title("Linhas do Campo Poloidal", font_size=16)
    plotter.show_grid()
    plotter.show()