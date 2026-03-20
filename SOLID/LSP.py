
class AveMAL:
    def volar(self):
        return "Estoy volando!"

class PinguinoMAL(AveMAL):
    def volar(self):
        # Un pingüino no puede volar → viola LSP
        raise Exception("¡Los pingüinos no pueden volar!")

def hacer_volar_mal(ave: AveMAL):
    print(ave.volar())  # ¡Esto falla si le pasamos un PinguinoMAL!

from abc import ABC, abstractmethod

class Ave(ABC):
    """Clase base para todas las aves."""

    @abstractmethod
    def describir(self) -> str:
        pass

class AveVoladora(Ave):
    """Solo las aves que realmente pueden volar."""

    @abstractmethod
    def volar(self) -> str:
        pass

class AveNoVoladora(Ave):
    """Aves que no vuelan, pero pueden hacer otras cosas."""

    @abstractmethod
    def nadar(self) -> str:
        pass


class Aguila(AveVoladora):
    def describir(self) -> str:
        return "Soy un águila "

    def volar(self) -> str:
        return "Vuelo alto en las montañas."

class Loro(AveVoladora):
    def describir(self) -> str:
        return "Soy un loro"

    def volar(self) -> str:
        return "Vuelo entre los árboles del bosque."

class Pinguino(AveNoVoladora):
    def describir(self) -> str:
        return "Soy un pingüino"

    def nadar(self) -> str:
        return "Nado muy rápido en el agua fría."


def hacer_volar(ave: AveVoladora):
    """Esta función SOLO acepta aves voladoras → LSP garantizado."""
    print(f"{ave.describir()} → {ave.volar()}")

def hacer_nadar(ave: AveNoVoladora):
    """Esta función SOLO acepta aves no voladoras → LSP garantizado."""
    print(f"{ave.describir()} → {ave.nadar()}")


# DEMO
if __name__ == "__main__":
    print("=" * 55)
    print("  LISKOV SUBSTITUTION PRINCIPLE (LSP)")
    print("=" * 55)

    aves_voladoras = [Aguila(), Loro()]
    aves_no_voladoras = [Pinguino()]

    print("\n Aves que vuelan:")
    for ave in aves_voladoras:
        hacer_volar(ave)
        
    print("\n Aves que nadan:")
    for ave in aves_no_voladoras:
        hacer_nadar(ave)
        
    print("\n LSP respetado: cada subclase puede sustituir")
    print("   a su clase base sin comportamientos inesperados.")