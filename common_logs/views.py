from django.http import JsonResponse

def test_view(request):
    return JsonResponse({
        "module": "commonlogs",
        "status": "working"
    })
