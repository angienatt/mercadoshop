from api.database.connection import execute_query

class TransaccionPasarelaModel:
    @staticmethod
    def get_by_pedido(pedido_id):
        return execute_query("SELECT * FROM TTransaccionPasarela WHERE nPedidoFK = %s", (pedido_id,))

    @staticmethod
    def create(pedido_id, metodo_pago, estado):
        return execute_query("INSERT INTO TTransaccionPasarela (nPedidoFK, cMetodoPago, cEstado) VALUES (%s, %s, %s)", 
                             (pedido_id, metodo_pago, estado))

    @staticmethod
    def update_status(transaccion_id, estado):
        return execute_query("UPDATE TTransaccionPasarela SET cEstado = %s WHERE nTransaccionID = %s", 
                             (estado, transaccion_id))
