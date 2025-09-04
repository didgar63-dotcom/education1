from dataclasses import dataclass
from datetime import date, timedelta
@dataclass
class CardState:
    ease:float=2.5; interval_days:int=0; reps:int=0; lapses:int=0; due_date:date=date.today()
def sm2_review(card:CardState, quality:int)->CardState:
    if quality<3:
        card.reps=0; card.lapses+=1; card.interval_days=1
    else:
        if card.reps==0: card.interval_days=1
        elif card.reps==1: card.interval_days=6
        else: card.interval_days=int(round(card.interval_days*card.ease))
        card.ease=card.ease+(0.1-(5-quality)*(0.08+(5-quality)*0.02))
        if card.ease<1.3: card.ease=1.3
        card.reps+=1
    card.due_date = date.today() + timedelta(days=card.interval_days)
    return card
