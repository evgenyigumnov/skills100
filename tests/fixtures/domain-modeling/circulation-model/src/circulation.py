MAX_ACTIVE_LOANS = 3
LOAN_DAYS = 21


def can_renew(loan, reservations):
    return not loan.renewed and not reservations


def available_copies(copies, loans):
    checked_out = {loan.copy_id for loan in loans if loan.active}
    return [copy for copy in copies if copy.id not in checked_out and not copy.lost]
