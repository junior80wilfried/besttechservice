def candidate_notifications(request):
    if not request.user.is_authenticated:
        return {"unread_notifications": 0}
    return {
        "unread_notifications": request.user.candidate_notifications.filter(is_read=False).count(),
    }
