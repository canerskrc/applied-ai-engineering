"""Model-independent control flow."""
from concurrent.futures import ThreadPoolExecutor


def route(label: str, handlers: dict, payload):
    if label not in handlers:
        raise ValueError("Unknown route")
    return handlers[label](payload)


def fan_out(tasks: list, worker, max_workers: int = 4) -> list:
    if max_workers < 1:
        raise ValueError("Invalid worker count")
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        return list(pool.map(worker, tasks))


def revise(initial, evaluate, improve, max_revisions: int = 2) -> dict:
    if max_revisions < 0:
        raise ValueError("Negative revision budget")
    draft = initial
    for attempt in range(max_revisions + 1):
        if evaluate(draft):
            return {"status": "ACCEPTED", "draft": draft, "revisions": attempt}
        if attempt < max_revisions:
            draft = improve(draft)
    return {"status": "REVIEW_REQUIRED", "draft": draft, "revisions": max_revisions}


def approval_gate(action, execute, approved: bool):
    if approved is not True:
        return {"status": "PENDING_APPROVAL"}
    return {"status": "EXECUTED", "value": execute(action)}
