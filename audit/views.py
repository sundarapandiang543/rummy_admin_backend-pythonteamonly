from django.http import JsonResponse
from .models import AuditLog

def audit_logs(request):
    logs = AuditLog.objects.all().order_by('-created_at')

    data = []
    for log in logs:
        data.append({
            "action": log.action,
            "description": log.description,
            "created_at": log.created_at
        })

    return JsonResponse({
        "count": len(data),
        "logs": data
    })
