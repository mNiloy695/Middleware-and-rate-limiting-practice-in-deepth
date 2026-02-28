from rest_framework.decorators import api_view
from rest_framework.response import Response
from django_ratelimit.decorators import ratelimit
from rest_framework.views import exception_handler
from rest_framework.response import Response
from django_ratelimit.exceptions import Ratelimited

def custom_exception_handler(exc, context):
    if isinstance(exc, Ratelimited):
        return Response(
            {
                "error": "Too Many Requests",
                "detail": "Rate limit exceeded. Try again later."
            },
            status=429
        )

    # fall back to DRF's default handler for everything else
    return exception_handler(exc, context)

@api_view(['GET'])
@ratelimit(key='ip', rate='5/m', block=True)
def Test(request):
    return Response("hi")