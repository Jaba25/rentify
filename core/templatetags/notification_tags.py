from django import template
from django.db.models import QuerySet

register = template.Library()

@register.filter
def unread_notifications(user):
    """Get unread notifications for a user"""
    if user.is_authenticated:
        return user.notifications.filter(is_read=False)
    return []

@register.filter
def unread_count(user):
    """Get count of unread notifications for a user"""
    if user.is_authenticated:
        return user.notifications.filter(is_read=False).count()
    return 0

@register.filter
def recent_notifications(user, limit=5):
    """Get recent notifications for a user"""
    if user.is_authenticated:
        return user.notifications.all()[:limit]
    return [] 