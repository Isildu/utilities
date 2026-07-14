import sys
from typing import Optional

# Constantes de colores (asumiendo que están definidas en otro módulo)
# Si no, puedes definir las que necesitas aquí
RESET = "\u001b[0m"
RED_BACKGROUND_BRIGHT = "\u001b[0;101m"
YELLOW_BOLD_BRIGHT = "\u001b[1;93m"

# Scanner en Python - usamos input() en lugar de Scanner
# No necesitamos una instancia global como en Kotlin

def read_word(p_message_in: str, p_message_error_dt: str) -> str:
    """
    This method can be used to read a String word value from the user through keyboard
    
    Args:
        p_message_in: Input message to be shown to the user
        p_message_error_dt: Data type error message to be shown to the user
    
    Returns:
        Output value
    """
    output_value = ""
    correct_data_type = False

    while not correct_data_type:
        print(p_message_in)
        try:
            output_value = input().strip()
            correct_data_type = True
        except:
            print(f"{RED_BACKGROUND_BRIGHT}ERROR: {p_message_error_dt}{RESET}")
    
    return output_value

def read_sentence(p_message_in: str, p_message_error_dt: str) -> str:
    """
    This method can be used to read a String sentence from the user through keyboard
    
    Args:
        p_message_in: Input message to be shown to the user
        p_message_error_dt: Data type error message to be shown to the user
    
    Returns:
        Output value
    """
    output_value = ""
    correct_data_type = False

    while not correct_data_type:
        print(p_message_in)
        try:
            output_value = input()
            correct_data_type = True
        except:
            print(f"{RED_BACKGROUND_BRIGHT}ERROR: {p_message_error_dt}{RESET}")
    
    return output_value

def read_char(p_message_in: str, p_message_error_dt: str) -> str:
    """
    This method can be used to read a Char value from the user through keyboard
    
    Args:
        p_message_in: Input message to be shown to the user
        p_message_error_dt: Data type error message to be shown to the user
    
    Returns:
        Output value
    """
    output_value = ' '
    correct_data_type = False

    while not correct_data_type:
        print(p_message_in)
        try:
            user_input = input().strip()
            if user_input:
                output_value = user_input[0]
                correct_data_type = True
            else:
                print(f"{RED_BACKGROUND_BRIGHT}ERROR: {p_message_error_dt}{RESET}")
        except:
            print(f"{RED_BACKGROUND_BRIGHT}ERROR: {p_message_error_dt}{RESET}")
    
    return output_value

def read_char_with_case(p_message_in: str, p_message_error_dt: str, p_case: int) -> str:
    """
    This method can be used to read a Char value from the user through keyboard.
    It can force the output Char to be lower or uppercase
    
    Args:
        p_message_in: Input message to be shown to the user
        p_message_error_dt: Data type error message to be shown to the user
        p_case: Input parameter to force lowercase (0) or uppercase (1)
    
    Returns:
        Output value
    """
    output_value = ' '
    correct_data_type = False

    while not correct_data_type:
        print(p_message_in)
        try:
            user_input = input().strip()
            if user_input:
                char = user_input[0]
                if p_case == 0:
                    output_value = char.lower()
                else:
                    output_value = char.upper()
                correct_data_type = True
            else:
                print(f"{RED_BACKGROUND_BRIGHT}ERROR: {p_message_error_dt}{RESET}")
        except:
            print(f"{RED_BACKGROUND_BRIGHT}ERROR: {p_message_error_dt}{RESET}")
    
    return output_value

def read_boolean(p_message_in: str, p_message_error_dt: str) -> bool:
    """
    This method can be used to read a Boolean value from the user through keyboard
    
    Args:
        p_message_in: Input message to be shown to the user
        p_message_error_dt: Data type error message to be shown to the user
    
    Returns:
        Output value
    """
    output_value = False
    correct_data_type = False

    while not correct_data_type:
        print(p_message_in)
        try:
            user_input = input().strip().lower()
            if user_input in ['true', 'false', '1', '0', 'yes', 'no', 'y', 'n']:
                output_value = user_input in ['true', '1', 'yes', 'y']
                correct_data_type = True
            else:
                print(f"{RED_BACKGROUND_BRIGHT}ERROR: {p_message_error_dt}{RESET}")
        except:
            print(f"{RED_BACKGROUND_BRIGHT}ERROR: {p_message_error_dt}{RESET}")
    
    return output_value

def read_int(p_message_in: str, p_message_error_dt: str) -> int:
    """
    This method can be used to read an Int value from the user through keyboard
    
    Args:
        p_message_in: Input message to be shown to the user
        p_message_error_dt: Data type error message to be shown to the user
    
    Returns:
        Output value
    """
    output_value = 0
    correct_data_type = False

    while not correct_data_type:
        print(p_message_in)
        try:
            output_value = int(input().strip())
            correct_data_type = True
        except ValueError:
            print(f"{RED_BACKGROUND_BRIGHT}ERROR: {p_message_error_dt}{RESET}")
    
    return output_value

def read_int_with_range(p_message_in: str, p_message_error_dt: str, 
                        p_message_error_dv: str, p_min: int, p_max: int) -> int:
    """
    This method can be used to read an Int value from the user through keyboard within a range
    
    Args:
        p_message_in: Input message to be shown to the user
        p_message_error_dt: Data type error message to be shown to the user
        p_message_error_dv: Data value error message to be shown to the user
        p_min: Min accepted value
        p_max: Max accepted value
    
    Returns:
        Output value
    """
    output_value = 0
    correct_data_type = False

    while not correct_data_type:
        print(p_message_in)
        try:
            output_value = int(input().strip())
            if output_value < p_min or output_value > p_max:
                print(f"{YELLOW_BOLD_BRIGHT}WARNING: {p_message_error_dv}{RESET}")
            else:
                correct_data_type = True
        except ValueError:
            print(f"{RED_BACKGROUND_BRIGHT}ERROR: {p_message_error_dt}{RESET}")
    
    return output_value

def read_float(p_message_in: str, p_message_error_dt: str) -> float:
    """
    This method can be used to read a Float value from the user through keyboard
    
    Args:
        p_message_in: Input message to be shown to the user
        p_message_error_dt: Data type error message to be shown to the user
    
    Returns:
        Output value
    """
    output_value = 0.0
    correct_data_type = False

    while not correct_data_type:
        print(p_message_in)
        try:
            output_value = float(input().strip())
            correct_data_type = True
        except ValueError:
            print(f"{RED_BACKGROUND_BRIGHT}ERROR: {p_message_error_dt}{RESET}")
    
    return output_value

def read_float_with_range(p_message_in: str, p_message_error_dt: str,
                          p_message_error_dv: str, p_min: float, p_max: float) -> float:
    """
    This method can be used to read a Float value from the user through keyboard within a range
    
    Args:
        p_message_in: Input message to be shown to the user
        p_message_error_dt: Data type error message to be shown to the user
        p_message_error_dv: Data value error message to be shown to the user
        p_min: Min accepted value
        p_max: Max accepted value
    
    Returns:
        Output value
    """
    output_value = 0.0
    correct_data_type = False

    while not correct_data_type:
        print(p_message_in)
        try:
            output_value = float(input().strip())
            if output_value < p_min or output_value > p_max:
                print(f"{YELLOW_BOLD_BRIGHT}WARNING: {p_message_error_dv}{RESET}")
            else:
                correct_data_type = True
        except ValueError:
            print(f"{RED_BACKGROUND_BRIGHT}ERROR: {p_message_error_dt}{RESET}")
    
    return output_value