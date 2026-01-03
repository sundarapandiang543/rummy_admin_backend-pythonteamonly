from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from decimal import Decimal

from users.models import User
from .models import Wallet, Transaction
from fraud.views import detect_fraud


@csrf_exempt
def transaction(request):
    if request.method != 'POST':
        return JsonResponse({"error": "POST required"}, status=400)

    user_id = request.POST.get('user_id')
    amount = request.POST.get('amount')
    txn_type = request.POST.get('txn_type')
    remark = request.POST.get('remark', '')

    if not user_id or not amount or not txn_type:
        return JsonResponse({"error": "user_id, amount, txn_type required"}, status=400)

    try:
        user = User.objects.get(user_id=user_id)
    except User.DoesNotExist:
        return JsonResponse({"error": "User not found"}, status=404)

    if not user.is_active:
        return JsonResponse({"error": "User is blocked"}, status=403)

    wallet, _ = Wallet.objects.get_or_create(user=user)
    amount = Decimal(amount)

    if txn_type == 'debit' and wallet.balance < amount:
        return JsonResponse({"error": "Insufficient balance"}, status=400)

    if txn_type == 'credit':
        wallet.balance += amount
    elif txn_type == 'debit':
        wallet.balance -= amount
    else:
        return JsonResponse({"error": "Invalid txn_type"}, status=400)

    wallet.save()

    Transaction.objects.create(
        user=user,
        amount=amount,
        txn_type=txn_type,
        remark=remark
    )

    # 🔥 FRAUD CHECK CALL
    detect_fraud(user, amount)

    return JsonResponse({
        "message": "Transaction successful",
        "user_id": user.user_id,
        "balance": float(wallet.balance)
    })
