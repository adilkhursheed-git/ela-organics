import json
from decimal import Decimal
from django.urls import path
from django.http import JsonResponse
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import ensure_csrf_cookie
from django.db import transaction
from .models import Order,Review
PRODUCTS=[dict(id=i+1,name=n,category=c,price=p,description=d,color=k) for i,(n,c,p,d,k) in enumerate([
('Rosemary Ritual Oil','Hair',18,'A botanical oil for your weekly scalp massage. 50 ml.','#8a9d73'),('Aloe Dew Gel','Skin',14,'A lightweight cooling gel for everyday hydration. 100 ml.','#bed0a8'),('Rose Petal Lip Balm','Lips',8,'A soft botanical balm for daily lip care. 15 g.','#dcb5ac'),('Rosemary Water','Hair',12,'A refreshing mist for your hair care routine. 100 ml.','#a2b7a1'),('Golden Jojoba Oil','Skin',22,'A rich oil for a simple evening care ritual. 50 ml.','#d4b572'),('Cocoa Lip Butter','Lips',9,'A comforting cocoa-inspired lip butter. 15 g.','#b6937b')])]
@ensure_csrf_cookie
def api(request,route=''):
 try:
  data=json.loads(request.body or '{}') if request.method=='POST' else {}
  if route=='session': return JsonResponse({'user':request.user.username if request.user.is_authenticated else None})
  if route=='products':
   rows=[p for p in PRODUCTS if request.GET.get('search','').lower() in (p['name']+' '+p['description']).lower() and (not request.GET.get('category') or p['category']==request.GET['category'])]
   if request.GET.get('ordering') in ['price','-price']: rows.sort(key=lambda p:p['price'],reverse=request.GET['ordering'].startswith('-'))
   return JsonResponse({'results':rows})
  if route=='register' and request.method=='POST':
   if len(data.get('password',''))<8: return JsonResponse({'error':'Use at least 8 password characters.'},status=400)
   if not data.get('username','').strip(): return JsonResponse({'error':'Username is required.'},status=400)
   if User.objects.filter(username=data['username']).exists(): return JsonResponse({'error':'Username already exists.'},status=400)
   user=User.objects.create_user(data['username'],password=data['password']); login(request,user); return JsonResponse({'user':user.username})
  if route=='login' and request.method=='POST':
   user=authenticate(request,username=data.get('username'),password=data.get('password'))
   if not user: return JsonResponse({'error':'Invalid credentials.'},status=400)
   login(request,user); return JsonResponse({'user':user.username})
  if route=='logout' and request.method=='POST': logout(request); return JsonResponse({'ok':True})
  if route=='chat' and request.method=='POST':
   msg=data.get('message','').lower()
   answer=next((p['name']+': '+p['description'] for p in PRODUCTS if any(t in msg for t in p['name'].lower().split() if len(t)>3)), 'Tell me about hair, skin or lips and I can help you explore our catalog.')
   if 'hair' in msg: answer='Explore Rosemary Ritual Oil or Rosemary Water for a simple hair care routine.'
   if any(t in msg for t in ['rash','eczema','allergy','pregnant','acne']): answer='I cannot diagnose conditions or assess individual safety. Please ask a qualified clinician and check product ingredients.'
   return JsonResponse({'reply':answer+' Patch test first. Product guidance only; no medical advice.'})
  if route=='orders':
   if not request.user.is_authenticated: return JsonResponse({'error':'Please sign in first.'},status=401)
   if request.method=='GET': return JsonResponse({'results':list(Order.objects.filter(user=request.user).values())})
   if request.method=='POST':
    items=data.get('items',[])
    if not items or not data.get('address','').strip(): return JsonResponse({'error':'Cart and delivery address are required.'},status=400)
    total=0; clean=[]
    for item in items:
     product=next(p for p in PRODUCTS if p['id']==item['id']); q=int(item['quantity'])
     if q<1 or q>99: raise ValueError()
     total+=product['price']*q; clean.append({'id':product['id'],'name':product['name'],'quantity':q,'price':product['price']})
    order=Order.objects.create(user=request.user,items=clean,total=total,address=data['address'])
    return JsonResponse({'id':order.id,'total':total,'status':'pending','payment':'Demo only — no money charged'})
  if route=='reviews':
   if request.method=='GET': return JsonResponse({'results':list(Review.objects.filter(product=request.GET.get('product',0)).values('rating','comment','user__username'))})
   if request.method=='POST' and request.user.is_authenticated:
    pid=int(data['product']); rating=int(data['rating'])
    if not 1<=rating<=5 or not data.get('comment','').strip(): raise ValueError()
    purchased=any(any(i['id']==pid for i in o.items) for o in Order.objects.filter(user=request.user))
    if not purchased: return JsonResponse({'error':'Place a demo order for this product before reviewing.'},status=403)
    Review.objects.create(user=request.user,product=pid,rating=rating,comment=data['comment']); return JsonResponse({'ok':True})
  return JsonResponse({'error':'Unknown endpoint or method'},status=404)
 except (ValueError,KeyError,StopIteration,TypeError): return JsonResponse({'error':'Invalid request data.'},status=400)
urlpatterns=[path('api/<str:route>/',api)]
