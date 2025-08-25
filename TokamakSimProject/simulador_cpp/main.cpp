/**
 * @file main.cpp
 * @brief Programa principal da simulação tokamak
 * 
 * Orquestra a simulação do plasma, campos magnéticos e reações nucleares
 * em um reator tokamak, salvando os dados para análise posterior.
 * 
 * @author João Vittor Zanini Enoraski Maciel
 * @version 1.0
 * @date 2025-07-04
 * @copyright TokamakSimProject - MIT License
 * 
 * @compilation 
 *   mkdir build && cd build
 *   cmake .. && make
 *   ./TokamakSimulator
 * 
 * @output
 *   Gera arquivo 'dados_simulacao.csv' com os resultados
 */

#include <iostream>
#include <chrono>
#include "plasma.hpp"
#include "reacoes_nucleares.hpp"
#include "campos_magneticos.hpp"
#include "gerador_dados.hpp"

// Constantes da simulação
const double TEMPO_SIMULACAO = 86400;      // Tempo total (s)
const double PASSO_TEMPORAL = 0.1;         // Delta t (s)
const int PASSOS_TOTAIS = static_cast<int>(TEMPO_SIMULACAO / PASSO_TEMPORAL);

// Parâmetros iniciais do plasma
const double TEMPERATURA_INICIAL = 1.0e8;  // 100 milhões de Kelvin (~10 keV)
const double DENSIDADE_INICIAL = 1.0e20;   // 1e20 partículas/m³ (típico para tokamaks)
const double ENERGIA_INICIAL = 1.5e6;      // Energia inicial (J)

// Configuração dos campos magnéticos
const double CAMPO_TOROIDAL = 5.0;         // 5 Tesla (campo principal)
const double CAMPO_POLOIDAL = 1.0;         // 1 Tesla (campo vertical)

int main() {
    try {
        // Inicializa componentes da simulação
        std::cout << "Iniciando simulacao tokamak...\n";
        
        Plasma plasma(TEMPERATURA_INICIAL, DENSIDADE_INICIAL, ENERGIA_INICIAL);
        CamposMagneticos campos;
        campos.inicializar(CAMPO_TOROIDAL, CAMPO_POLOIDAL);
        
        GeradorDados gerador("dados_simulacao");
        if (!gerador.abrirArquivo()) {
            throw std::runtime_error("Falha ao criar arquivo de dados");
        }

        std::cout << "Parametros iniciais:\n"
                  << "- Temperatura: " << plasma.getTemperatura() << " K\n"
                  << "- Densidade: " << plasma.getDensidade() << " part/m³\n"
                  << "- Campo toroidal: " << campos.getCampoToroidal() << " T\n"
                  << "- Campo poloidal: " << campos.getCampoPoloidal() << " T\n";

        // Loop principal de simulação
        auto inicio = std::chrono::high_resolution_clock::now();
        
        for (int passo = 0; passo < PASSOS_TOTAIS; ++passo) {
            const double tempo_atual = passo * PASSO_TEMPORAL;

            // 1. Aplica efeitos dos campos magnéticos
            campos.aplicar(plasma, PASSO_TEMPORAL);

            // 2. Calcula reações nucleares e atualiza plasma
            ReacoesNucleares::atualizar(plasma, PASSO_TEMPORAL);

            // 3. Registra dados do estado atual
            gerador.registrarDados(
                tempo_atual,
                plasma.getTemperatura(),
                plasma.getDensidade(),
                plasma.getPressao(),
                plasma.getEnergia()
            );

            // 4. Verifica condições de instabilidade
            if (plasma.check_instabilidade()) {
                std::cout << "\nALERTA: Instabilidade detectada no passo " 
                          << passo << " - terminando simulacao\n";
                break;
            }

            // Exibe progresso a cada 10%
            if (passo % (PASSOS_TOTAIS/10) == 0) {
                std::cout << "Progresso: " << (passo * 100 / PASSOS_TOTAIS) 
                          << "% - Tempo: " << tempo_atual << "s\n";
            }
        }

        // Finalização
        auto fim = std::chrono::high_resolution_clock::now();
        auto duracao = std::chrono::duration_cast<std::chrono::milliseconds>(fim - inicio);
        
        std::cout << "\nSimulacao concluida com sucesso!\n"
                  << "Tempo de execucao: " << duracao.count() << " ms\n"
                  << "Dados salvos em: dados_simulacao.csv\n";

        gerador.fecharArquivo();
        return 0;

    } catch (const std::exception& e) {
        std::cerr << "\nERRO: " << e.what() << "\n";
        return 1;
    }
}