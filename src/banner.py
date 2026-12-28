from rich.console import Console
from rich.panel import Panel

console = Console()

def show_banner():
    console.print(
        Panel.fit(
            "[bold red]OSINT-X[/bold red]\n"
            "[dim]Open Source Intelligence Toolkit[/dim]\n\n"
            "[cyan]ChetanHex[/cyan] • Research • Learn • Build",
            title="[bold white]0xCHETAN[/bold white]",
        )
    )
