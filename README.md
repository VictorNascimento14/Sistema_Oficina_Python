# Sistema de Gerenciamento de Oficina

## Descrição

Este projeto é um sistema simples de gerenciamento de oficina desenvolvido para um trabalho universitário em Python. Ele permite o cadastro, listagem, busca, atualização e remoção de veículos, serviços e orçamentos, além de gerenciar informações de clientes associadas aos veículos.

## Funcionalidades

O sistema oferece as seguintes funcionalidades principais, acessíveis através de menus interativos:

*   **Gerenciamento de Veículos:**
  *   Cadastrar novos veículos (com validação de placa e ano).
  *   Listar todos os veículos cadastrados.
  *   Buscar veículos por cliente ou placa.
  *   Atualizar informações de veículos existentes.
  *   Remover veículos.

*   **Gerenciamento de Serviços:**
  *   Cadastrar novos serviços (com nome, valor e tempo estimado).
  *   Listar todos os serviços disponíveis.
  *   Buscar serviços por nome.
  *   Atualizar informações de serviços.
  *   Remover serviços.

*   **Gerenciamento de Orçamentos:**
  *   Cadastrar orçamentos para veículos, associando múltiplos serviços.
  *   Listar todos os orçamentos cadastrados.
  *   Buscar orçamentos por cliente ou placa.
  *   Atualizar orçamentos (adicionar/remover serviços).
  *   Remover orçamentos.

## Como Usar

Para executar o sistema, siga os passos abaixo:

1.  **Clone o repositório:**

    ```bash
    git clone https://github.com/VictorNascimento14/Sistema_Oficina_Python.git
    ```

2.  **Navegue até o diretório do projeto:**

    ```bash
    cd Sistema_Oficina_Python
    ```

3.  **Execute o script Python:**

    ```bash
    python3 Sistema_Oficina.py
    ```

    O sistema apresentará um menu principal com as opções de gerenciamento.

## Tecnologias Utilizadas

*   **Python 3**

## Autor

*   **Victor José Nascimento da Silva**
  *   Universidade: Estácio

## Licença

Este projeto está licenciado sob a licença [MIT License](LICENSE).