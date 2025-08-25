/**
 * @file campos_magneticos.cpp
 * @brief Implementação dos campos magnéticos em tokamak
 * 
 * Contém a implementação dos métodos que simulam os efeitos dos campos
 * magnéticos toroidal e poloidal no plasma do reator.
 * 
 * @author João Vittor Zanini Enoraski Maciel
 * @version 1.0
 * @date 2025-07-04
 * @copyright TokamakSimProject - MIT License
 */

#include "campos_magneticos.hpp"
#include <cmath>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

#include <stdexcept>

// Constantes físicas
const double PERMEABILIDADE_VACUO = 4.0 * M_PI * 1e-7; // μ₀ (N/A²)
const double FATOR_CONFINAMENTO_BASE = 1.0e-6; // Fator empírico

void CamposMagneticos::inicializar(double intensidadeToroidal, double intensidadePoloidal) {
    if (intensidadeToroidal < 0 || intensidadePoloidal < 0) {
        throw std::invalid_argument("Intensidades dos campos devem ser não-negativas");
    }
    
    campoToroidal = intensidadeToroidal;
    campoPoloidal = intensidadePoloidal;
}

void CamposMagneticos::aplicar(Plasma& plasma, double deltaTempo) const {
    if (deltaTempo <= 0) {
        throw std::invalid_argument("Intervalo de tempo deve ser positivo");
    }

    // Calcula a pressão magnética total (B²/2μ₀)
    const double campoTotal = std::sqrt(std::pow(campoToroidal, 2) + std::pow(campoPoloidal, 2));
    const double pressaoMagnetica = std::pow(campoTotal, 2) / (2.0 * PERMEABILIDADE_VACUO);

    // Calcula o fator de confinamento
    const double fatorConfinamento = calcularFatorConfinamento();

    // Efeitos no plasma:
    // 1. Aumento de pressão proporcional à pressão magnética
    // 2. Redução de perda de energia proporcional ao fator de confinamento
    const double novaPressao = plasma.getPressao() + pressaoMagnetica * fatorConfinamento * deltaTempo;
    plasma.setPressao(novaPressao);

    // Efeito na temperatura: melhor confinamento reduz perdas de energia
    const double novaTemperatura = plasma.getTemperatura() * (1.0 + fatorConfinamento * deltaTempo);
    plasma.setTemperatura(novaTemperatura);
}

double CamposMagneticos::calcularFatorConfinamento() const noexcept {
    // Fator combinado que considera ambos os campos
    // Modelo simplificado: fator ~ (B_toroidal^2 + B_poloidal^2)^(1/4)
    const double campoEfetivo = std::sqrt(std::abs(campoToroidal * campoPoloidal));
    return FATOR_CONFINAMENTO_BASE * campoEfetivo;
}