



# ---- Replacing commonly used other operations so the computer understands ----

def func_format(user_input):
    user_input = user_input.replace(" ", "")
    user_input = user_input.replace(":", "/")
    user_input = user_input.replace("^", "**")
    user_input = user_input.replace(",", ".")
    return user_input


#---------------- spliting right and left side --------------

def func_data(formated):
    left, right = formated.split("=")
    return left, right


#------------------ counting and collecting info from sides ----------------------

def fun_data(side):
    data = {"coeficients" : [], "variables" : [], "numbers" : []}
    coef = {"part" : [[]], "vars" : [[]]}
            
    for n, element in enumerate(side.split("+", "-")):
        coef["part"][n] = element.split("")

        for var in element:
            if element.isalpha():
                coef["vars"][n].append(element)

        
    pairs_after_muldiv = {}

    div_count = 0
    for i in len(coef["part"]):        
        if len(coef["vars"][i]) <= 1:
            numbers = {f"div{div_count}" : {"num1":[], "sign":[], "num2":[]}}
            num_switch = False

            for n in coef["part"][i]:
                if n.isdigit() or n == ".":
                    if num_switch == False:
                        numbers[f"div{div_count}"]["num1"].append(n)
                    else:
                        numbers[f"div{div_count}"]["num2"].append(n)

                elif n == "*" or n == "/":
                    if numbers[f"div{div_count}"]["num2"].join('') == '':
                        numbers[f"div{div_count}"]["sign"] = n
                        num_switch = True
                    elif n == "*": 
                        if numbers[f"div{div_count}"]["num2"].join('') == '':
                            numbers[f"div{div_count}"]["sign"] = n
                            num_switch = True
                        else:
                            float(numbers[f"div{div_count}"]["num1"].join("")) *= float(numbers[f"div{div_count}"]["num2"].join(""))
                            numbers[f"div{div_count}"]["sign"] = '*'
                    elif n == "/":
                        if numbers[f"div{div_count}"]["num2"].join('') != '':
                            float(numbers[f"div{div_count}"]["num1"].join("")) *= float(numbers[f"div{div_count}"]["num2"].join(""))
                        div_count += 1
                        num_switch = False
                        # Add looping through dict to go through all ["div"]
                        # First count everything inside ["div"]
                        # Create decision for division -> keeping it in the undivided form (separate fun)
                        # Returning an object, vars, coefs, pairs, easy to count with -> gauss

            if div_count > 0:
                div_amount = len(numbers)
                for x in range(div_amount):
                    

            if coef["vars"][i] == 0:
                data["numbers"].append(float(numbers[f"div{div_count}"]["num1"].join('')))    

            else:
                pairs_after_muldiv[coef["vars"][i]] = float(numbers["num1"].join(''))

        else:
            # Non linear functions 100%
            

    data["coeficients"] = pairs_after_muldiv.values()
    data["variables"] = pairs_after_muldiv.keys()
        
    return data
