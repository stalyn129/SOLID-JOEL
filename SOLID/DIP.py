
from abc import ABC, abstractmethod


class EmailServiceMAL:
    def enviar(self, mensaje: str):
        print(f"[EMAIL] Enviando: {mensaje}")

class NotificadorMAL:
    def __init__(self):
        # Depende directamente de una clase concreta
        self.servicio = EmailServiceMAL()

    def notificar(self, mensaje: str):
        self.servicio.enviar(mensaje)

# ABSTRACCIÓN (el contrato que todos deben cumplir)
class ServicioNotificacion(ABC):
    """Abstracción de la que dependen tanto alto como bajo nivel."""

    @abstractmethod
    def enviar(self, destinatario: str, mensaje: str) -> None:
        pass


# MÓDULOS DE BAJO NIVEL (implementan la abstracción)
class ServicioEmail(ServicioNotificacion):
    def enviar(self, destinatario: str, mensaje: str) -> None:
        print(f"  📧 [EMAIL → {destinatario}]: {mensaje}")

class ServicioSMS(ServicioNotificacion):
    def enviar(self, destinatario: str, mensaje: str) -> None:
        print(f"  📱 [SMS → {destinatario}]: {mensaje}")

class ServicioWhatsApp(ServicioNotificacion):
    def enviar(self, destinatario: str, mensaje: str) -> None:
        print(f"  💬 [WhatsApp → {destinatario}]: {mensaje}")

class ServicioPushNotification(ServicioNotificacion):
    def enviar(self, destinatario: str, mensaje: str) -> None:
        print(f"  🔔 [PUSH → {destinatario}]: {mensaje}")


# MÓDULO DE ALTO NIVEL (depende de la abstracción, no del concreto)
class Notificador:
    """
    Módulo de alto nivel.
    Solo conoce la abstracción ServicioNotificacion,
    NO conoce Email, SMS ni WhatsApp directamente.
    """

    def __init__(self, servicio: ServicioNotificacion):
        # ✅ Depende de la abstracción → inyección de dependencia
        self.servicio = servicio

    def notificar(self, destinatario: str, mensaje: str) -> None:
        self.servicio.enviar(destinatario, mensaje)


# CASO DE USO AVANZADO: múltiples canales simultáneos
class NotificadorMultiCanal:
    """Notifica por varios canales a la vez."""

    def __init__(self, servicios: list[ServicioNotificacion]):
        self.servicios = servicios

    def notificar_todos(self, destinatario: str, mensaje: str) -> None:
        for servicio in self.servicios:
            servicio.enviar(destinatario, mensaje)


# ✅ DEMO
if __name__ == "__main__":
    print("=" * 55)
    print("  DEPENDENCY INVERSION PRINCIPLE (DIP)")
    print("=" * 55)

    # ✅ Podemos cambiar el servicio sin tocar Notificador
    print("\n Notificación por Email:")
    notificador = Notificador(ServicioEmail())
    notificador.notificar("ana@gmail.com", "Tu pedido fue confirmado.")

    print("\n Cambiamos a SMS sin modificar Notificador:")
    notificador = Notificador(ServicioSMS())
    notificador.notificar("+593999999999", "Tu pedido fue confirmado.")

    print("\n Ahora usamos WhatsApp:")
    notificador = Notificador(ServicioWhatsApp())
    notificador.notificar("Carlos", "Reunión a las 3pm.")

    print("\n Multi-canal (Email + SMS + Push simultáneos):")
    multi = NotificadorMultiCanal([
        ServicioEmail(),
        ServicioSMS(),
        ServicioPushNotification()
    ])
    multi.notificar_todos("usuario123", "¡Oferta especial disponible!")

    print("\n DIP respetado: Notificador nunca fue modificado.")
    print("   Solo se inyectaron distintas implementaciones.")