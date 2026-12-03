class item:
    def __init__ (self,name, strengh_bonus):
        self.name = name
        self.strengh_bonus = strengh_bonus


class player:
    def __init__(self,strengh, hp, inventory ,level):
        self.strengh = strengh
        self.hp = hp
        self.inventory = inventory #inte []?
        self.level = level
  
class monster:
    def __init__(self,strengh):
        self.strengh = strengh
        pass
    