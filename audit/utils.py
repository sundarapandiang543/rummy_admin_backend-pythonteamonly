from .models import AuditLog

def log_action(action, description):
    AuditLog.objects.create(
        action=action,
        description=description
    )
