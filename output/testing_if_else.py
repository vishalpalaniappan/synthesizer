from includes.computable_primitives import *
from includes.computable_legacy_primitives import *

def testing_if_else():
    terminal_display(message='\nEnter a or b.')
    term_input = terminal_input()
    isValidInput = equals(value1=term_input, value2='a')
    if isValidInput:
        terminal_display(message='You entered a. Goodbye.')
    else:
        isValidInput = equals(value1=term_input, value2='b')
        if isValidInput:
            terminal_display(message='You entered b. Goodbye.')
        else:
            terminal_display(message='You did not enter a or b, please try again.')
            testing_if_else()
if __name__ == '__main__':
    testing_if_else()