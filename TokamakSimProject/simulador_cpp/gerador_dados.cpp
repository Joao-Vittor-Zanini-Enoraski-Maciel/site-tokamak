/**
 * @file gerador_dados.cpp
 * @brief Implementação do módulo de geração de dados da simulação tokamak
 * 
 * Contém a implementação dos métodos para exportar os parâmetros do plasma
 * em arquivos CSV formatados.
 * 
 * @author João Vittor Zanini Enoraski Maciel
 * @version 1.0
 * @date 2025-07-04
 * @copyright TokamakSimProject - MIT License
 */

#include "gerador_dados.hpp"
#include <iomanip>
#include <stdexcept>

GeradorDados::GeradorDados(const std::string& nomeArquivo) 
    : nomeArquivo(nomeArquivo + ".csv") {}

GeradorDados::~GeradorDados() {
    if (arquivoSaida.is_open()) {
        arquivoSaida.close();
    }
}

bool GeradorDados::abrirArquivo() {
    arquivoSaida.open(nomeArquivo);
    if (!arquivoSaida.is_open()) {
        return false;
    }
    
    // Configura precisão para números de ponto flutuante
    arquivoSaida << std::fixed << std::setprecision(6);
    
    escreverCabecalho();
    return true;
}

void GeradorDados::registrarDados(double tempo, double temperatura, 
                                double densidade, double pressao, 
                                double energia) {
    if (!arquivoSaida.is_open()) {
        throw std::runtime_error("Arquivo não está aberto para escrita");
    }

    arquivoSaida << tempo << ","
                << temperatura << ","
                << densidade << ","
                << pressao << ","
                << energia << "\n";
    
    // Força a escrita imediata no arquivo
    arquivoSaida.flush();
}

void GeradorDados::fecharArquivo() {
    if (arquivoSaida.is_open()) {
        arquivoSaida.close();
    }
}

bool GeradorDados::arquivoAberto() const noexcept {
    return arquivoSaida.is_open();
}

void GeradorDados::escreverCabecalho() {
    arquivoSaida << "tempo,temperatura,densidade,pressao,energia\n";
}