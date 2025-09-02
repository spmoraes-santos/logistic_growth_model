from logistic_growth_model import LogisticGrowthModel

def main():
    print("=== Simulação de Modelo Populacional Logístico ===")

    # Inputs do usuário
    P0 = float(input("Digite a população inicial (P0): "))
    r = float(input("Digite a taxa de crescimento (r): "))
    K = float(input("Digite a capacidade de suporte (K): "))
    t_max = float(input("Digite o tempo máximo da simulação: "))

    # Criar e rodar o modelo
    modelo = LogisticGrowthModel(P0, r, K, t_max)
    modelo.run()
    modelo.plot()

if __name__ == "__main__":
    main()
