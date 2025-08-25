/**
 * @file campos_magneticos.hpp
 * @brief Simulação dos campos magnéticos toroidal e poloidal em tokamak
 * 
 * Este módulo modela os campos magnéticos essenciais para confinamento do plasma
 * em reatores tokamak e seus efeitos no estado do plasma.
 * 
 * @author João Vittor Zanini Enoraski Maciel
 * @version 1.0
 * @date 2025-07-04
 * @copyright TokamakSimProject - MIT License
 */

#ifndef TOKAMAK_SIM_CAMPOS_MAGNETICOS_HPP
#define TOKAMAK_SIM_CAMPOS_MAGNETICOS_HPP

#include "plasma.hpp"

/**
 * @class CamposMagneticos
 * @brief Modela os campos magnéticos toroidal e poloidal em um tokamak
 * 
 * A classe encapsula as propriedades dos campos magnéticos e seus efeitos
 * no plasma, incluindo cálculos de confinamento e estabilidade.
 */
class CamposMagneticos {
public:
    /**
     * @brief Inicializa os campos magnéticos com valores específicos
     * @param intensidadeToroidal Intensidade do campo toroidal em Tesla (T)
     * @param intensidadePoloidal Intensidade do campo poloidal em Tesla (T)
     * @throw std::invalid_argument Se alguma intensidade for negativa
     */
    void inicializar(double intensidadeToroidal, double intensidadePoloidal);

    /**
     * @brief Aplica os efeitos dos campos magnéticos no plasma
     * @param plasma Referência ao objeto Plasma a ser modificado
     * @param deltaTempo Intervalo de tempo da simulação em segundos
     * 
     * Atualiza o estado do plasma considerando os efeitos combinados
     * dos campos magnéticos no confinamento e estabilidade.
     */
    void aplicar(Plasma& plasma, double deltaTempo) const;

    // Getters
    double getCampoToroidal() const noexcept { return campoToroidal; }
    double getCampoPoloidal() const noexcept { return campoPoloidal; }

private:
    double campoToroidal; ///< Intensidade do campo toroidal em Tesla (T)
    double campoPoloidal; ///< Intensidade do campo poloidal em Tesla (T)

    /**
     * @brief Calcula o parâmetro de confinamento magnético
     * @return Fator de confinamento (adimensional)
     * 
     * Calcula um fator que representa a eficácia do confinamento
     * baseado na configuração dos campos magnéticos.
     */
    double calcularFatorConfinamento() const noexcept;
};

#endif // TOKAMAK_SIM_CAMPOS_MAGNETICOS_HPP