# users/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User

# 导入我们自己创建的 Profile 模型
from .models import Profile

# 1. 定义一个 Profile 的 InlineModelAdmin
# StackedInline 让关联的模型字段以“堆叠”的方式显示，更清晰
class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False  # 我们不希望在编辑 User 时能删除 Profile
    verbose_name_plural = '用户点数信息' # 在后台显示的名称
    fk_name = 'user'

# 2. 定义我们自己的 UserAdmin
class CustomUserAdmin(BaseUserAdmin):
    # 将 ProfileInline 添加到 User 的编辑页面中
    inlines = (ProfileInline,)
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'get_points')

    def get_points(self, instance):
        # 尝试获取用户的点数，如果profile不存在则返回 N/A
        try:
            return instance.profile.points
        except Profile.DoesNotExist:
            return 'N/A'
    
    get_points.short_description = '点数' # 设置列的显示标题

# 3. 先取消注册默认的 UserAdmin，然后用我们的 CustomUserAdmin 重新注册
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)