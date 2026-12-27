"""EduLab Flashcard Quiz Engine - Leitner spaced repetition."""
from dataclasses import dataclass, field

INTERVALS={1:1,2:2,3:4,4:7,5:15}  # days until next review

@dataclass
class Flashcard:
    front:str; back:str; box:int=1; correct:int=0; wrong:int=0; due_day:int=0
    def review(self,known,today):
        if known:
            self.correct+=1; self.box=min(5,self.box+1)
        else:
            self.wrong+=1; self.box=1
        self.due_day=today+INTERVALS[self.box]
        return self.box
    @property
    def accuracy(self):
        t=self.correct+self.wrong
        return round(self.correct/t*100,1) if t else 0.0

@dataclass
class Deck:
    name:str; cards:list=field(default_factory=list)
    def due(self,today): return [c for c in self.cards if c.due_day<=today]
    def mastery(self): return round(sum(c.box-1 for c in self.cards)/(4*len(self.cards))*100,1) if self.cards else 0.0

def main():
    deck=Deck("Science Basics",[
        Flashcard("Chemical symbol for gold?","Au"),Flashcard("Powerhouse of the cell?","Mitochondria"),
        Flashcard("SI unit of force?","Newton"),Flashcard("H2O is commonly called?","Water"),
        Flashcard("Planet closest to the Sun?","Mercury"),Flashcard("Gas plants absorb?","Carbon dioxide")])
    # simulated learner: knows most, misses two on day 0, learns them by day 1
    answers={0:[True,True,False,True,True,False],1:[True,True]}
    print("EduLab Flashcard Quiz Engine\n"+"="*32)
    for day in (0,1,3):
        due=deck.due(day)
        print(f"\nDay {day}: {len(due)} card(s) due")
        for i,card in enumerate(due):
            known=answers.get(day,[True]*len(due))[i] if i<len(answers.get(day,[])) else True
            card.review(known,day)
            print(f"  {'OK ' if known else 'MISS'} {card.front} -> {card.back} (box {card.box}, next day {card.due_day})")
    print(f"\nDeck mastery: {deck.mastery():.1f}%")
    for c in deck.cards: print(f"  {c.back:<16} accuracy {c.accuracy:.0f}%  box {c.box}")
    assert deck.mastery()>0

if __name__=="__main__": main()
