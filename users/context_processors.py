# users/context_processors.py
from .models import Profile

def user_profile(request):
    if request.user.is_authenticated:
        try:
            profile = request.user.profile
        except Profile.DoesNotExist:
            # 如果profile意外不存在，为他创建一个
            profile = Profile.objects.create(user=request.user)
        return {'user_profile': profile}
    return {}