import pyvista as pv

def mostrar_elementos(
    mostrar_estrutura=True,
    mostrar_plasma=True,
    mostrar_toroidal=True,
    mostrar_poloidal=True,
    estrutura=None,
    plasma=None,
    campo_toroidal=None,
    campo_poloidal=None
):
    """
    Renderiza visualmente os componentes de um reator Tokamak 3D.
    
    Args:
        mostrar_estrutura (bool): Se True, mostra a estrutura toroidal
        mostrar_plasma (bool): Se True, mostra o plasma
        mostrar_toroidal (bool): Se True, mostra o campo toroidal
        mostrar_poloidal (bool): Se True, mostra o campo poloidal
        estrutura (pyvista.PolyData): Objeto da estrutura toroidal
        plasma (pyvista.PolyData): Objeto representando o plasma
        campo_toroidal (pyvista.PolyData): Linhas do campo toroidal
        campo_poloidal (pyvista.PolyData): Linhas do campo poloidal
    """
    plotter = pv.Plotter()
    
    # Adicionar estrutura toroidal (se habilitado e disponível)
    if mostrar_estrutura and estrutura is not None:
        plotter.add_mesh(
            estrutura,
            color='silver',
            opacity=0.3,
            show_edges=True,
            metallic=0.8,
            roughness=0.2,
            label="Estrutura Toroidal"
        )
    
    # Adicionar plasma (se habilitado e disponível)
    if mostrar_plasma and plasma is not None:
        plotter.add_mesh(
            plasma,
            color='red',
            opacity=0.7,
            show_edges=False,
            label="Plasma"
        )
    
    # Adicionar campo toroidal (se habilitado e disponível)
    if mostrar_toroidal and campo_toroidal is not None:
        plotter.add_mesh(
            campo_toroidal,
            color='blue',
            line_width=1.5,
            label="Campo Toroidal"
        )
    
    # Adicionar campo poloidal (se habilitado e disponível)
    if mostrar_poloidal and campo_poloidal is not None:
        plotter.add_mesh(
            campo_poloidal,
            color='green',
            line_width=1.5,
            label="Campo Poloidal"
        )
    
    # Configurações adicionais da cena
    plotter.add_axes()
    plotter.add_legend()
    plotter.set_background('black')
    
    plotter.show()