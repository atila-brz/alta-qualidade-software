from Architecture.src.old.models.pedido import Pedido
from Architecture.src.old.database.connection import DatabaseConnection


class PedidoRepository:
    """Classe de repositorio para armazenar e gerenciar pedidos."""

    def __init__(self, database: DatabaseConnection):
        self.database = database

    def adicionar_pedido(self, pedido: Pedido):
        self.database.pedidos.append(pedido)

    def listar_pedidos(self):
        return self.database.pedidos
