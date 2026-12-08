import os

stages = {
    'dev': 'https://stellarburgers.education-services.ru/api'
}


def get_stage():
    stage_key = os.getenv('STAGE', 'dev').lower()
    return stages[stage_key]
