from django.urls import path, include
from .views import (UserProfileListAPIView, UserProfileDetailAPIView,
                    PropertyListAPIView, PropertyDetailAPIView, PropertyViewSet,
                    ReviewCreateAPIView, ReviewEditAPIView,
                    BookingViewSet, RegisterView, CustomLoginView,
                    LogoutView)
from rest_framework import routers
router = routers.SimpleRouter()
router.register(r'booking', BookingViewSet)
router.register(r'property_create', PropertyViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('user/', UserProfileListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('property/', PropertyListAPIView.as_view(), name='property_list'),
    path('property/<int:pk>/', PropertyDetailAPIView.as_view(), name='property_detail'),
    path('review/', ReviewCreateAPIView.as_view(), name='review_create'),
    path('review/<int:pk>/', ReviewEditAPIView.as_view(), name='review_edit'),
    path('register/', RegisterView.as_view(), name='register_list'),
    path('login/', CustomLoginView.as_view(), name='login_list'),
    path('logout/', LogoutView.as_view(), name='logout_list'),
]