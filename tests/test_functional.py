from src.manager import Manager
from src.models import Parameters


def test_total_due_matches_apartment_costs():
    manager = Manager(Parameters())

    apartment_key = "apart-polanka"
    year = 2025
    month = 1

    apartment_settlement = manager.get_settlement(
        apartment_key,
        year,
        month
    )

    assert apartment_settlement is not None

    tenant_settlements = manager.create_tenants_settlements(
        apartment_settlement
    )

    assert tenant_settlements is not None
    assert len(tenant_settlements) > 0

    total_tenants_due = sum(
        settlement.total_due_pln
        for settlement in tenant_settlements
    )

    apartment_costs = manager.get_apartment_costs(
        apartment_key,
        year,
        month
    )

    assert apartment_costs is not None

    assert round(total_tenants_due, 2) == round(apartment_costs, 2)


def test_get_debtors():
    manager = Manager(Parameters())

    debtors = manager.get_debtors(
        "apart-polanka",
        1,
        2025
    )

    assert debtors is not None
    assert isinstance(debtors, list)

    for debtor in debtors:
        assert isinstance(debtor, str)


def test_find_apartments_without_bills():
    manager = Manager(Parameters())

    apartments = manager.find_apartments_without_bills(
        2025,
        1
    )

    assert apartments is not None
    assert isinstance(apartments, list)

    for apartment in apartments:
        assert isinstance(apartment, str)