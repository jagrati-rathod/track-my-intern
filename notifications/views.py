from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Notification

@login_required
def notification_list_view(request):
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    
    if request.method == 'POST':
        # Mark all as read
        notifications.update(is_read=True)
        return redirect('notifications:list')
        
    return render(request, 'notifications/list.html', {'notifications': notifications})
