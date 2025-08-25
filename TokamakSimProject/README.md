# TokamakSimProject

Simulação científica de um reator nuclear tokamak para estudos de fusão nuclear.

## Autoria
João Vittor Zanini Enoraski Maciel/ Vitor Reinaldo Knobloch

## Estrutura do Projeto

1. **simulador_cpp**: Simulação matemática do plasma e campos magnéticos
2. **visualizacao_3d**: Renderização 3D do reator tokamak
3. **analise_py**: Análise de dados e visualização

## Compilação e Execução

### Simulador C++

```bash
mkdir build && cd build
cmake .. && make
./TokamakSimulator