import urllib.request
import urllib.error
import json

class APIClient:
    BASE_URL = "http://localhost:5000"
    token = None

    @classmethod
    def set_token(cls, token):
        cls.token = token

    @classmethod
    def clear_token(cls):
        cls.token = None

    @classmethod
    def _request(cls, method, path, data=None):
        url = f"{cls.BASE_URL}/{path.lstrip('/')}"
        
        req_data = None
        if data is not None:
            req_data = json.dumps(data).encode('utf-8')
            
        req = urllib.request.Request(url, data=req_data, method=method)
        req.add_header('Content-Type', 'application/json; charset=utf-8')
        
        if cls.token:
            req.add_header('Authorization', f"Bearer {cls.token}")
            
        try:
            with urllib.request.urlopen(req) as response:
                res_bytes = response.read()
                if not res_bytes:
                    return {"success": True, "message": "Respuesta vacía"}
                return json.loads(res_bytes.decode('utf-8'))
        except urllib.error.HTTPError as e:
            try:
                res_bytes = e.read()
                return json.loads(res_bytes.decode('utf-8'))
            except Exception:
                return {"success": False, "message": f"Error HTTP {e.code}: {e.reason}"}
        except Exception as e:
            return {"success": False, "message": f"Error de conexión: {str(e)}"}

    @classmethod
    def get(cls, path):
        return cls._request("GET", path)

    @classmethod
    def post(cls, path, data):
        return cls._request("POST", path, data)

    @classmethod
    def put(cls, path, data):
        return cls._request("PUT", path, data)

    @classmethod
    def delete(cls, path):
        return cls._request("DELETE", path)
