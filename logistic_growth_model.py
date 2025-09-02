import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

class LogisticGrowthModel:
    def __init__(self, P0, r, K, t_max=50):
        """
        Modelo Logístico de Crescimento Populacional.

        Parâmetros
        ----------
        P0 : float
            População inicial no tempo t = 0.
        r : float
            Taxa intrínseca de crescimento da população.
        K : float
            Capacidade de suporte do ambiente (valor máximo da população).
        t_max : float, opcional (default=50)
            Tempo máximo da simulação.
        """
        self.P0 = P0
        self.r = r
        self.K = K
        self.t_max = t_max
        self.solution = None

    def model(self, t, P):
        """
        Equação diferencial do modelo logístico.

        dP/dt = r * P * (1 - P/K)

        Parâmetros
        ----------
        t : float
            Tempo.
        P : float
            População no instante t.

        Retorna
        -------
        dP_dt : float
            Derivada da população em relação ao tempo.
        """
        return self.r * P * (1 - P/self.K)

    def run(self):
        """
        Executa a simulação numérica do modelo logístico.

        Usa o método `solve_ivp` (Runge-Kutta adaptativo) para resolver
        a equação diferencial no intervalo [0, t_max].

        Retorna
        -------
        solution : tuple of (numpy.ndarray, numpy.ndarray)
            Vetores contendo o tempo e os valores da população simulada.
        """
        t_eval = np.linspace(0, self.t_max, 500)
        sol = solve_ivp(self.model, [0, self.t_max], [self.P0], t_eval=t_eval)
        self.solution = (sol.t, sol.y[0])
        return self.solution

    def plot(self):
        """
        Gera um gráfico da dinâmica populacional ao longo do tempo.

        O gráfico segue um estilo clean, adequado para publicação científica,
        destacando a curva do crescimento logístico.
        """
        if self.solution is None:
            raise ValueError("Rode o modelo com .run() antes de plotar.")

        t, P = self.solution

        # Estilo clean, digno de artigo científico
        plt.figure(figsize=(6, 4))
        plt.plot(t, P, linewidth=2.2, color="navy", label=f"$r={self.r}, K={self.K}$")
        plt.axhline(self.K, color="red", linestyle="--", linewidth=1.2, label="Capacidade de suporte (K)")

        # Rótulos e título
        plt.xlabel("Tempo", fontsize=12)
        plt.ylabel("População", fontsize=12)
        plt.title("Modelo Logístico de Crescimento Populacional", fontsize=14)

        # Ajustes de estilo
        plt.legend(frameon=False, fontsize=10)
        plt.grid(True, which="both", linestyle="--", alpha=0.5)
        plt.tight_layout()
        plt.show()
