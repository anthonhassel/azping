"""
Output formatting utilities using Rich library.
"""

from typing import List, Dict, Any, Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
import json


console = Console()


def print_table(
    data: List[Dict[str, Any]],
    title: Optional[str] = None,
    columns: Optional[List[str]] = None
) -> None:
    """
    Print data as a formatted table.

    Args:
        data: List of dictionaries containing row data
        title: Optional table title
        columns: Optional list of column names (if None, inferred from first row)
    """
    if not data:
        console.print("[yellow]No data to display[/yellow]")
        return

    # Infer columns from first row if not provided
    if columns is None:
        columns = list(data[0].keys())

    # Create table
    table = Table(title=title, show_header=True, header_style="bold cyan")

    # Add columns
    for col in columns:
        table.add_column(col, style="white")

    # Add rows
    for row in data:
        table.add_row(*[str(row.get(col, "")) for col in columns])

    console.print(table)


def print_success(message: str) -> None:
    """Print success message in green."""
    console.print(f"[green]✓[/green] {message}")


def print_error(message: str) -> None:
    """Print error message in red."""
    console.print(f"[red]✗[/red] {message}")


def print_warning(message: str) -> None:
    """Print warning message in yellow."""
    console.print(f"[yellow]⚠[/yellow] {message}")


def print_info(message: str) -> None:
    """Print info message in blue."""
    console.print(f"[blue]ℹ[/blue] {message}")


def print_section(title: str, content: str = "") -> None:
    """Print a section with title."""
    text = Text(title, style="bold cyan")
    if content:
        panel = Panel(content, title=text, border_style="cyan")
        console.print(panel)
    else:
        console.print(f"\n[bold cyan]{title}[/bold cyan]")


def print_json(data: Any) -> None:
    """Print data as formatted JSON."""
    console.print_json(json.dumps(data, indent=2))


def print_key_value(key: str, value: Any, key_color: str = "cyan") -> None:
    """Print key-value pair."""
    console.print(f"[{key_color}]{key}:[/{key_color}] {value}")
