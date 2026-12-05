import math

def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if number < 1:
        raise ValueError("Classification is only possible for positive integers.")
    if number == 1:
        return "deficient"
    aliquot_sum = 1
    for i in range(2, int(math.sqrt(number)//1)+1):
        if number % i == 0 and i != math.sqrt(number):
            aliquot_sum += i + number / i
        elif number % i == 0:
            aliquot_sum += i
    if aliquot_sum > number:
        return "abundant"
    if aliquot_sum == number:
        return "perfect"
    return "deficient"