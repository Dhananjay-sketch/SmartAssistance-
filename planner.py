def backward_chain(goal, facts):
    plan = []
    if goal in facts:
        return [goal]
    for fact in facts:
        if goal in fact:
            plan.append(fact)
    return plan or ["No direct plan found"]
