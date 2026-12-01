import graphene
from events.queries import Query as EventQuery
from events.mutations import EventMutation
from accounts.mutations import CreateAccount

from accounts.queries import Query as AccountQuery


from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie


class Query(
    EventQuery,
    AccountQuery,
    graphene.ObjectType
):
    pass

class Mutation(graphene.ObjectType):
    EventMutation
    create_account = CreateAccount.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)