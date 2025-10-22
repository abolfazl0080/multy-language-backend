import json
from django.contrib import messages
from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from django.views.generic import DetailView
from django.db.models import F
from django.utils.translation import gettext_lazy as _

from product.models import ProductModel, IpVisitModel, CommentModel


class ProductDetailView(DetailView):
    template_name = 'product/product-detail.html'

    def get_object(self):
        pk = self.kwargs.get('pk')
        product = get_object_or_404(ProductModel, pk=pk)
        ip = self.request.user.ip
        if ip not in product.visited.all():
            ip_model = IpVisitModel.objects.get(ip=ip)
            product.visited.add(ip_model)
        return product


def add_basket(request):
    if request.method == 'POST':
        id = request.POST.get('id')
        product = get_object_or_404(ProductModel, pk=id)
        if product in request.user.basket.all():
            request.user.basket.remove(product)
            return redirect('product-detail' , pk=id)
        request.user.basket.add(product)
        return redirect('product-detail' , pk=id)
    raise Http404



def add_like(request):
    if request.method == 'POST':
        id = request.POST.get('id')
        product = get_object_or_404(ProductModel, pk=id)
        if product in request.user.likes.all():
            request.user.likes.remove(product)
            product.likes = F('likes') - 1
            product.save()
            return redirect('product-detail' , pk=id)
        request.user.likes.add(product)
        product.likes = F('likes') + 1
        product.save()
        return redirect('product-detail' , pk=id)
    raise Http404


def add_comment(request):
    try:
        cm = json.load(request)
        if cm['text'] != "":
            product = get_object_or_404(ProductModel, pk=cm['id'])
            new_comment = CommentModel(product=product, text=cm['text'])
            new_comment.save()
            return JsonResponse({'text': new_comment.text, 'time':new_comment.created}, status=200)
        return JsonResponse({'error':_('text is null')}, status=400)
    except:
        raise Http404

class BasketView(View):
    template_name = 'product/basket.html'
    def get(self, request):
        products = request.user.basket.all()
        total = 0
        for product in products:
            total += product.price
        return render(request, self.template_name, {'products': products, 'total':total})

    def post(self, request):
        try:
            id = request.POST.get('id')
            product = ProductModel.objects.get(id=id)
            request.user.basket.remove(product)
            return redirect('basket')
        except:
            messages.error(request, 'id is not valid')
            return redirect('basket')