/**
 * @file plasma.cpp
 * @brief Implementação da classe Plasma para simulação de tokamak
 * 
 * Contém a implementação dos métodos da classe Plasma, incluindo cálculos
 * termodinâmicos e atualização de estado do plasma.
 * 
 * @author João Vittor Zanini Enoraski Maciel
 * @version 1.0
 * @date 2025-07-04
 * @copyright TokamakSimProject - MIT License
 */

#include "plasma.hpp"
#include <stdexcept>
#include <cmath>
#include <iostream>  



// Constantes físicas
const double BOLTZMANN = 1.380649e-23; // Constante de Boltzmann (J/K)
const double FATOR_GAS_IDEAL = 3.0/2.0; // Fator para gás ideal monoatômico

Plasma::Plasma(double temperatura, double densidade, double energia) 
    : temperatura(temperatura), densidade(densidade), energia(energia) {
    
    // Validação dos parâmetros iniciais
    if (temperatura <= 0) {
        throw std::invalid_argument("Temperatura deve ser positiva");
    }
    if (densidade <= 0) {
        throw std::invalid_argument("Densidade deve ser positiva");
    }
    if (energia < 0) {
        throw std::invalid_argument("Energia não pode ser negativa");
    }

    recalcularPropriedades();
}

void Plasma::setTemperatura(double novaTemperatura) {
    if (novaTemperatura <= 0) {
        throw std::invalid_argument("Temperatura deve ser positiva");
    }
    temperatura = novaTemperatura;
    recalcularPropriedades();
}
void Plasma::setPressao(double novaPressao) {
    pressao = novaPressao;
}
bool Plasma::check_instabilidade() const {
    return temperatura > 2e8 || temperatura < 5e7;
}
void Plasma::setDensidade(double novaDensidade) {
    if (novaDensidade <= 0) {
        throw std::invalid_argument("Densidade deve ser positiva");
    }
    densidade = novaDensidade;
    recalcularPropriedades();
}

void Plasma::setEnergia(double novaEnergia) {
    if (novaEnergia < 0) {
        throw std::invalid_argument("Energia não pode ser negativa");
    }
    energia = novaEnergia;
    recalcularPropriedades();
}
void Plasma::atualizarEstado(double deltaEnergia, double deltaTempo) {
    if (deltaTempo <= 0) {
        throw std::invalid_argument("Intervalo de tempo deve ser positivo");
    }

    energia += deltaEnergia;
    if (energia < 0) energia = 0; // Garante não negatividade

    // Atualiza temperatura baseada na nova energia
    if (densidade > 0) {
        temperatura = (2.0 * energia) / (3.0 * densidade * BOLTZMANN);
        if (temperatura < 0) temperatura = 0;
    } else {
        temperatura = 0;
    }

    recalcularPropriedades();
}

double Plasma::calcularPressao() const noexcept {
    return densidade * BOLTZMANN * temperatura;
}

void Plasma::reset() noexcept {
    temperatura = 0;
    densidade = 0;
    energia = 0;
    pressao = 0;
}

void Plasma::recalcularPropriedades() noexcept {
    pressao = calcularPressao();
    
    // Garante consistência entre energia e temperatura
    if (densidade > 0 && temperatura > 0) {
        energia = FATOR_GAS_IDEAL * densidade * BOLTZMANN * temperatura;
    } else {
        energia = 0;
    }
}