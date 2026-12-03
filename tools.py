from database import insert_log, fetch_logs, update_log, delete_log

def add_activity_log(topic: str, minutes: int, category: str = "general") -> dict:
    """Save a completed activity or study session to the database.

    Args:
                topic: What the user worked on (e.g., "Python SQLite setup", "LeetCode graphs").
                minutes: Duration spent in positive whole minutes (must be greater than 0).
                category: Optional lowercase tag like 'backend', 'dsa', 'college', or 'general'.
    """

    clean_topic = topic.strip()
    clean_category = category.strip().lower() if category else "general"

    if not clean_topic:
        return {"status": "error", "message": "The topic can't be empty"}

    if minutes <= 0:
        return {"status": "error", "message": "Minutes must be greater than 0."}

    new_id = insert_log(clean_topic, minutes, clean_category)

    return {
        "status": "success",
        "id": new_id,
        "topic": clean_topic,
        "minutes": minutes,
        "category": clean_category,
    }

def get_activity_logs(category: str | None = None) -> dict:
    """Fetch saved activity logs from the database, optionally filtered by category.

    Args:
        category: Optional category tag to filter by (e.g., 'backend', 'dsa'). Leave empty for all logs.
    """
    clean_category = category.strip().lower() if category else None
    logs = fetch_logs(clean_category)
    total_minutes = sum(item["minutes"] for item in logs)

    return {
        "status": "success",
        "count": len(logs),
        "total_minutes": total_minutes,
        "logs": logs,
    }

def modify_activity_log(
    log_id: int,
    topic: str | None = None,
    minutes: int | None = None,
    category: str | None = None,
) -> dict:
    """Update the topic, duration in minutes, or category of an existing log by its ID.

    Args:
        log_id: The numeric ID of the log entry to update.
        topic: Optional new topic description.
        minutes: Optional new positive duration in whole minutes.
        category: Optional new lowercase category tag (e.g., 'backend', 'dsa', 'relationship', 'general').
    """
    clean_topic = topic.strip() if topic is not None else None
    clean_category = category.strip().lower() if category is not None else None

    if clean_topic == "":
        return {"status": "error", "message": "New topic cannot be empty."}
    if minutes is not None and minutes <= 0:
        return {"status": "error", "message": "Minutes must be greater than 0."}
    if clean_topic is None and minutes is None and clean_category is None:
        return {"status": "error", "message": "Provide at least one field to update."}

    updated = update_log(log_id, clean_topic, minutes, clean_category)
    if not updated:
        return {"status": "error", "message": f"No log found with ID {log_id}."}

    return {"status": "success", "id": log_id, "message": "Log updated successfully."}


def remove_activity_log(log_id: int) -> dict:
    """Delete an existing activity log from the database by its ID.

    Args:
        log_id: The numeric ID of the log entry to delete.
    """
    deleted = delete_log(log_id)
    if not deleted:
        return {"status": "error", "message": f"No log found with ID {log_id}."}

    return {"status": "success", "id": log_id, "message": f"Log {log_id} deleted."}



if __name__ == "__main__":
    print(add_activity_log("  SQLite tools layer  ", 25, "BACKEND"))
    print(add_activity_log("", 10))  # Should return an error dict, not crash
    print(add_activity_log.__doc__)
    print(get_activity_logs("backend"))