from subprocess import call
call("clear")

# Global variables and Constants

# Functions


def isPrime(num: int) -> bool:
    flag = True
    for i in range(2, num):
        if (num % i == 0):
            flag = False
            break
    return flag


def factors(num: int) -> list:
    facList = []
    if (isPrime(num)):
        return [1, num]
    for i in range(1, num+1):
        if (num % i == 0):
            facList.append(i)
    return facList

# Main Function
if __name__ == "__main__":
    print(factors(6737))
    print(isPrime(37))
