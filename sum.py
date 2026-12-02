# docs

# libraries
import click

# custom functions

# command line arguments

def sum(x, y):
    return x + y

@click.command()
@click.option('--num1', type=int)
@click.option('--num2', type=int)
def main(num1, num2):
    print(sum(num1, num2))

if __name__ == "__main__":
    main()
