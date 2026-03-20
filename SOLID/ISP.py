from abc import ABC, abstractmethod

# Una interfaz "gorda" que obliga a implementar métodos
# que no tienen sentido para todas las clases.

class TrabajadorMAL(ABC):
    @abstractmethod
    def trabajar(self): pass

    @abstractmethod
    def comer(self): pass

    @abstractmethod
    def dormir(self): pass

class HumanoMAL(TrabajadorMAL):
    def trabajar(self): return "El humano trabaja."
    def comer(self):    return "El humano come."
    def dormir(self):   return "El humano duerme."

class RobotMAL(TrabajadorMAL):
    def trabajar(self): return "El robot trabaja."
    def comer(self):
        # Un robot no come → forzado a implementar algo sin sentido
        raise NotImplementedError("¡Los robots no comen!")
    def dormir(self):
        # Un robot no duerme → mismo problema
        raise NotImplementedError("¡Los robots no duermen!")

# Solución: Dividir la interfaz grande en interfaces pequeñas
# y específicas. Cada clase solo implementa lo que necesita.

class Trabajable(ABC):
    """Interfaz para todo lo que puede trabajar."""

    @abstractmethod
    def trabajar(self) -> str:
        pass

class Alimentable(ABC):
    """Interfaz solo para seres que necesitan alimentarse."""

    @abstractmethod
    def comer(self) -> str:
        pass

class Descansable(ABC):
    """Interfaz solo para seres que necesitan descansar."""

    @abstractmethod
    def dormir(self) -> str:
        pass

class Recargable(ABC):
    """Interfaz solo para máquinas que necesitan recargarse."""

    @abstractmethod
    def recargar(self) -> str:
        pass


#Humano implementa SOLO las interfaces que le corresponden
class Humano(Trabajable, Alimentable, Descansable):
    def __init__(self, nombre: str):
        self.nombre = nombre

    def trabajar(self) -> str:
        return f"{self.nombre} está trabajando con creatividad."

    def comer(self) -> str:
        return f"{self.nombre} está comiendo su almuerzo."

    def dormir(self) -> str:
        return f"{self.nombre} está durmiendo 8 horas."


# Robot implementa SOLO las interfaces que le corresponden
class Robot(Trabajable, Recargable):
    def __init__(self, modelo: str):
        self.modelo = modelo

    def trabajar(self) -> str:
        return f"Robot {self.modelo} ejecutando tareas automáticas."

    def recargar(self) -> str:
        return f"Robot {self.modelo} recargando batería al 100%."


#Un freelancer también puede trabajar, comer, pero no duerme en la oficina
class Freelancer(Trabajable, Alimentable):
    def __init__(self, nombre: str):
        self.nombre = nombre

    def trabajar(self) -> str:
        return f"{self.nombre} trabaja desde casa de forma remota."

    def comer(self) -> str:
        return f"{self.nombre} come mientras trabaja."


def ejecutar_trabajo(trabajador: Trabajable):
    """Solo necesita saber que puede trabajar."""
    print(f"  → {trabajador.trabajar()}")

def alimentar(ser: Alimentable):
    """Solo interactúa con seres que comen."""
    print(f"  → {ser.comer()}")

def recargar_maquina(maquina: Recargable):
    """Solo interactúa con máquinas recargables."""
    print(f"  → {maquina.recargar()}")


#  DEMO
if __name__ == "__main__":
    print("=" * 55)
    print("  INTERFACE SEGREGATION PRINCIPLE (ISP)")
    print("=" * 55)

    ana      = Humano("Ana")
    robot_x  = Robot("RX-500")
    carlos   = Freelancer("Carlos")

    print("\n Todos pueden trabajar:")
    for trabajador in [ana, robot_x, carlos]:
        ejecutar_trabajo(trabajador)

    print("\n Solo los que pueden comer:")
    for ser in [ana, carlos]:
        alimentar(ser)

    print("\n Solo las máquinas se recargan:")
    recargar_maquina(robot_x)

    print("\n ISP respetado: ninguna clase está forzada a")
    print("   implementar métodos que no le corresponden.")