import sys
import cowsay

def greeting(name: str) -> None:
    """
    receives a name and prints a greeting
    """
    
    output = "Hello " + name
    cowsay.cow(output)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        name = "nobody"
    else:
        name = sys.argv[1]
    
    greeting(name)