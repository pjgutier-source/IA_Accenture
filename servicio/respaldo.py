"""Respaldo explicito y visible cuando el modelo real no esta disponible."""

from servicio import config
from servicio.cadena import ModeloSimulado

CLIENTE_INTEGRADO = False


class ModeloNoDisponible(Exception):
    """El modelo real no puede usarse y no hay permiso de respaldo."""


class ModeloReal:
    """Pieza real: llama a Gemini. Aun sin cliente integrado."""

    nombre = "real"

    def motivo_no_disponible(self):
        if not config.modelo_configurado():
            return "falta GEMINI_API_KEY"
        if not CLIENTE_INTEGRADO:
            return "el cliente de Gemini aun no esta integrado"
        return ""

    def generar(self, prompt):
        motivo = self.motivo_no_disponible()
        if motivo:
            raise ModeloNoDisponible(motivo)
        raise NotImplementedError("integracion con Gemini pendiente")


class ModeloRespaldo(ModeloSimulado):
    """Reemplazo temporal con el mismo contrato que ModeloReal."""

    nombre = "respaldo"


def elegir_modelo():
    """Devuelve el modelo a usar o falla si falta el real sin permiso."""
    pedido = config.modelo_pedido()
    if pedido == "simulado":
        return ModeloSimulado()
    if pedido != "real":
        raise ModeloNoDisponible(f"modelo desconocido: {pedido}")
    real = ModeloReal()
    motivo = real.motivo_no_disponible()
    if not motivo:
        return real
    if config.respaldo_permitido():
        return ModeloRespaldo()
    raise ModeloNoDisponible(motivo)
