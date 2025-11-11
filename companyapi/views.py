from django.http import HttpResponse, JsonResponse

def home_page(request):
    friends=["alice","bob","charlie"]
    return JsonResponse(friends, safe=False)
