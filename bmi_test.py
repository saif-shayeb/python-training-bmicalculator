import sys
import bmi
from colorama import Fore, Style


USAGE = Fore.GREEN + "Usage:bmi height(cm) weight(kg)\n"
ERROR_HEIGHT = Fore.RED + "height should be between 120cm and 210cm\n\n"
ERROR_WEIGHT = Fore.RED + "weight should be between 40kg and 150kg\n\n"
ERROR_TYPE = Fore.RED + "hieght and weight should be a positive number\n"


def run_bmi(args, capsys):

    sys.argv = ["bmi.py"] + args
    bmi.calculate_bmi()
    return capsys.readouterr().out


def expected_bmi_output(bmi_value, color, category):

    return (
        Fore.LIGHTCYAN_EX
        + "======================================================\n"
        + Fore.BLUE
        + "your BMI index:"
        + Style.BRIGHT
        + f"{bmi_value:.2f}"
        + "\t"
        + f"{color}{category}\n"
        + Fore.LIGHTCYAN_EX
        + "======================================================\n"
    )


def test_bmi_empty(capsys):
    output = run_bmi([], capsys)
    assert output == USAGE


def test_bmi_incorrect_weight_value(capsys):
    output = run_bmi(["172", "-10"], capsys)
    assert output == ERROR_WEIGHT


def test_bmi_incorrect_height_value(capsys):
    output = run_bmi(["10", "70"], capsys)
    assert output == ERROR_HEIGHT


def test_bmi_incorrect_height_and_weight_value(capsys):
    output = run_bmi(["-10", "-70"], capsys)

    expected = (
        Fore.RED
        + "height should be between 120cm and 210cm\n"
        + "weight should be between 40kg and 150kg\n\n"
    )

    assert output == expected


def test_bmi_invalid_height_type(capsys):
    output = run_bmi(["x", 50], capsys)
    assert output == ERROR_TYPE


def test_bmi_invalid_weight_type(capsys):
    output = run_bmi([172, "x"], capsys)
    assert output == ERROR_TYPE


def test_bmi_correct_height_healthy(capsys):
    output = run_bmi(["172", "65"], capsys)

    expected = expected_bmi_output(21.971, Fore.GREEN, "Healthy")

    assert output == expected


def test_bmi_correct_height_obese(capsys):
    output = run_bmi(["172", "90"], capsys)

    expected = expected_bmi_output(30.4218, Fore.RED, " Obese")

    assert output == expected


def test_bmi_correct_height_under_weight(capsys):
    output = run_bmi(["172", "40"], capsys)

    expected = expected_bmi_output(13.5208, Fore.RED, " Underweight")

    assert output == expected
