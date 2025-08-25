# CMakeLists.txt para o módulo simulador_cpp do TokamakSimProject
# Autor: João Vittor Zanini Enoraski Maciel
# Projeto: TokamakSimProject
# Versão: 1.0

cmake_minimum_required(VERSION 3.10)
project(TokamakSimulator LANGUAGES CXX)

# Configuração básica do projeto
set(PROJECT_DESCRIPTION "Simulador de reator tokamak para estudos de fusão nuclear")
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Opções de build
option(BUILD_TESTING "Build the testing tree" OFF)
set(CMAKE_BUILD_TYPE "Release" CACHE STRING "Build type (Release or Debug)")

# Configurações específicas para modo Debug
if(CMAKE_BUILD_TYPE STREQUAL "Debug")
    add_compile_definitions(DEBUG)
    message(STATUS "Configurando build para modo Debug")
else()
    # Otimizações para modo Release
    add_compile_options(-O3 -march=native)
    message(STATUS "Configurando build para modo Release")
endif()

# Lista de fontes do projeto
set(SOURCES
    main.cpp
    plasma.cpp
    reacoes_nucleares.cpp
    campos_magneticos.cpp
    gerador_dados.cpp
)

# Lista de headers (para melhor organização no IDE)
set(HEADERS
    plasma.hpp
    reacoes_nucleares.hpp
    campos_magneticos.hpp
    gerador_dados.hpp
)

# Configuração de warnings
if(MSVC)
    add_compile_options(/W4 /WX)
else()
    add_compile_options(-Wall -Wextra -Wpedantic -Werror)
endif()

# Define o executável principal
add_executable(simulador ${SOURCES} ${HEADERS})

# Configurações de propriedades para o alvo
set_target_properties(simulador PROPERTIES
    CXX_STANDARD 17
    CXX_STANDARD_REQUIRED ON
    CXX_EXTENSIONS OFF
    OUTPUT_NAME "simulador"
    VERSION 1.0
    DESCRIPTION ${PROJECT_DESCRIPTION}
)

# Inclui diretórios (para includes locais)
target_include_directories(simulador PRIVATE
    ${CMAKE_CURRENT_SOURCE_DIR}
)

# Configurações específicas para diferentes sistemas operacionais
if(UNIX AND NOT APPLE)
    find_package(Threads REQUIRED)
    target_link_libraries(simulador PRIVATE Threads::Threads)
endif()

# Mensagem final de configuração
message(STATUS "Configuração do simulador tokamak concluída")
message(STATUS "Sistema operacional: ${CMAKE_SYSTEM}")
message(STATUS "Compilador C++: ${CMAKE_CXX_COMPILER_ID}")
message(STATUS "Versão do compilador: ${CMAKE_CXX_COMPILER_VERSION}")