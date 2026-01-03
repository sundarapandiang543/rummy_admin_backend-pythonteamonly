from django.http import JsonResponse
from wallet_transactions.models import Transaction
from users.models import User

def transaction_report(request):
    user_id = request.GET.get('user_id')
    from_date = request.GET.get('from')
    to_date = request.GET.get('to')

    qs = Transaction.objects.all().order_by('-created_at')

    if user_id:
        qs = qs.filter(user__user_id=user_id)

    if from_date and to_date:
        qs = qs.filter(created_at__date__range=[from_date, to_date])

    data = []
    for t in qs:
        data.append({
            "user_id": t.user.user_id,
            "type": t.txn_type,
            "amount": float(t.amount),
            "remark": t.remark,
            "date": t.created_at
        })

    return JsonResponse({
        "count": len(data),
        "transactions": data
    })
