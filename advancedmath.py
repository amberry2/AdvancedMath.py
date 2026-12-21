# https://www.w3schools.com/python/python_ref_exceptions.asp

class probtable:
    def __init__(self, endnum=10, operator="+"):
        self.endnum = endnum
        self.operator = operator
        validops = ["+", "-", "/", "//", "%", "*", "**"]
        returnstring = ""

        if not operator in validops:
            raise ValueError('Parmeter "operator" must be +, -, /, //, %, * or **.')

        xarray = []
        yarray = []

        mainarrays = []
        outcomes = []

        for i in range(1, endnum+1):
            xarray.append(i)
            yarray.append(i)
    
        for y in yarray:
            mainarrays.append([])

            for x in xarray:
                currarray = mainarrays[len(mainarrays)-1]
                evalstr = str(y) + operator + str(x)
                currarray.append(eval(evalstr))

        for number in yarray:
            index = int(number)-1
            join = mainarrays[index]
            yarray[index] = str(number) + " | " + str(join)
        
        xformatarray = str(xarray)
        xformatarray = xformatarray.replace("[", "")
        xformatarray = xformatarray.replace("]", "")
        xformatarray = xformatarray.replace(" ", "")
        xformatarray = xformatarray.replace(",", " ")

        yformatarray = str(yarray)
        yformatarray = yformatarray.replace("[", "")
        yformatarray = yformatarray.replace("]", "")
        yformatarray = yformatarray.replace("', ", "\n")
        yformatarray = yformatarray.replace("'", "")
        yformatarray = yformatarray.replace(", ", " ")

        returnstring = f"""
{operator} | {xformatarray}
{yformatarray}
    """
        for arr in mainarrays:
            for outcome in arr:
                outcomes.append(outcome)

        self.table = returnstring
        self.outcomes = outcomes

    def P(self, *args, mode="b"):

        validmodes = ["b", "l"]
        outcomes = self.outcomes   
        poss = 0

        for number in args:
            if mode == "b":
                amount = outcomes.count(number)
                if amount >= 1 and poss == 0:
                    poss = 1
                poss = poss*outcomes.count(number)/len(outcomes)
                
            elif mode == "l":
                poss = poss+outcomes.count(number)/len(outcomes)

        return poss

    def __add__(self, other):
        if isinstance(other, probtable):
            return probtable(self.endnum + other.endnum, self.operator)
        else:
            result = probtable(self.endnum, self.operator)
            result.outcomes.append(other)
            return result

#######################################################################################################
#######################################################################################################
#######################################################################################################     

def graph(y:str="x", start=-10, end=10, printcord=False):
    """
Draws a graph with the provided y val.
    """
    import turtle
    draw = turtle.Turtle()

    import math
    mathfuncs = dir(math)

    y = y.replace("math.", "")
    y = y.lower()

    for function in mathfuncs:
        if str(function) in y:
            funcstr = str(function)
            y = y.replace(f"{funcstr}(", f"math.{funcstr}(")

    draw.speed(0)

    draw.fd(end*25)
    draw.bk(end*25*2)
    
    for i in range(start, end):
        draw.right(90)
        draw.fd(5)
        draw.bk(10)

        draw.fd(5)
        draw.left(90)

        draw.fd(25)

    # Draw final x axis little line

    draw.right(90)
    draw.fd(5)
    draw.bk(10)

    draw.fd(5)
    draw.left(90)

    # Draw Y axis, start at y -10

    draw.bk(end*25)
    draw.left(90)
    draw.fd(end*25)
    draw.bk(end*25*2)
    
    for i in range(start, end):
        draw.right(90)
        draw.fd(5)
        draw.bk(10)

        draw.fd(5)
        draw.left(90)

        draw.fd(25)

    # Draw final y axis little line

    draw.right(90)
    draw.fd(5)
    draw.bk(10)

    draw.fd(5)
    draw.left(90)

    for xpos in range(start, end+1):
        draw.penup()
        draw.goto(xpos*25, -20)
        draw.pendown()
        draw.write(xpos)

    draw.penup()

    for ypos in range(start, end+1):
        draw.penup()
        draw.goto(20, ypos*25)
        draw.pendown()
        draw.write(ypos)

    draw.penup()
    
    for xpos in range(start, end+1):
        xposmod = xpos*25
        
        ymod = y.replace("x", str(xpos))
        ymod = eval(ymod)
        ymod = ymod*25
        
        draw.goto(xposmod, ymod)
        draw.pendown()

        if printcord:
            print(f"x: {str(xposmod)}, y: {str(ymod)}")

#######################################################################################################
#######################################################################################################
#######################################################################################################

# https://www.pythonmorsels.com/every-dunder-method/

