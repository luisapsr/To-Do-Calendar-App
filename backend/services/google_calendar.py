from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

def get_service():
    creds = Credentials.from_authorized_user_file("token.json")
    return build("calendar", "v3", credentials=creds)

def create_gcal_event(task):
    service = get_service()

    event = {
        "summary": task.title,
        "start": {"dateTime": f"{task.date}T{task.time}:00"},
        "end": {"dateTime": f"{task.date}T{task.time}:00"},
    }

    created = service.events().insert(
        calendarId="primary",
        body=event
    ).execute()

    return created["id"]