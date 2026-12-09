class OneSideEquation:
    def __init__(self, parsed_left, parsed_right):
        self.left = parsed_left
        self.right = parsed_right

    def siding(self):
        for num in self.left["numbers"][:]:
            self.right["numbers"].append(-num)
            self.left["numbers"].remove(num)

        for var, coef, exps in zip(self.right["variables"], self.right["coeficients"], self.right["exponents"]):
            if var in self.left["variables"]:
                ind = self.left["variables"].index(var)
                self.left["coeficients"][ind] -= coef
            else:
                self.left["variables"].append(var)
                self.left["coeficients"].append(-coef)
                self.left["exponents"].append(exps)

        self.right["variables"].clear()
        self.right["coeficients"].clear()
        self.right["exponents"].clear()

        kept = [(v, c, e) for v, c, e in zip(self.left["variables"], self.left["coeficients"], self.left["exponents"]) if c != 0.0]
        self.left["variables"] = [v for v, c, e in kept]
        self.left["coeficients"] = [c for v, c, e in kept]
        self.left["exponents"] = [e for v, c, e in kept]


    def get_sided_equation(self):
        return {"numbers" : sum(self.right["numbers"]), 
                "variables" : self.left["variables"],
                "coeficients" : self.left["coeficients"],
                "exponents" : self.left["exponents"]
                }


    