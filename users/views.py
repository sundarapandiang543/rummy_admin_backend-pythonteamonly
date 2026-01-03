from django.http import JsonResponse
from users.models import User
from django.db.models import Q
from django.views.decorators.csrf import csrf_exempt
from audit.utils import log_action
from rummy_admin.utils import success_response,error_response
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

def test_user_api(request):
    return JsonResponse({"status": "users module working"})

@csrf_exempt
def create_user(request):
    if request.method != 'POST':
        return JsonResponse({"error": "POST required"}, status=400)

    username = request.POST.get('username')
    mobile = request.POST.get('mobile')
    email = request.POST.get('email')

    if not username or not mobile:
        return JsonResponse({"error": "username and mobile required"}, status=400)

    user = User.objects.create(
        username=username,
        mobile=mobile,
        email=email
    )

    return JsonResponse({
        "message": "User created",
        "user_id": user.user_id,
        "username": user.username
    })


def search_user(request):
    query = request.GET.get('q')

    if not query:
        return JsonResponse({"error": "search query required"}, status=400)

    user = User.objects.filter(
        Q(user_id__iexact=query) |
        Q(username__icontains=query)
    ).first()

    if not user:
        return JsonResponse({"error": "User not found"}, status=404)

    return JsonResponse({
        "user_id": user.user_id,
        "username": user.username,
        "mobile": user.mobile,
        "email": user.email,
        "is_active": user.is_active
    })


@csrf_exempt
def toggle_user_status(request):

    # ✅ METHOD CHECK MUST BE INSIDE FUNCTION
    if request.method != "POST":
        return error_response("POST method required", status=405)

    user_id = request.POST.get("user_id")
    if not user_id:
        return error_response("user_id required", status=400)

    try:
        user = User.objects.get(user_id=user_id)
    except User.DoesNotExist:
        return error_response("User not found", status=404)

    user.is_active = not user.is_active
    user.save()

    log_action(
        action="USER_STATUS_CHANGE",
        description=f"User {user.user_id} status changed to {'ACTIVE' if user.is_active else 'BLOCKED'}"
    )

    return success_response(
        data={
            "user_id": user.user_id,
            "is_active": user.is_active
        },
        message="User status updated"
    )


