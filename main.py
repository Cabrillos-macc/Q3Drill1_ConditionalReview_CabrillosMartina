from pyscript import document, display 
# this area serves as the function or the brain of my computation in the html file. 
def adding_numbers(e):
    num1 = float(document.getElementById("input1").value) 
    num2 = float(document.getElementById("input2").value)
# lines 8 & 9 is the computation for the average of two numbers. 
    num3 = num1 + num2 
    value = num3 / 2
# the display shows the final output of my compuation (aka. the value) and it directs it to a certain id in my html file.  
    display(value, target="final")
# this now helps place "pass" & fail in my html file by using comparison operations and if/else statement. 
    if value >= 75: 
        display("Passed", target="test")
    else: 
        display("Failed", target="test")
# in lines 14 & 15, targets are placed so it may be directed to a certain <p> in my html file. 
    
   