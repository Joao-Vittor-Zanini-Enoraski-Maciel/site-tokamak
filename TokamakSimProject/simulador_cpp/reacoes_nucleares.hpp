/**
 * @file reacoes_nucleares.hpp
 * @brief Cabeçalho para simulação de reações nucleares em tokamak
 * 
 * Contém declarações de funções para cálculo de taxas de fusão nuclear,
 * produção de energia e atualização do estado do plasma em reatores tokamak.
 * 
 * @author João Vittor Zanini Enoraski Maciel
 * @version 1.0
 * @date 2025-07-04
 * @copyright TokamakSimProject - MIT License
 */

#ifndef TOKAMAK_SIM_REACOES_NUCLEARES_HPP
#define TOKAMAK_SIM_REACOES_NUCLEARES_HPP

#include "plasma.hpp"

/**
 * @namespace ReacoesNucleares
 * @brief Namespace contendo funções para simulação de reações de fusão nuclear
 */
namespace ReacoesNucleares {

/**
 * @brief Calcula a taxa de reações de fusão D-T no plasma
 * @param plasma Referência constante ao objeto Plasma
 * @return Taxa de reações por segundo por metro cúbico (m⁻³s⁻¹)
 * 
 * Utiliza uma aproximação da seção eficaz de fusão D-T para tokamaks,
 * válida para temperaturas entre 10 keV e 100 keV.
 */
double calcularTaxaFusao(const Plasma& plasma);

/**
 * @brief Calcula a energia total produzida pelas reações de fusão
 * @param taxaFusao Taxa de reações por segundo por volume (m⁻³s⁻¹)
 * @param volume Volume do plasma em metros cúbicos (m³)
 * @return Energia produzida em Joules por segundo (W)
 * 
 * Assume que cada reação D-T libera aproximadamente 17.6 MeV de energia.
 */
double calcularEnergiaProduzida(double taxaFusao, double volume);

/**
 * @brief Atualiza o estado do plasma considerando as reações de fusão
 * @param plasma Referência ao objeto Plasma a ser atualizado
 * @param deltaTempo Intervalo de tempo em segundos
 * 
 * Calcula a energia produzida no intervalo de tempo e atualiza
 * o estado do plasma de acordo.
 */
void atualizar(Plasma& plasma, double deltaTempo);

} // namespace ReacoesNucleares

#endif // TOKAMAK_SIM_REACOES_NUCLEARES_HPP