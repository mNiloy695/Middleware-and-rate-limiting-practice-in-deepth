
from django.http import HttpResponse
class SimpleMiddleWare():
    def __init__(self,get_response):
        self.get_response=get_response
        
        
    def __call__(self,request):
        
        print("Before call view request recived by Midlleware")
        
        if not request.user.is_authenticated:
            print("I am lolipop")
            return HttpResponse("Hellow how are you !")
        
        response=self.get_response(request)

        print("After View - Response sent",response)
        
        return response
            
            