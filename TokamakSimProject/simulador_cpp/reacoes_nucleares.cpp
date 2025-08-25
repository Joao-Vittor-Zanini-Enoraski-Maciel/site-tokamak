/**
 * @file reacoes_nucleares.cpp
 * @brief Implementação das funções para reações nucleares em tokamak
 * 
 * Contém as implementações das funções que calculam taxas de fusão,
 * produção de energia e atualização do estado do plasma.
 * 
 * @author João Vittor Zanini Enoraski Maciel
 * @version 1.0
 * @date 2025-07-04
 * @copyright TokamakSimProject - MIT License
 */

#include "reacoes_nucleares.hpp"
#include <cmath>
#include <stdexcept>

// Constantes físicas
const double ENERGIA_POR_REACAO_DT = 17.6e6 * 1.60218e-19; // 17.6 MeV em Joules
const double CONSTANTE_TAXA_FUSAO = 1.24e-24; // Constante empírica (m³/s)
const double TEMPERATURA_REFERENCIA = 1.16e8; // 10 keV em Kelvin (1 eV = 11604.5 K)

namespace ReacoesNucleares {

double calcularTaxaFusao(const Plasma& plasma) {
    const double temperatura = plasma.getTemperatura();
    const double densidade = plasma.getDensidade();
    
    // Validação básica dos parâmetros
    if (temperatura <= 0 || densidade <= 0) {
        return 0.0;
    }

    // Fórmula simplificada para taxa de reação D-T:
    // <σv> ≈ C * T² / (T_0 + T)^(2/3) * exp(-3*(T_0/T)^(1/3))
    const double T = temperatura;
    const double T0 = TEMPERATURA_REFERENCIA;
    
    const double termo_pre = CONSTANTE_TAXA_FUSAO * std::pow(T, 2);
    const double termo_denominador = std::pow(T0 + T, 2.0/3.0);
    const double termo_exp = std::exp(-3.0 * std::pow(T0/T, 1.0/3.0));
    
    const double sigma_v = termo_pre / termo_denominador * termo_exp;
    
    // Taxa de reação por volume: n_D * n_T * <σv> ≈ (n_total/2)² * <σv>
    return std::pow(densidade/2.0, 2) * sigma_v;
}

double calcularEnergiaProduzida(double taxaFusao, double volume) {
    if (taxaFusao < 0 || volume <= 0) {
        throw std::invalid_argument("Taxa de fusão e volume devem ser positivos");
    }
    
    return taxaFusao * volume * ENERGIA_POR_REACAO_DT;
}

void atualizar(Plasma& plasma, double deltaTempo) {
    if (deltaTempo <= 0) {
        throw std::invalid_argument("Intervalo de tempo deve ser positivo");
    }

    // Volume do plasma (simplificação para tokamak padrão)
    const double volume_plasma = 50.0; // m³ (valor típico para demonstração)

    const double taxa_fusao = calcularTaxaFusao(plasma);
    const double energia_produzida = calcularEnergiaProduzida(taxa_fusao, volume_plasma);
    const double delta_energia = energia_produzida * deltaTempo;

    plasma.setEnergia(plasma.getEnergia() + delta_energia);
}

} // namespace ReacoesNucleares