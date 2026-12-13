from __future__ import annotations

from rich.console import Console
from rich.table import Table
import typer

from .scanner import scan

app = typer.Typer(add_completion=False, help="Screen liquid, volatile stocks for intraday follow-up.")
console = Console()

DEFAULT_TICKERS = ["AAPL", "AMD", "AMZN", "GOOGL", "META", "MSFT", "NVDA", "TSLA"]


@app.command()
def screen(
    tickers: list[str] = typer.Argument(
        None,
        help="Symbols to scan. Uses a default watchlist when omitted.",
    ),
    limit: int = typer.Option(10, "--limit", "-n", min=1, help="Maximum rows to show."),
) -> None:
    """Scan the latest 5-minute bars and rank symbols by momentum and relative volume."""
    symbols = tickers or DEFAULT_TICKERS
    results = scan(symbols)[:limit]

    table = Table(title="Day-Trading Momentum Scanner")
    table.add_column("Symbol", style="cyan")
    table.add_column("Price", justify="right")
    table.add_column("Bar Change", justify="right")
    table.add_column("Rel. Volume", justify="right")
    table.add_column("Bar Range", justify="right")
    table.add_column("Score", justify="right")

    for result in results:
        table.add_row(
            result.symbol,
            f"${result.price:.2f}",
            f"{result.change_pct:+.2f}%",
            f"{result.relative_volume:.2f}x",
            f"{result.range_pct:.2f}%",
            f"{result.score:.2f}",
        )

    if results:
        console.print(table)
    else:
        console.print("[yellow]No usable symbols returned market data.[/yellow]")

    console.print(
        "[dim]Screening results are informational, not investment advice. "
        "Verify data and test a strategy before risking capital.[/dim]"
    )


if __name__ == "__main__":
    app()
