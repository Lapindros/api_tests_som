from orders.config.stages import get_stage

STAGE_URL = get_stage()


class Endpoints:
    create_order = f'{STAGE_URL}/api/orders'
