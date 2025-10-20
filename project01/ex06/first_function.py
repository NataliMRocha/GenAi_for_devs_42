import sys

def greeting(name: str) -> None:
    """
    receives a name and prints a greeting
    """

    print("Hello",name)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        name = "nobody"
    else:
        name = sys.argv[1]
    
    greeting(name)