from rest_framework import serializers
from .models import Book
from datetime import date


class BookSerializer(serializers.ModelSerializer):
    # custom field (not stored in the database, but calculated)
    days_since_created = serializers.SerializerMethodField()

    class Meta:
        model = Book
        #  Add 'days_since_created' here to fix the error
        fields = ['id', 'title', 'author', 'created_at', 'days_since_created']

    def get_days_since_created(self, obj):
        # This calculates how many days have passed since the book was created
        return (date.today() - obj.created_at.date()).days
