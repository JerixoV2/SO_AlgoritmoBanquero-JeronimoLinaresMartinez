import time
import random

class Intersection:

    def __init__(self):

        # contadores por carril
        self.carriles = {
            "H_LR": 0,
            "H_RL": 0,
            "V_TB": 0,
            "V_BT": 0
        }

        self.max_horizontal = 50
        self.max_vertical = 30

        self.semaforos = {
            "H_LR": "ROJO",
            "H_RL": "ROJO",
            "V_TB": "ROJO",
            "V_BT": "ROJO"
        }

    def total_horizontal(self):
        return self.carriles["H_LR"] + self.carriles["H_RL"]

    def total_vertical(self):
        return self.carriles["V_TB"] + self.carriles["V_BT"]

    def print_state(self):

        print("\nEstado de semáforos")

        for k, v in self.semaforos.items():
            print(k, ":", v)

        print("\nRegistro de carros por carril")

        for k, v in self.carriles.items():
            print(k, ":", v)

        print("\nTotales")
        print("Horizontal:", self.total_horizontal(), "/ 50")
        print("Vertical:", self.total_vertical(), "/ 30")

        print("-" * 40)


    def fase_horizontal(self):

        self.semaforos["H_LR"] = "VERDE"
        self.semaforos["H_RL"] = "VERDE"
        self.semaforos["V_TB"] = "ROJO"
        self.semaforos["V_BT"] = "ROJO"

        print("\nFASE HORIZONTAL")

        remaining = self.max_horizontal - self.total_horizontal()

        carros = min(10, remaining)

        # distribución aleatoria
        carril1 = random.randint(0, carros)
        carril2 = carros - carril1

        self.carriles["H_LR"] += carril1
        self.carriles["H_RL"] += carril2

        print("Pasaron", carril1, "carros por H_LR")
        print("Pasaron", carril2, "carros por H_RL")

        self.print_state()

        time.sleep(2)


    def fase_vertical(self):

        self.semaforos["H_LR"] = "ROJO"
        self.semaforos["H_RL"] = "ROJO"
        self.semaforos["V_TB"] = "VERDE"
        self.semaforos["V_BT"] = "VERDE"

        print("\nFASE VERTICAL")

        remaining = self.max_vertical - self.total_vertical()

        carros = min(10, remaining)

        carril1 = random.randint(0, carros)
        carril2 = carros - carril1

        self.carriles["V_TB"] += carril1
        self.carriles["V_BT"] += carril2

        print("Pasaron", carril1, "carros por V_TB")
        print("Pasaron", carril2, "carros por V_BT")

        self.print_state()

        time.sleep(2)


    def run(self):

        while True:

            if self.total_horizontal() < self.max_horizontal:
                self.fase_horizontal()

            if self.total_vertical() < self.max_vertical:
                self.fase_vertical()

            if self.total_horizontal() >= 50 and self.total_vertical() >= 30:
                print("\nSimulación terminada")
                break


if __name__ == "__main__":

    sim = Intersection()
    sim.run()
