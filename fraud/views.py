from django.http import JsonResponse
from django.db.models import Count
from datetime import timedelta
from django.utils import timezone

from wallet_transactions.models import Transaction
from .models import FraudAlert

# RULE SETTINGS (PDF-style – easy to change)
HIGH_AMOUNT_LIMIT = 10000
MAX_TXNS_IN_10_MIN = 5


def detect_fraud(user, amount):
    # Rule 1: High amount
    if amount >= HIGH_AMOUNT_LIMIT:
        FraudAlert.objects.create(
            user=user,
            amount=amount,
            reason="High amount transaction"
        )

    # Rule 2: Too many txns in short time
    ten_minutes_ago = timezone.now() - timedelta(minutes=10)

    txn_count = Transaction.objects.filter(
        user=user,
        created_at__gte=ten_minutes_ago
    ).count()

    if txn_count >= MAX_TXNS_IN_10_MIN:
        FraudAlert.objects.create(
            user=user,
            amount=amount,
            reason="Too many transactions in short time"
        )


def fraud_list(request):
    alerts = FraudAlert.objects.all().order_by('-created_at')

    data = []
    for a in alerts:
        data.append({
            "user_id": a.user.user_id,
            "reason": a.reason,
            "amount": float(a.amount),
            "created_at": a.created_at
        })

    return JsonResponse({
        "total_alerts": len(data),
        "alerts": data
    })
