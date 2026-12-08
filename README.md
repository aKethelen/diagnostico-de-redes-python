# Diagnóstico de Redes com Python

## Sobre o projeto

Aplicação de linha de comando desenvolvida em Python para realizar testes básicos de conectividade de rede utilizando o comando `ping`.

O projeto foi criado como parte dos meus estudos em Redes de Computadores, Infraestrutura de TI e Cibersegurança, com o objetivo de aplicar conceitos de programação e diagnóstico de redes.

## Funcionalidades

- Receber um endereço IP ou domínio informado pelo usuário.
- Identificar o sistema operacional.
- Executar quatro solicitações de ping.
- Exibir as respostas do comando.
- Informar se o teste foi concluído com sucesso.
- Tratar erros de tempo limite e ausência do comando ping.

## Tecnologias utilizadas

- Python 3
- Visual Studio Code
- Biblioteca `subprocess`
- Biblioteca `platform`
- Protocolo ICMP
- Git e GitHub

## Como executar

**1.** Instale o Python 3.

**2.** Clone o repositório ou baixe os arquivos.

**3.** Abra a pasta do projeto no terminal.

**4.** Execute:

```bash
python main.py
```

**5.** Informe um IP ou domínio, por exemplo:

```text
127.0.0.1
```

O programa realizará o teste e apresentará o resultado no terminal.

## Conceitos de redes aplicados

**ICMP:** protocolo utilizado para transmitir mensagens de controle e diagnóstico em redes IP.

**Ping:** ferramenta utilizada para testar a resposta de um dispositivo por meio de mensagens ICMP.

**Latência:** tempo de ida e volta de uma comunicação, geralmente medido em milissegundos.

**Perda de pacotes:** ocorrência de solicitações sem resposta, que pode indicar diferentes condições de rede.

## Aprendizados

Durante o desenvolvimento deste projeto, pratiquei:

- Variáveis e entrada de dados em Python.
- Estruturas condicionais `if` e `else`.
- Importação de módulos.
- Execução de comandos do sistema operacional.
- Tratamento de exceções.
- Conceitos fundamentais de redes.
- Organização e documentação de projetos.

## Melhorias futuras

- Calcular a latência média automaticamente.
- Registrar resultados em arquivos CSV.
- Gerar gráficos de monitoramento.
- Criar uma interface gráfica.
- Adicionar testes automatizados.

## Autora

**Kethelen de Azevedo Fernandes**

Estudante de Redes de Computadores, com foco em Infraestrutura de TI, Python e Cibersegurança.

Projeto desenvolvido para fins educacionais.