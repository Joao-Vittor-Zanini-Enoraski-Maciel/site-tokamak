import numpy as np
import pyvista as pv

def criar_estrutura_toroidal():
    """
    Cria uma estrutura toroidal metálica representando o corpo do Tokamak.

    Returns:
        pyvista.PolyData: Malha da estrutura metálica toroidal.
    """
    # Parâmetros do toroide
    R = 5.0  # Raio maior
    r = 1.0  # Raio menor (seção do tubo)
    
    # Malha paramétrica
    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(0, 2 * np.pi, 50)
    u, v = np.meshgrid(u, v)

    # Equações paramétricas do toroide
    x = (R + r * np.cos(v)) * np.cos(u)
    y = (R + r * np.cos(v)) * np.sin(u)
    z = r * np.sin(v)

    # Criar grid estruturado e converter em superfície triangulada
    grid = pv.StructuredGrid(x, y, z)
    surface = grid.extract_surface().triangulate()

    # Adicionar campo escalar constante
    surface["scalars"] = np.ones(surface.n_points)
    surface.point_data.active_scalars_name = "scalars"

    return surface

# Teste visual
if __name__ == "__main__":
    estrutura = criar_estrutura_toroidal()
    plotter = pv.Plotter()
    plotter.add_mesh(estrutura, color='silver', opacity=0.3)
    plotter.add_title("Estrutura Toroidal do Tokamak")
    plotter.show()
