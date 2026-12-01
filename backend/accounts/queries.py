
import graphene
from .models import Account
from graphene_django.types import DjangoObjectType 

class AccountType(DjangoObjectType):
    class Meta:
        model = Account
        fields = ( "__all__")

class Query(graphene.ObjectType):
    account_greet = graphene.String()
    accounts = graphene.List(AccountType)

    def resolve_account_greet(self, info):
        return "Account created successfully!"

    def resolve_accounts(root, info):
        return Account.objects.all()