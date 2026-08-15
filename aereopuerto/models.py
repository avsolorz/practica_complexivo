from django.db import models

class Gate(models.Model):
    code = models.CharField(max_length=10, unique=True)
    terminal = models.CharField(max_length=10, unique=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.code

class Flight(models.Model):
    gate_id = models.ForeignKey(Gate, on_delete=models.PROTECT, related_name="flights")
    flight_number = models.CharField(max_length=10, unique=True)
    destination = models.CharField(max_length=120)
    status = models.CharField(max_length=20, unique=True)
    departure_time = models.DateTimeField(null=True, blank=True)
    created_at = models.CharField(max_length=10, unique=True)


    def __str__(self):
        return f"{self.gate.nombre} {self.flight_number} ({self.destination})"


