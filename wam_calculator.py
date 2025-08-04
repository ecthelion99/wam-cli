from dataclasses import dataclass
from typing import List, Tuple
import re

@dataclass
class Unit:
    code: str
    credit_points: int
    grade: float

    @property
    def year_level(self) -> int:
        return int(self.code[3])

    @property
    def is_first_year(self) -> bool:
        return self.year_level == 1

    @property
    def weighted_credit_points(self) -> float:
        return self.credit_points * (0.5 if self.is_first_year else 1.0)

    @property
    def weighted_grade(self) -> float:
        return self.grade * self.weighted_credit_points

def parse_unit(line: str) -> Unit:
    """Parse a line from grades.txt into a Unit object."""
    parts = line.strip().split()
    if len(parts) != 3:
        raise ValueError(f"Invalid line format: {line}")
    
    code, credit_points, grade = parts
    if not re.match(r'^[A-Z]{3}\d{4}$', code):
        raise ValueError(f"Invalid unit code format: {code}")
    
    try:
        credit_points = int(credit_points)
        grade = float(grade)
    except ValueError:
        raise ValueError(f"Invalid credit points or grade in line: {line}")
    
    return Unit(code, credit_points, grade)

def calculate_wam(units: List[Unit]) -> float:
    """Calculate WAM from a list of units."""
    if not units:
        return 0.0
    
    total_weighted_grade = sum(unit.weighted_grade for unit in units)
    total_weighted_credits = sum(unit.weighted_credit_points for unit in units)
    
    return total_weighted_grade / total_weighted_credits if total_weighted_credits > 0 else 0.0

def calculate_target_grade(target_wam: float, current_units: List[Unit], remaining_credits: float) -> float:
    """Calculate required average grade for remaining units to achieve target WAM."""
    if remaining_credits <= 0:
        raise ValueError("Remaining credits must be positive")
    
    current_wam = calculate_wam(current_units)
    current_weighted_credits = sum(unit.weighted_credit_points for unit in current_units)
    
    # Calculate required weighted grade for remaining units
    required_weighted_grade = (target_wam * (current_weighted_credits + remaining_credits) - 
                             current_wam * current_weighted_credits)
    
    return required_weighted_grade / remaining_credits 