class Wd:
    def __init__(self, wd):
        self.__wd = wd
    
    @property
    def wd(self):
        return self.__wd

class Ln:
    def __init__(self, ln):
        self.ln = ln
    
    @property
    def ld(self):
        return self.__ln
    

class Rect(Wd, Ln):
    def pl(self):
        return self.wd * self.ln

    def pr(self):
        return 2 * (self.wd + self.ln)

p = Rect(6, 7)
p.wd()
p.ld()
p.pl()
p.pr()