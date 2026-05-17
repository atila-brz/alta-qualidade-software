from Architecture.src.old.models.pedido import Pedido
from Architecture.src.old.services.pedido_service import PedidoService


class PedidoController:
    """Classe de controlador para gerenciar a logica de negocios dos pedidos."""

    def __init__(self, service: PedidoService):
        self.service = service

    def adicionar_pedido(self, pedido: Pedido):
        self.service.adicionar_pedido(pedido)

    def processar_pedidos(self):
        self.service.processar_pedidos()
