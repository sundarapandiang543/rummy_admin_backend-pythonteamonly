from django.http import JsonResponse
from users.models import User
from wallet_transactions.models import Transaction
from django.db.models import Sum

def dashboard_kpis(request):
    total_users = User.objects.count()
    active_users = User.objects.filter(is_active=True).count()
    blocked_users = User.objects.filter(is_active=False).count()

    total_credit = Transaction.objects.filter(txn_type='credit').aggregate(
        total=Sum('amount')
    )['total'] or 0

    total_debit = Transaction.objects.filter(txn_type='debit').aggregate(
        total=Sum('amount')
    )['total'] or 0

    net_balance = total_credit - total_debit

    return JsonResponse({
        "total_users": total_users,
        "active_users": active_users,
        "blocked_users": blocked_users,
        "total_credit": float(total_credit),
        "total_debit": float(total_debit),
        "net_balance": float(net_balance)
    })
