"""Core: automation queue for enrollments, reminders and certificates."""

def analyze(learners):
    if not isinstance(learners, list) or not learners:
        raise ValueError("no learners")
    certs = reminders = enrollments = 0
    items = []
    for l in learners:
        name, course = l.get("name"), l.get("course")
        progress, due, enrolled = l.get("progress"), l.get("due_days"), l.get("enrolled")
        if not name or not course or not isinstance(progress, (int, float)) or not 0 <= progress <= 100 \
                or not isinstance(due, (int, float)) or not isinstance(enrolled, bool):
            raise ValueError(f"invalid learner {name!r}")
        if progress >= 100:
            certs += 1
            action, status = "certificate", "ok"
            detail = f"certificate ready — draft: 'Congratulations {name}, your {course} certificate is ready.'"
        elif not enrolled:
            enrollments += 1
            action, status = "enrollment", "warn"
            detail = f"enrollment to confirm — draft: 'Hi {name}, confirm your enrollment in {course} (starts soon, due in {due:.0f}d).'"
        elif due <= 3 or progress < 50 and due <= 7:
            reminders += 1
            action, status = "reminder", "alert" if due <= 2 else "warn"
            detail = f"reminder queued ({progress:.0f}% done, due in {due:.0f}d) — draft: 'Hi {name}, {course} is due in {due:.0f} days; you are at {progress:.0f}%.'"
        else:
            action, status = "on-track", "ok"
            detail = f"on track ({progress:.0f}% done, due in {due:.0f}d); no message needed"
        items.append({"name": f"{name} — {course}", "detail": detail,
                      "score": float(progress), "status": status, "action": action})
    order = {"alert": 0, "warn": 1, "ok": 2}
    items.sort(key=lambda it: (order[it["status"]], it["score"]))
    for it in items:
        it.pop("action")
    return {"agent": "ara1278",
            "summary": {"m1": len(learners), "m2": certs, "m3": reminders, "m4": enrollments},
            "items": items}

DEMO = [
    {"name": "Ana Souza", "course": "Workplace Safety", "progress": 100, "due_days": 10, "enrolled": True},
    {"name": "Bruno Lima", "course": "Data Privacy", "progress": 45, "due_days": 2, "enrolled": True},
    {"name": "Carla Mendes", "course": "Spreadsheets", "progress": 0, "due_days": 14, "enrolled": False},
    {"name": "Diego Prado", "course": "Secure Coding", "progress": 100, "due_days": 5, "enrolled": True},
    {"name": "Elisa Rocha", "course": "Customer Care", "progress": 80, "due_days": 1, "enrolled": True},
    {"name": "Fabio Nunes", "course": "Project Planning", "progress": 20, "due_days": 21, "enrolled": True},
]
