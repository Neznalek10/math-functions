



# ---- Replacing commonly used other operations so the computer understands ----

def normalize_equation(user_input):
    user_input = user_input.replace(" ", "")
    user_input = user_input.replace(":", "/")
    user_input = user_input.replace("^", "**")
    user_input = user_input.replace(",", ".")
    return user_input


#---------------- splitting right and left side --------------

def split_equation_sides(formated):
    left, right = formated.split("=")
    return left, right


#------------------ counting and collecting info from sides ----------------------

def parse_equation_side(side):
    """Takes one side as argument and returns structured output: data."""
    data = {"coeficients" : [], "variables" : [], "numbers" : []}
    coef = {"part" : [[]], "vars" : [[]]}

    # Splits the argument into blocks where are only the prioritised signs while calculating.
    # Saves the data into coef, separates variables from the whole part and divides them into n lists.
    for n, element in enumerate(side.split("+", "-")):
        coef["part"][n] = element.split("")

        for var in element.split(""):
            if element.isalpha():
                coef["vars"][n].append(element)


    # The code decides whether there is only one variable and counts the coeficient if needed or if there are more.
    # If there are more variables.
    # The division is solved using div{"div_count"}.
    # if the code detects a division everything afterwards will be in another div sub-dict.

    pairs_after_muldiv = {}

    div_var = False # Checks for division by 
    for i in range(len(coef["part"])):        
        if len(coef["vars"][i]) <= 1:
            numbers = {"div_mul" : {"num1":[], "sign":[], "num2":[]}}
            num_switch = False

            for n in coef["part"][i]:
                div_count = 0
                if n.isdigit() or n == ".":
                    if num_switch == False:
                        numbers["div_mul"]["num1"].append(n)
                    else:
                        numbers["div_mul"]["num2"].append(n)

                
                if numbers["div_mul"]["num2"].join('') == '': # Checks for the first number.
                    numbers["div_mul"]["sign"] = n
                    num_switch = True

                elif numbers["div_mul"]["sign"] == '/':
                    div_count += 1
                    for up_var in enumerate(coef["part"][i].split("/")):
                        for s in up_var[div_count-1]:
                            if s.isalpha():
                                if float(numbers["num1"].join("")) % float(numbers["num2"].join("")) != 0:
                                    
                    float(numbers["div_mul"]["num1"].join("")) /= float(numbers["div_mul"]["num2"].join(""))
                    numbers["div_mul"]["sign"] = n

                    if n == '/':
                        div_var = True
                    else:
                        div_var = False

                elif numbers["div_mul"]["sign"] == '*': 
                    float(numbers["div_mul"]["num1"].join("")) *= float(numbers["div_mul"]["num2"].join(""))
                    numbers["div_mul"]["sign"] = n
                    if n == '/':
                        div_var = True
                    else:
                        div_var = False


                if div_var == True:
                    if n.isalpha():
                        coef["vars"][i][coef["vars"][i].index()] = f"/{n}"


            # (Only 1 or 0 vars)
            # Saves the calculations into the final dict from where it will be transfered into data dict.
        
            if coef["vars"][i] == '':
                data["numbers"].append(float(numbers["div_mul"]["num1"].join('')))
            else:
                pairs_after_muldiv[coef["vars"][i]] = float(numbers["num1"].join(''))
            
        else:
            pass





    data["coeficients"] = pairs_after_muldiv.values()
    data["variables"] = pairs_after_muldiv.keys()
        
    return data
