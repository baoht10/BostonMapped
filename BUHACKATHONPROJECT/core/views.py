import json
from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from .models import Report, Post
from django.core.serializers import serialize
from django.http import JsonResponse

def upvote_post(request, post_id):
    post = Post.objects.get(id=post_id)
    
    cookie_name = f'voted_{post_id}'
    if request.COOKIES.get(cookie_name):
        return JsonResponse({'error': 'Already voted'}, status=400)
    
    post.score += 1
    post.save()
    
    response = JsonResponse({'new_score': post.score})
    
    response.set_cookie(cookie_name, 'true', max_age=31536000)
    return response
def downvote_post(request, post_id):
    try:
        post = Post.objects.get(id=post_id)
        
        cookie_name = f'dvoted_{post_id}' 
        if request.COOKIES.get(cookie_name):
            return JsonResponse({'error': 'Already downvoted'}, status=400)
        
        post.score -= 1
        post.save()
        
        response = JsonResponse({'new_score': post.score})
        response.set_cookie(cookie_name, 'true', max_age=31536000)
        return response
    except Post.DoesNotExist:
        return JsonResponse({'error': 'Post not found'}, status=404)

def index(request):
    return render(request, "core/index.html")

def map_view(request):
    if request.method == "POST":
        new_report = Report.objects.create(
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            category=request.POST.get('category'),
            pos=request.POST.get('pos'),
            latitude=request.POST.get('lat'),
            longitude=request.POST.get('lng')
        )
        
        Post.objects.create(
            related_report=new_report,
            title=f"Discussion: {new_report.title}",
            content=new_report.description
        )
        return redirect('map_view')
    
    reports = Report.objects.all()
    reports_json = serialize('json', reports)
    return render(request, 'core/map.html', {
        'reports_json': reports_json
    })
def forum_view(request):
    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        if title and content:
            Post.objects.create(title=title, content=content)
            return redirect('forum_view')

    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'core/forum.html', {'posts': posts})