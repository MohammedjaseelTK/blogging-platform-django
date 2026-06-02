from django.contrib.auth.decorators import user_passes_test

def manager_required(view_func):
    def check(user):
        return user.is_authenticated and (
            user.is_superuser or
            user.groups.filter(name__iexact='Manager').exists()
        )

    return user_passes_test(check)(view_func)