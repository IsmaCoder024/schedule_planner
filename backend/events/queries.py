
import graphene
from .models import Event
from .types import EventType 
from graphene_django.types import DjangoObjectType 


class Query(graphene.ObjectType):
    event_greet = graphene.String()
    events = graphene.List(EventType)

    def resolve_event_greet(self, info):
        return "Event initiated successfully!"
     
    def resolve_events(self, info, **kwargs):
        # user = info.context.user
        # if not user.is_authenticated:
        #     return Event.objects.none()
        # return Event.objects.filter(created_by=user)

         return Event.objects.only("created_by", "title")