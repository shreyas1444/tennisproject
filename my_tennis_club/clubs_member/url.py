from django.url import path
from.import views

urlpatterns =[
    path('members/',views.members, name = 'members')
]