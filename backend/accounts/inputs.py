import graphene

class RegisterInput(graphene.InputObjectType):
    first_name = graphene.String()
    last_name = graphene.String()
    email  = graphene.String()
    phone = graphene.String()
    username = graphene.String()
    date_of_birth = graphene.Date()
    theme = graphene.String()
    timezone = graphene.String()
    password = graphene.String()
    
    