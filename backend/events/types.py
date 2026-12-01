from .models import Event
from graphene_django.types import DjangoObjectType

class EventType(DjangoObjectType):
    class Meta:
        model = Event
        fields = "__all__"