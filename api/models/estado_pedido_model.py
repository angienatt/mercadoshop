from api.database.connection import execute_query

class EstadoPedidoModel:
    @staticmethod
    def get_all():
        return execute_query("SELECT * FROM TEstadoPedido")

    @staticmethod
    def get_by_id(est_id):
        return execute_query("SELECT * FROM TEstadoPedido WHERE nEstadoPedidoID = %s", (est_id,), fetchall=False)

    @staticmethod
    def create(nombre):
        return execute_query("INSERT INTO TEstadoPedido (cNombre) VALUES (%s)", (nombre,))

    @staticmethod
    def update(est_id, nombre):
        return execute_query("UPDATE TEstadoPedido SET cNombre = %s WHERE nEstadoPedidoID = %s", (nombre, est_id))

    @staticmethod
    def delete(est_id):
        return execute_query("DELETE FROM TEstadoPedido WHERE nEstadoPedidoID = %s", (est_id,))
