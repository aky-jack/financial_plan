def advisor_rules(income, expenses, surplus, months_to_goal, target_months):
    suggestions = []
    savings_rate = surplus / income if income > 0 else 0

    if months_to_goal > target_months:
        suggestions.append("Consider saving 10–15% more each month to reach your goal sooner.")

    for cat, value in expenses.items():
        if value > 0.3 * income:
            suggestions.append(f"Your {cat} expense is high (>30% of income). Try reducing it.")

    if surplus <= 0:
        suggestions.append("Your expenses exceed income. Focus on cutting costs before setting savings goals.")

    return suggestions