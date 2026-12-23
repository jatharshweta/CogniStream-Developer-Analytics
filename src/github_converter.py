import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

input_file = ROOT / "data/raw/github_public_events.json"
output_file = ROOT / "data/raw/real_github_activities.jsonl"

event_mapping = {
    "PushEvent": "PushCommits",
    "PullRequestEvent": "PullRequest",
    "PullRequestReviewEvent": "ReviewPullRequest",
    "PullRequestReviewCommentEvent": "CommentPullRequestReview",
    "IssuesEvent": "Issue",
    "IssueCommentEvent": "CommentIssue",
    "ForkEvent": "ForkRepository",
    "WatchEvent": "StarRepository"
}

with input_file.open("r", encoding="utf-8") as file:
    events = json.load(file)

converted = []

for event in events:
    event_type = event.get("type")
    timestamp = event.get("created_at")

    if event_type not in event_mapping or not timestamp:
        continue

    actor = event.get("actor") or {}
    repo = event.get("repo") or {}
    payload = event.get("payload") or {}

    details = {
        "github_event_type": event_type,
        "payload_action": payload.get("action"),
        "number": payload.get("number")
    }

    if event_type == "PushEvent":
        details["commits"] = payload.get("size", 0)

    activity = {
        "activity": event_mapping[event_type],
        "start_date": timestamp,
        "end_date": timestamp,
        "actor": {
            "id": actor.get("id"),
            "login": actor.get("login")
        },
        "repository": {
            "id": repo.get("id"),
            "name": repo.get("name"),
            "organisation": "pandas-dev",
            "organisation_id": None
        },
        "actions": [{
            "action": event_mapping[event_type],
            "event_id": str(event.get("id")),
            "date": timestamp,
            "details": details
        }]
    }

    converted.append(activity)

with output_file.open("w", encoding="utf-8") as file:
    for record in converted:
        file.write(json.dumps(record) + "\n")

print("Conversion completed!")
print("Original GitHub events:", len(events))
print("Converted activities:", len(converted))
print("Output file:", output_file)
