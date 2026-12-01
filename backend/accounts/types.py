from graphene_django.types import DjangoObjectType
from .models import Account
from django.contrib.auth import get_user_model

User = get_user_model()


class UserType(DjangoObjectType):
    class Meta:
        model = User
        fields = "__all__"


class AccountType(DjangoObjectType):
    class Meta:
        model = Account
        fields = "__all__"
