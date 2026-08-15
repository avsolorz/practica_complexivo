from rest_framework import serializers

class AirlineTypeSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=120)
    code = serializers.CharField(max_length=10)
    country = serializers.CharField(max_length=10)
    is_active = serializers.BooleanField(default=True)
    created_at = serializers.DateField(required=False) 



class FlightEventServiceSerializer(serializers.Serializer):
    flight_id = serializers.IntegerField()        # ID de Vehiculo (Postgres)
    airline_type_id = serializers.CharField() 
    event_type =  serializers.CharField(required=False, allow_blank=True)    # ObjectId (string) de service_types
    created_at = datetime = serializers.DateTimeField(required=False)

    class Source:
        WEB = "web"
        MOBILE = "mobile"
        SYSTEM = "system"

        CHOICES = [
            (WEB, "Web"),
            (MOBILE, "Mobile"),
            (SYSTEM, "System"),
        ]

    source = serializers.ChoiceField(
        choices=Source.CHOICES,
        default=Source.WEB
    )