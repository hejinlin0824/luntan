# users/views.py

from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

def register(request):
    """注册新用户"""
    if request.method == 'POST':
        # 如果是 POST 请求，说明用户提交了注册表单
        form = UserCreationForm(request.POST)
        if form.is_valid():
            # 表单验证通过，保存新用户
            new_user = form.save()
            # 自动登录新注册的用户
            login(request, new_user)
            # 重定向到商品列表页面
            return redirect('products:product_list') 
    else:
        # 如果是 GET 请求，显示一个空的注册表单
        form = UserCreationForm()

    context = {'form': form}
    return render(request, 'users/register.html', context)