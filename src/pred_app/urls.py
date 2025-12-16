from django.urls import path
from pred_app.views import index, pred, contact, search

urlpatterns = [
    path('index/', index, name='index'),
    path('pred/', pred, name='pred'),
    path('contact/', contact, name='contact'),

    # SEARCH URL
    path('search/<str:se>/<str:stock_symbol>/', search, name='search'),
]
