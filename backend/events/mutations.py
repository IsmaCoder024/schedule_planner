import graphene
from .models import Event
from .types import EventType
from graphene_django.types import DjangoObjectType

class EventMutation(graphene.Mutation):
    class Arguments:
        title = graphene.String()
        description = graphene.String()
        start_time = graphene.DateTime()
        end_time = graphene.DateTime()
        
    event = graphene.Field(EventType)
    
    def mutate(self, info, title, description, start_time, end_time):
        event = Event(
            description  = description,
            title = title,
            start_time = start_time,
            end_time = end_time
        )
        event.save()
        return EventMutation(event=event)

class Mutation(graphene.ObjectType):
    event_mutation = EventMutation.Field()