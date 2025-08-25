/**
 * @file gerador_dados.hpp
 * @brief Cabeçalho para o módulo de geração de dados da simulação tokamak
 * 
 * Contém a declaração da classe GeradorDados responsável por exportar
 * os parâmetros do plasma para arquivos CSV.
 * 
 * @author João Vittor Zanini Enoraski Maciel
 * @version 1.0
 * @date 2025-07-04
 * @copyright TokamakSimProject - MIT License
 */

#ifndef TOKAMAK_SIM_GERADOR_DADOS_HPP
#define TOKAMAK_SIM_GERADOR_DADOS_HPP

#include <fstream>
#include <string>

/**
 * @class GeradorDados
 * @brief Gerencia a exportação de dados da simulação para arquivos CSV
 * 
 * Esta classe fornece métodos para criar, escrever e fechar arquivos
 * contendo os dados da simulação do plasma em formato CSV organizado.
 */
class GeradorDados {
public:
    /**
     * @brief Constrói um novo objeto GeradorDados
     * @param nomeArquivo Nome do arquivo de saída (sem extensão)
     * 
     * O arquivo real será criado com extensão .csv quando aberto
     */
    explicit GeradorDados(const std::string& nomeArquivo);

    /**
     * @brief Destrutor que garante o fechamento do arquivo
     */
    ~GeradorDados();

    /**
     * @brief Abre/Cria o arquivo CSV para escrita
     * @return true se o arquivo foi aberto com sucesso
     * 
     * Cria o arquivo e escreve o cabeçalho CSV com os nomes das colunas
     */
    bool abrirArquivo();

    /**
     * @brief Registra uma linha de dados no arquivo
     * @param tempo Tempo atual da simulação em segundos
     * @param temperatura Temperatura do plasma em Kelvin
     * @param densidade Densidade do plasma em partículas/m³
     * @param pressao Pressão do plasma em Pascals
     * @param energia Energia do plasma em Joules
     * 
     * Os dados são escritos com precisão de 6 casas decimais
     */
    void registrarDados(double tempo, double temperatura, double densidade, 
                      double pressao, double energia);

    /**
     * @brief Fecha o arquivo de dados
     */
    void fecharArquivo();

    /**
     * @brief Verifica se o arquivo está aberto para escrita
     * @return true se o arquivo está aberto e pronto para escrita
     */
    bool arquivoAberto() const noexcept;

private:
    std::ofstream arquivoSaida; ///< Stream do arquivo de saída
    std::string nomeArquivo;    ///< Nome base do arquivo (sem extensão)

    /**
     * @brief Escreve o cabeçalho do arquivo CSV
     */
    void escreverCabecalho();
};

#endif // TOKAMAK_SIM_GERADOR_DADOS_HPP