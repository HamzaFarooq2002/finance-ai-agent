def calculate_net_profit(revenue: float, expenses: float) -> float:
    """Calculates net profit."""
    return revenue - expenses


def calculate_profit_margin(revenue: float, net_profit: float) -> float:
    """Calculates profit margin percentage."""
    return (net_profit / revenue) * 100


def calculate_debt_to_equity(total_debt: float, total_equity: float) -> float:
    """Calculates Debt-to-Equity ratio."""
    return total_debt / total_equity


def calculate_roi(gain: float, investment: float) -> float:
    """Calculates Return on Investment percentage."""
    return (gain / investment) * 100
