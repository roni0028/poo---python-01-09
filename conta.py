class ContaBancaria:
    """
    Classe que representa uma conta bancária simples.
    
    Atributos:
        titular (str): Nome do titular da conta
        saldo (float): Saldo atual da conta (inicia em 0)
    """
    
    def __init__(self, titular):
        """
        Inicializa uma nova conta bancária.
        
        Args:
            titular (str): Nome do titular da conta
        """
        self.titular = titular
        self.saldo = 0.0
    
    def exibir_saldo(self):
        """
        Exibe o titular da conta e o saldo atual.
        
        Returns:
            str: String formatada com informações da conta
        """
        return f"Titular: {self.titular} | Saldo: R$ {self.saldo:.2f}"


# Teste simples para demonstrar o funcionamento da classe
if __name__ == "__main__":
    print("=== Teste da Classe ContaBancaria ===\n")
    
    # Criando uma conta para João
    conta_joao = ContaBancaria("João Silva")
    print("Conta criada para João Silva")
    print(conta_joao.exibir_saldo())
    print()
    
    # Criando uma conta para Maria
    conta_maria = ContaBancaria("Maria Santos")
    print("Conta criada para Maria Santos")
    print(conta_maria.exibir_saldo())
    print()
    
    # Simulando algumas operações (apenas para demonstração)
    print("=== Simulando operações ===")
    conta_joao.saldo = 1500.00
    print("João recebeu um depósito de R$ 1500,00")
    print(conta_joao.exibir_saldo())
    print()
    
    conta_maria.saldo = 2300.50
    print("Maria recebeu um depósito de R$ 2300,50")
    print(conta_maria.exibir_saldo())
    print()
    
    print("=== Teste concluído ===")
