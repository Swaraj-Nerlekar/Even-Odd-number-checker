from rich import *
from rich.panel import Panel
from rich.console import Console

#Input and variables

console = Console()
console.clear()


def Even():
    console.print(
            Panel("{number} is a [bold blue]Even[/bold blue] Number!",
                title="Answer",
                expand=False)
            )

def Odd():
        console.print(
            Panel(f"{number} is a [bold red] Odd [/] Number",
            title="Answer",
            expand=False)
            )
     

console = Console()

while True:
    user_input = input("Enter Your Number (or press q to quit): ")
    if user_input == "q":
        console.print("[bold green] Thank you for using [/]")
        console.print("[bold red] Quiting Now... [/]")
        break

    #logic
    number = int(user_input)
    if number % 2 == 0:
       Even()
         
    else:
        Odd()


    console.print("Thank you for using!", style="bold green")

