class SessionService:
    current_user = None
    token = None

    @classmethod
    def start_session(cls, user_data, token):
        cls.current_user = user_data
        cls.token = token

    @classmethod
    def end_session(cls):
        cls.current_user = None
        cls.token = None

    @classmethod
    def is_logged_in(cls):
        return cls.current_user is not None

    @classmethod
    def get_role(cls):
        if cls.current_user:
            return cls.current_user.get("rol")
        return None

    @classmethod
    def get_name(cls):
        if cls.current_user:
            return cls.current_user.get("nombre")
        return ""
