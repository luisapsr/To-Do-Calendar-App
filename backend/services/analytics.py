def calculate_stats(tasks):
    return {
        "done": len([t for t in tasks if t.done]),
        "pending": len([t for t in tasks if not t.done]),
        "events": len([t for t in tasks if t.type == "event"]),
        "completion_rate": (
            len([t for t in tasks if t.done]) / len(tasks)
            if tasks else 0
        )
    }