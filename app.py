from rich import box
from rich.panel import Panel
from rich.console import Console
from rich.align import Align
from rich.prompt import Prompt

#Input and output

console = Console()

console.clear()


def Even():
    console.print(
            Panel(f"{number} is a [bold blue]Even[/bold blue] Number!",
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
    user_input = Prompt.ask("Enter Your Number (or press q to quit) ")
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

    #Prints the multiplication table of the given number
    console.print(f"Multiplication of Number {number}")


    for s in range(1,10):
     console.print(f"{number} x {s} = {number * s}")
    
    console.print(Panel(
        Align.center("Thank you so much for using this program"),
        title="Message",
        border_style="blue",
        subtitle="Press q to exit",
        box=box.HEAVY,
        ))
