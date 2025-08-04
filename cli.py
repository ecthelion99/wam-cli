import click
from rich.console import Console
from rich.table import Table
from typing import List, Optional
from wam_calculator import Unit, parse_unit, calculate_wam, calculate_target_grade
import os

console = Console()

def load_units_from_file(filename: str = "grades.txt") -> List[Unit]:
    """Load units from grades.txt file."""
    units = []
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            for line in f:
                if line.strip():
                    try:
                        units.append(parse_unit(line))
                    except ValueError as e:
                        console.print(f"[red]Error parsing line: {e}[/red]")
    return units

def save_unit_to_file(unit: Unit, filename: str = "grades.txt") -> None:
    """Save a unit to grades.txt file."""
    with open(filename, 'a') as f:
        f.write(f"{unit.code} {unit.credit_points} {unit.grade}\n")

@click.group()
def cli():
    """WAM Calculator - Calculate your Weighted Average Mark."""
    pass

@cli.command()
@click.argument('additional_units', nargs=-1)
def calculate(additional_units):
    """Calculate WAM based on grades.txt and any additional units provided."""
    units = load_units_from_file()
    
    # Parse additional units if provided
    for unit_str in additional_units:
        try:
            units.append(parse_unit(unit_str))
        except ValueError as e:
            console.print(f"[red]Error parsing additional unit: {e}[/red]")
    
    if not units:
        console.print("[yellow]No units found to calculate WAM.[/yellow]")
        return
    
    wam = calculate_wam(units)
    
    # Create a table to display results
    table = Table(title="WAM Calculation Results")
    table.add_column("Unit Code", style="cyan")
    table.add_column("Credit Points", style="magenta")
    table.add_column("Grade", style="green")
    
    for unit in units:
        table.add_row(
            unit.code,
            str(unit.credit_points),
            f"{unit.grade:.1f}"
        )
    
    console.print(table)
    console.print(f"\n[bold]Your WAM: {wam:.2f}[/bold]")

@cli.command()
@click.argument('unit_code')
@click.argument('credit_points', type=int)
@click.argument('grade', type=float)
def add(unit_code, credit_points, grade):
    """Add a new unit to grades.txt."""
    try:
        unit = Unit(unit_code, credit_points, grade)
        save_unit_to_file(unit)
        console.print(f"[green]Successfully added {unit_code}[/green]")
    except ValueError as e:
        console.print(f"[red]Error adding unit: {e}[/red]")

@cli.command()
@click.argument('remaining_credits', type=float)
@click.argument('target_wam', type=float)
def target(target_wam, remaining_credits):
    """Calculate required average grade to achieve target WAM."""
    units = load_units_from_file()
    
    try:
        required_grade = calculate_target_grade(target_wam, units, remaining_credits)
        console.print(f"\n[bold]Current WAM: {calculate_wam(units):.2f}[/bold]")
        console.print(f"[bold]Target WAM: {target_wam:.2f}[/bold]")
        console.print(f"[bold]Required average grade for remaining {remaining_credits} credits: {required_grade:.2f}[/bold]")
    except ValueError as e:
        console.print(f"[red]Error calculating target grade: {e}[/red]")

@cli.command()
@click.argument('credit_points', type=float)
@click.argument('grade', type=float)
def predict(credit_points, grade):
    """Predict WAM based on additional credit points and grade."""
    units = load_units_from_file()
    if not units:
        console.print("[yellow]No units found to calculate WAM.[/yellow]")
        return
    
    current_wam = calculate_wam(units)
    current_weighted_credits = sum(unit.weighted_credit_points for unit in units)
    
    predicted_weighted_grade = current_wam * current_weighted_credits + grade * credit_points
    predicted_total_credits = current_weighted_credits + credit_points
    
    predicted_wam = predicted_weighted_grade / predicted_total_credits
    
    console.print(f"\n[bold]Current WAM: {current_wam:.2f}[/bold]")
    console.print(f"[bold]Predicted WAM: {predicted_wam:.2f}[/bold]")

if __name__ == '__main__':
    cli() 