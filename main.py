import sys

from src.manager import Manager
from src.models import Parameters


def print_section_header(title: str):
    """Print a formatted section header"""
    print(f"\n{'=' * 70}")
    print(f"  {title}")
    print(f"{'=' * 70}")


def format_currency(amount: float) -> str:
    """Format amount as currency"""
    return f"{amount:,.2f} PLN"


def display_settlement(
    manager: Manager,
    apartment_key: str,
    year: int,
    month: int
):
    settlement = manager.get_settlement(
        apartment_key,
        year,
        month
    )

    if settlement is None:
        print("Nie znaleziono rozliczenia.")
        return

    print_section_header("ROZLICZENIE MIESZKANIA")

    print(f"Mieszkanie: {apartment_key}")
    print(f"Rok: {year}")
    print(f"Miesiąc: {month}")
    print(
        f"Łączny koszt: "
        f"{format_currency(settlement.total_due_pln)}"
    )

    tenant_settlements = manager.create_tenants_settlements(
        settlement
    )

    print_section_header("ROZLICZENIE NAJEMCÓW")

    if not tenant_settlements:
        print("Brak najemców.")
    else:
        for tenant in tenant_settlements:
            print(
                f"{tenant.tenant:<25}"
                f"{format_currency(tenant.total_due_pln)}"
            )

    debtors = manager.get_debtors(
        apartment_key,
        month,
        year
    )

    print_section_header("DŁUŻNICY")

    if not debtors:
        print("Brak dłużników.")
    else:
        for debtor in debtors:
            print(f"• {debtor}")


if __name__ == '__main__':

    if len(sys.argv) != 4:
        print("Użycie:")
        print("python main.py <apartment_key> <year> <month>")
        print("Przykład:")
        print("python main.py apart-polanka 2025 1")
        sys.exit(1)

    apartment_key = sys.argv[1]

    try:
        year = int(sys.argv[2])
        month = int(sys.argv[3])
    except ValueError:
        print("Rok i miesiąc muszą być liczbami.")
        sys.exit(1)

    parameters = Parameters()
    manager = Manager(parameters)

    display_settlement(
        manager,
        apartment_key,
        year,
        month
    )

    print(f"\n{'=' * 70}\n")