class fraction:
    def __init__(self, numerator, denominator):
        self.numerator = numerator
        self.denominator = denominator

    def __eq__(self, other):
        if isinstance(other, fraction):
            return self.numerator*other.denominator == other.numerator*self.denominator
        else:
            return self.numerator == other * self.denominator

    def __ne__(self, other):
        if isinstance(other, fraction):
            if self.denominator == other.denominator:
                return self.numerator/self.denominator != other.numerator/other.denominator
            else:
                newself = fraction(self.numerator*other.denominator, self.denominator*other.denominator)
                newother = fraction(other.numerator*self.denominator, other.denominator*self.denominator)
                return newself.numerator/newself.denominator != newother.numerator/newother.denominator
        else:
            return self.numerator/self.denominator != other

    def __lt__(self, other):
        if isinstance(other, fraction):
            return self.numerator*other.denominator < other.numerator*self.denominator
        else:
            return self.numerator < other * self.denominator

    def __gt__(self, other):
        if isinstance(other, fraction):
            return self.numerator/self.denominator > other.numerator/other.denominator
        else:
            return self.numerator/self.denominator > other

    def __le__(self, other):
        if isinstance(other, fraction):
            return self.numerator/self.denominator <= other.numerator/other.denominator
        else:
            return self.numerator/self.denominator <= other     

    def __ge__(self, other):
        if isinstance(other, fraction):
            return self.numerator/self.denominator >= other.numerator/other.denominator
        else:
            return self.numerator/self.denominator >= other
    
    def __str__(self):
        return f"{str(self.numerator)}/{str(self.denominator)}"

    def __bool__(self):
        return self.numerator != 0

    def __int__(self):
        return self.numerator//self.denominator

    def __float__(self):
        return self.numerator/self.denominator

    def __complex__(self):
        return complex(self.numerator/self.denominator)

    def __iter__(self):
        return iter([self.numerator, self.denominator])

    def __add__(self, other):
        if isinstance(other, fraction):
            if self.denominator == other.denominator:
                return fraction(self.numerator+other.numerator, self.denominator)
            else:
                selfnew = fraction(self.numerator*other.denominator, self.denominator*other.denominator)
                othernew = fraction(other.numerator*self.denominator, other.denominator*self.denominator)
                return selfnew + othernew
        else:
            return fraction(self.numerator + (other*self.denominator), self.denominator)

    def __sub__(self, other):
        if isinstance(other, fraction):
            if self.denominator == other.denominator:
                return fraction(self.numerator-other.numerator, self.denominator)
            else:
                selfnew = fraction(self.numerator*other.denominator, self.denominator*other.denominator)
                othernew = fraction(other.numerator*self.denominator, other.denominator*self.denominator)
                return selfnew - othernew
        else:
            return fraction(self.numerator - (other*self.denominator), self.denominator)
        
    def __mul__(self, other):
        if isinstance(other, fraction):
            return fraction(self.numerator*other.numerator, self.denominator*other.denominator)
        else:
            return fraction(self.numerator*other, self.denominator)

    def __truediv__(self, other):
        if isinstance(other, fraction):
            return fraction( self.numerator*other.denominator, self.denominator*other.numerator)
        else:
            return fraction(self.numerator, self.denominator*other)

    def __floordiv__(self, other):
        return self/other

    def __mod__(self, other):
        return self//other - self/other

    def __pow__(self, other):
        if isinstance(other, fraction):
            return fraction(self.numerator**other.numerator, self.denominator**other.denominator)
        else:
            return fraction(self.numerator**other, self.denominator)

    def __neg__(self):
        return fraction(-self.numerator, self.denominator)

    def __pos__(self):
        return fraction(+self.numerator, self.denominator)

    def __invert__(self):
        return fraction(self.denominator, self.numerator)

    def __iadd__(self, other):
        result = self+other
        self.numerator = result.numerator
        self.denominator = result.denominator
        return self

    def __isub__(self, other):
        result = self-other
        self.numerator = result.numerator
        self.denominator = result.denominator
        return self

    def __imul__(self, other):
        result = self*other
        self.numerator = result.numerator
        self.denominator = result.denominator
        return self

    def __itruediv__(self, other):
        result = self/other
        self.numerator = result.numerator
        self.denominator = result.denominator
        return self

    def __imod__(self, other):
        result = self%other
        self.numerator = result.numerator
        self.denominator = result.denominator
        return self

    def __ifloordiv__(self, other):
        result = self//other
        self.numerator = result.numerator
        self.denominator = result.denominator
        return self

    def __ipow__(self, other):
        result = self**other
        self.numerator = result.numerator
        self.denominator = result.denominator
        return self
    
    def simplify(self):
        from math import gcd
        common = gcd(self.numerator, self.denominator)

        self.numerator //= common
        self.denominator //= common

        return self

    