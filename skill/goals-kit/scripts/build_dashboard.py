"""Put a finished plan into the blank goals dashboard.

Usage: python3 build_dashboard.py plan.json OUTPUT_FOLDER
Needs only Python. It reads two files, writes two files, and never goes online.
"""
import datetime
import json
import pathlib
import secrets
import sys

SLOT = '<script type="application/json" id="plan">null</script>'


def number(value):
    try:
        return float(str(value).strip())
    except ValueError:
        return None


def date(value):
    try:
        return datetime.date.fromisoformat(str(value))
    except ValueError:
        return None


def check(plan):
    """Return a list of plain-English problems to fix."""
    if not isinstance(plan, dict) or not isinstance(plan.get("goals"), list) or not plan["goals"]:
        return ["The plan needs a list called goals with at least one goal in it."]
    problems = []
    people = {"a", "b", "us"} if plan.get("duo") is True else {"a"}
    if not isinstance(plan.get("year"), int):
        problems.append("year should be a number, such as 2027.")
    for kind in ("goals", "ideas", "habits"):
        ids = [item.get("id") for item in plan.get(kind, [])]
        if len(ids) != len(set(ids)) or not all(isinstance(i, str) and i.isalnum() and i.isascii() and len(i) <= 20 for i in ids):
            problems.append(f"Every item in {kind} needs its own id, using only letters and numbers.")
        for item in plan.get(kind, []):
            if item.get("who") not in people:
                problems.append(f'{kind}: "{item.get("title") or item.get("label") or item.get("text")}" has a who that does not fit. Allowed here: {", ".join(sorted(people))}.')
    goal_ids = {g.get("id") for g in plan["goals"]}
    for idea in plan.get("ideas", []):
        if idea.get("goal") and idea["goal"] not in goal_ids:
            problems.append(f'The idea "{idea.get("text")}" points to a goal that is not in the plan.')
    for goal in plan["goals"]:
        name = goal.get("title") or "A goal with no title"
        for key, word in (("title", "a title"), ("what", "what exactly (Specific)"), ("plan", "a plan (Achievable)"), ("why", "a reason (Relevant)")):
            if not str(goal.get(key) or "").strip():
                problems.append(f"{name}: still needs {word}.")
        if not date(goal.get("due")):
            problems.append(f"{name}: still needs a due date like 2027-12-31 (Time-bound).")
        if goal.get("from") and not date(goal["from"]):
            problems.append(f"{name}: from should be a date like 2027-01-01.")
        measures, steps = goal.get("measures") or [], goal.get("steps") or []
        if not measures and not steps:
            problems.append(f"{name}: still needs a number or a milestone (Measurable).")
        for m in measures:
            start, target = number(m.get("start", 0)), number(m.get("target"))
            if not m.get("label") or start is None or target is None or start == target:
                problems.append(f"{name}: each number needs a label, and a start and target that are different plain numbers.")
        for s in steps:
            if not s.get("label") or (s.get("due") and not date(s["due"])):
                problems.append(f"{name}: each milestone needs a label, and any due date should look like 2027-03-31.")
    for habit in plan.get("habits", []):
        if not habit.get("label") or not habit.get("days"):
            problems.append("Each habit needs a label and at least one day.")
    return problems


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    plan = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    problems = check(plan)
    if problems:
        sys.exit("Please fix these first:\n- " + "\n- ".join(problems))
    plan["v"] = 1
    template = (pathlib.Path(__file__).resolve().parent.parent / "assets" / "dashboard-template.html").read_text(encoding="utf-8")
    if template.count(SLOT) != 1:
        sys.exit("The dashboard template is damaged. Download the skill again.")
    data = json.dumps({"id": secrets.token_hex(4), "plan": plan}, ensure_ascii=False).replace("<", "\\u003c")
    out = pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    (out / "my-goals-dashboard.html").write_text(template.replace(SLOT, SLOT.replace("null", data)), encoding="utf-8")
    (out / "my-goals-plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Done: {out / 'my-goals-dashboard.html'} and {out / 'my-goals-plan.json'}")


if __name__ == "__main__":
    main()
