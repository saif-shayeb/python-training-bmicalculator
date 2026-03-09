import sys
from colorama import init, Fore, Style

init(autoreset=True)


USAGE = Fore.GREEN + "Usage:bmi height(cm) weight(kg)"
ERROR_TYPE = Fore.RED + "hieght and weight should be a positive number"
ERROR_HEIGHT = "height should be between 120cm and 210cm\n"
ERROR_WEIGHT = "weight should be between 40kg and 150kg\n"


def calculate_bmi_value(height_m, weight_kg):
    return weight_kg / (height_m**2)


def get_bmi_category(bmi):
    if bmi > 25:
        return Fore.RED, " Obese"
    elif bmi < 18.4:
        return Fore.RED, " Underweight"
    else:
        return Fore.GREEN, "Healthy"


def format_bmi_output(bmi, color, category):
    return (
        Fore.LIGHTCYAN_EX
        + "======================================================\n"
        + Fore.BLUE
        + "your BMI index:"
        + Style.BRIGHT
        + f"{bmi:.2f}"
        + "\t"
        + f"{color}{category}\n"
        + Fore.LIGHTCYAN_EX
        + "======================================================\n"
    )


def calculate_bmi():

    if len(sys.argv) != 3:
        print(USAGE)
        return

    errors = ""

    try:
        height_m = float(sys.argv[1]) / 100
        weight_kg = float(sys.argv[2])
    except ValueError:
        print(ERROR_TYPE)
        return

    if height_m < 1.20 or height_m > 2.10:
        errors += ERROR_HEIGHT

    if weight_kg < 40 or weight_kg > 150:
        errors += ERROR_WEIGHT

    if errors:
        print(Fore.RED + errors)
        return

    bmi = calculate_bmi_value(height_m, weight_kg)
    color, category = get_bmi_category(bmi)

    print(format_bmi_output(bmi, color, category), end="")


if __name__ == "__main__":
    calculate_bmi()
