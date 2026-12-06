def can_publish(request):
    user = request.user

    allowed = user.is_authenticated and (
        user.is_staff or user.groups.filter(name="Authors").exists()
    )

    return {"can_publish": allowed}
