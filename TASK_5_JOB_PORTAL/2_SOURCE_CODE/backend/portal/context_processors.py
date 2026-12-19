def user_role_context(request):
    role = None
    if request.user.is_authenticated:
        if request.user.is_staff:
            role = "admin"
        elif hasattr(request.user, "profile"):
            role = request.user.profile.role
    return {"user_role": role}
