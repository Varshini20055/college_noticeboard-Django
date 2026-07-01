from django.shortcuts import render, get_object_or_404
from .models import Notice

def notice_list(request):
    category = request.GET.get('category')
    if category:
        notices = Notice.objects.filter(category=category).order_by('-created_at')
    else:
        notices = Notice.objects.all().order_by('-created_at')
    return render(request, 'notices/notice_list.html', {'notices': notices})

def notice_detail(request, pk):
    notice = get_object_or_404(Notice, pk=pk)
    return render(request, 'notices/notice_detail.html', {'notice': notice})

