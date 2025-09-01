# Conta Bancária - POO

## Objetivo
Este projeto implementa uma classe simples `ContaBancaria` para praticar conceitos básicos de Programação Orientada a Objetos (POO) em Python.

## Como Executar
1. Certifique-se de ter Python instalado no seu computador
2. Clone ou baixe este repositório
3. Execute o arquivo `conta.py`:
   ```bash
   python conta.py
   ```

## Exemplo de Saída
```
=== Teste da Classe ContaBancaria ===

Conta criada para João Silva
Titular: João Silva | Saldo: R$ 0.00

Conta criada para Maria Santos
Titular: Maria Santos | Saldo: R$ 0.00

=== Simulando operações ===
João recebeu um depósito de R$ 1500,00
Titular: João Silva | Saldo: R$ 1500.00

Maria recebeu um depósito de R$ 2300,50
Titular: Maria Santos | Saldo: R$ 2300.50

=== Teste concluído ===
```

## Estrutura da Classe
- **Atributos:**
  - `titular`: Nome do titular da conta
  - `saldo`: Saldo atual da conta (inicia em 0)
- **Métodos:**
  - `exibir_saldo()`: Mostra o titular e saldo atual da conta
