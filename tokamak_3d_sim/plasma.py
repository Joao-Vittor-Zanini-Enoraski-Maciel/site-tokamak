import numpy as np
import pyvista as pv

def criar_plasma():
    """
    Cria uma representação visual do plasma toroidal confinado no centro do Tokamak.

    Returns:
        pyvista.PolyData: Malha do plasma com campo escalar uniforme.
    """
    R = 5.0  # Raio maior
    r = 0.5  # Raio menor (plasma mais fino)

    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(0, 2 * np.pi, 50)
    u, v = np.meshgrid(u, v)

    x = (R + r * np.cos(v)) * np.cos(u)
    y = (R + r * np.cos(v)) * np.sin(u)
    z = r * np.sin(v)

    grid = pv.StructuredGrid(x, y, z)
    surface = grid.extract_surface().triangulate()

    surface["scalars"] = np.ones(surface.n_points)
    surface.point_data.active_scalars_name = "scalars"

    return surface

# Teste visual
if __name__ == "__main__":
    plasma = criar_plasma()
    plotter = pv.Plotter()
    plotter.add_mesh(
        plasma,
        color='red',
        opacity=0.7,
        show_edges=False,
        lighting=True,
        scalar_bar_args={'title': "Intensidade do Plasma"}
    )
    plotter.add_title("Plasma no Centro do Tokamak")
    plotter.set_background('black')
    plotter.show()
