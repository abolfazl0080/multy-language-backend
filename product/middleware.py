from product.models import IpVisitModel

def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

class IpMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        client_ip = get_client_ip(request)
        is_ip = IpVisitModel.objects.filter(ip=client_ip)
        if not bool(is_ip):
            ip = IpVisitModel(ip=client_ip)
            ip.save()
        request.user.ip = client_ip
        response = self.get_response(request)
        return response