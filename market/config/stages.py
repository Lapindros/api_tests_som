import os

stages = {
    'dev/development': 'http://',
    'release': 'https://',
    'stage': ''
}


def get_stage():
    stage_key = os.getenv('STAGE')
    return stages[stage_key]