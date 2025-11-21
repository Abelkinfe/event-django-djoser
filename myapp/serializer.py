from djoser.serializers import UserCreateSerializer as BaseUserCreateSerializer, UserSerializer as BaseUserSerializer
from .models import User,Address, Event
from rest_framework import serializers

class UserCreateSerializer(BaseUserCreateSerializer):
    class Meta(BaseUserCreateSerializer.Meta):
        model = User
        fields = ("id", "email", "password", "first_name", "last_name", "profile_image", "fayda_front", "fayda_back")

class UserSerializer(BaseUserSerializer):
    class Meta(BaseUserSerializer.Meta):
        model = User
        fields = ("id", "email", "first_name", "last_name", "profile_image", "fayda_front", "fayda_back")
class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ["id", "city", "region", "home_address"]

class EventSerializer(serializers.ModelSerializer):
    location = AddressSerializer(read_only=True)

    city = serializers.CharField(write_only=True)
    region = serializers.CharField(write_only=True)
    home_address = serializers.CharField(write_only=True)

    event_creator = serializers.StringRelatedField(read_only=True)
    event_image = serializers.SerializerMethodField()
    class Meta:
        model = Event
        fields = [
            "id", "event_image", "title", "description",
            "city", "region", "home_address",
            "location",
            "start_time", "end_time",
            "guest_fullname", "guest_email",
            "event_creator", "created_at"
        ]
    def get_event_image(self, obj):
        request = self.context.get("request")
        if obj.event_image:
            return request.build_absolute_uri(obj.event_image.url)
        return None
    def create(self, validated_data):
        request = self.context.get("request")

        city = validated_data.pop("city")
        region = validated_data.pop("region")
        home_address = validated_data.pop("home_address")

        location = Address.objects.create(
            city=city,
            region=region,
            home_address=home_address
        )

        validated_data["location"] = location
        validated_data["event_creator"] = request.user

        return super().create(validated_data)