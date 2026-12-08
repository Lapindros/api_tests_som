from users.config.stages import get_stage

STAGE_URL = get_stage()


class Endpoints:
    register = f'{STAGE_URL}/auth/register'
    login = f'{STAGE_URL}/auth/login'
    user = f'{STAGE_URL}/auth/user'
