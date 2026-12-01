import logging

import graphene
from graphene_django.types import DjangoObjectType
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm
from .models import Account
from .types import AccountType
from .types import UserType
from .inputs import RegisterInput
from django.contrib.auth import get_user_model
from django.db import transaction, IntegrityError

User = get_user_model()
logger = logging.getLogger(__name__)


class CreateAccount(graphene.Mutation):
    class Arguments:
        input = RegisterInput()

    success = graphene.Boolean()
    message = graphene.String()
    errors = graphene.List(graphene.String)
    user = graphene.Field(UserType)
    account = graphene.Field(AccountType)

    @staticmethod
    def mutate(self, info, input):
        try:
            with transaction.atomic():
                # if request.method == 'POST':
                user = User.objects.create_user(
                    first_name=input.first_name,
                    last_name=input.last_name,
                    email=input.email,
                    phone=input.phone,
                    username=input.username,
                    password=input.password,
                )

                account = Account.objects.create(
                    user=user,  # Link this account to the newly created user
                    date_of_birth=input.date_of_birth,
                    theme=input.theme,
                    timezone=input.timezone,
                )

            return CreateAccount(
                user=user,
                account=account,
                message="Account successfully created",
                success=True,
                errors=[],
            )

        except IntegrityError:
            logger.exception("Account creation failed")
            return CreateAccount(
                success=False,
                message="Account wasn't created",
                errors=[],
            )
