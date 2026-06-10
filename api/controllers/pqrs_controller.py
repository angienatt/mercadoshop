from api.models.pqrs_model import PQRSModel
from api.models.hilo_pqrs_model import HiloPQRSModel

class PQRSController:
    @staticmethod
    def get_all():
        return PQRSModel.get_all()

    @staticmethod
    def get_by_id(pqrs_id):
        pqrs = PQRSModel.get_by_id(pqrs_id)
        if not pqrs:
            return {"success": False, "message": "Ticket PQRS no encontrado."}
        hilo = HiloPQRSModel.get_by_pqrs(pqrs_id)
        pqrs['hilo'] = hilo
        return {"success": True, "data": pqrs}

    @staticmethod
    def get_by_cliente(cliente_id):
        return PQRSModel.get_by_cliente(cliente_id)

    @staticmethod
    def get_by_tienda(tienda_id):
        return PQRSModel.get_by_tienda(tienda_id)

    @staticmethod
    def create(cliente_id, tienda_id, asunto, mensaje_inicial):
        if not tienda_id or not asunto or not mensaje_inicial:
            return {"success": False, "message": "Faltan campos obligatorios."}
        try:
            # 1. Crear PQRS
            pqrs_id = PQRSModel.create(cliente_id, tienda_id, asunto)
            # 2. Insertar mensaje inicial en el hilo (Remitente = 'Cliente')
            HiloPQRSModel.create_message(pqrs_id, 'Cliente', cliente_id, mensaje_inicial)
            return {"success": True, "message": "PQRS creada exitosamente.", "id": pqrs_id}
        except Exception as e:
            return {"success": False, "message": f"Error al crear PQRS: {str(e)}"}

    @staticmethod
    def add_reply(pqrs_id, remitente_type, remitente_id, mensaje):
        if not mensaje or not remitente_type or not remitente_id:
            return {"success": False, "message": "El mensaje y el remitente son obligatorios."}
        try:
            existing = PQRSModel.get_by_id(pqrs_id)
            if not existing:
                return {"success": False, "message": "Ticket PQRS no encontrado."}
            if existing['cEstado'] == 'Cerrado':
                return {"success": False, "message": "No se puede responder a una PQRS cerrada."}
                
            # Insertar mensaje
            HiloPQRSModel.create_message(pqrs_id, remitente_type, remitente_id, mensaje)
            return {"success": True, "message": "Respuesta enviada exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al responder PQRS: {str(e)}"}

    @staticmethod
    def close_pqrs(pqrs_id):
        try:
            existing = PQRSModel.get_by_id(pqrs_id)
            if not existing:
                return {"success": False, "message": "Ticket PQRS no encontrado."}
            PQRSModel.update_status(pqrs_id, 'Cerrado')
            return {"success": True, "message": "PQRS cerrada exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al cerrar PQRS: {str(e)}"}
