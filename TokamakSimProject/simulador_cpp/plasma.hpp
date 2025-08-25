/**
 * @file plasma.hpp
 * @brief Definição da classe Plasma para simulação de tokamak
 * 
 * Esta classe modela as propriedades físicas do plasma em um reator tokamak,
 * incluindo temperatura, densidade, pressão e energia. Implementa cálculos
 * básicos de termodinâmica de plasma e fornece métodos para atualização
 * de estado.
 * 
 * @author João Vittor Zanini Enoraski Maciel
 * @version 1.0
 * @date 2025-07-04
 * @copyright TokamakSimProject - MIT License
 */

#ifndef TOKAMAK_SIM_PLASMA_HPP
#define TOKAMAK_SIM_PLASMA_HPP
#pragma once

/**
 * @class Plasma
 * @brief Modela o estado físico do plasma em um reator tokamak
 * 
 * A classe Plasma encapsula as propriedades termodinâmicas essenciais
 * do plasma e fornece métodos para cálculo e atualização de estado
 * baseados em princípios físicos fundamentais.
 */
class Plasma {
public:
    /**
     * @brief Construtor da classe Plasma
     * @param temperatura Temperatura inicial em Kelvin (deve ser positiva)
     * @param densidade Densidade inicial em partículas/m³ (deve ser positiva)
     * @param energia Energia interna inicial em Joules (deve ser não negativa)
     * @throw std::invalid_argument Se qualquer parâmetro for negativo
     */
    Plasma(double temperatura, double densidade, double energia);

    // Getters
    double getTemperatura() const noexcept { return temperatura; }
    double getDensidade() const noexcept { return densidade; }
    double getPressao() const noexcept { return pressao; }
    double getEnergia() const noexcept { return energia; }

    // Setters com validação
    /**
     * @brief Define a temperatura do plasma
     * @param novaTemperatura Valor em Kelvin (deve ser positivo)
     * @throw std::invalid_argument Se temperatura for negativa
     */
    void setTemperatura(double novaTemperatura);

    /**
     * @brief Define a densidade do plasma
     * @param novaDensidade Valor em partículas/m³ (deve ser positivo)
     * @throw std::invalid_argument Se densidade for negativa
     */
    void setDensidade(double novaDensidade);

    /**
     * @brief Define a energia interna do plasma
     * @param novaEnergia Valor em Joules (deve ser não negativo)
     * @throw std::invalid_argument Se energia for negativa
     */
    void setEnergia(double novaEnergia);

    /**
     * @brief Atualiza o estado do plasma baseado em mudanças de energia e tempo
     * @param deltaEnergia Variação de energia em Joules
     * @param deltaTempo Intervalo de tempo em segundos
     */
    void atualizarEstado(double deltaEnergia, double deltaTempo);

    /**
     * @brief Calcula a pressão do plasma usando a equação de estado
     * @return Pressão calculada em Pascals
     */
    double calcularPressao() const noexcept;

    void setPressao(double novaPressao);

    /**
     * @brief Reinicia todas as propriedades do plasma para zero
     */
    void reset() noexcept;
    bool check_instabilidade() const;

private:
    double temperatura; ///< Temperatura do plasma em Kelvin
    double densidade;   ///< Densidade de partículas em partículas/m³
    double pressao;     ///< Pressão do plasma em Pascals
    double energia;     ///< Energia interna em Joules

    /**
     * @brief Recalcula todas as propriedades derivadas do plasma
     * 
     * Este método é chamado sempre que propriedades primárias são alteradas
     * para manter a consistência do estado físico.
     */
    void recalcularPropriedades() noexcept;
};

#endif // TOKAMAK_SIM_PLASMA_HPP