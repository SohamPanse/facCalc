from subprocess import call
call("clear")

# Global variables and Constants
 
# Functions
def factors(num: int) -> list:
    facList = []
    for i in range(1,num+1):
        if (num % i == 0):
            facList.append(i)
    return facList
 
# Main Function
if __name__ == "__main__":
    print(factors(12))