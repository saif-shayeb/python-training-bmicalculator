import sys
from colorama import init, Fore, Style

init(autoreset=True)


def calculate_bmi():
    if len(sys.argv) != 3:
        print(Fore.GREEN + "Usage:bmi height(cm) weight(kg)")
    else:
        height = int(sys.argv[1]) / 100
        weight = int(sys.argv[2])
        errors = ""
        if height < 1.20 or height > 2.20:
            errors += "height should be between 120cm and 210cm\n"
        if weight < 40 or weight > 150:
            errors += "weight should be between 40kg and 150kg\n"

        if errors == "":
            bmi = weight / (height**2)
            result = (
                f"{Fore.RED} Obese"
                if bmi > 25
                else f"{Fore.RED} Underweight" if bmi < 18.4 else f"{Fore.GREEN}Healthy"
            )
            print(
                Fore.LIGHTCYAN_EX
                + "======================================================"
            )
            print(
                Fore.BLUE + "your BMI index:" + Style.BRIGHT + str(bmi) + "\t" + result
            )
            print(
                Fore.LIGHTCYAN_EX
                + "======================================================"
            )
        else:
            print(Fore.RED + errors)


calculate_bmi()
