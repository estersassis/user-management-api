class UserNotFoundError(Exception):
    message = "Usuário não encontrado."
    code = 404


class UserAlreadyExistsError(Exception):
    message = "Usuário já existe."
    code = 400
