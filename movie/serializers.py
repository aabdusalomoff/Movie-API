
from rest_framework import serializers

class MovieSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=150)
    rejissor = serializers.CharField(max_length=150)
    published_year = serializers.IntegerField()
    duration = serializers.IntegerField()
    rating = serializers.FloatField()
    price = serializers.DecimalField(max_digits=10, decimal_places=2)

    
    def validate_published_year(self, value):
        if value < 1900:
            raise serializers.ValidationError("Yil 1900 yildan kichik bulishi mumkin emas!")
        if value > 2025:
            raise serializers.ValidationError("Yil kelajak bulishi mumkin emas!")
        return value
    
    def validate_duration(self, value):
        if value <= 0:
            raise serializers.ValidationError("Movie davomiyligi 0 dan katta bulishi kerak!")
        if value > 600:
            raise serializers.ValidationError("Movie davomiyligi 600 daqiqadan oshmasligi kerak!")
        return value
    
    def validate_rating(self, value):
        if value < 0 or value > 10:
            raise serializers.ValidationError("Rating 0 va 10 oraligida bulishi kerak!")
        return value
    
    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Narx manfiy bulishi mumkin emas!")
        if value > 1000000:
            raise serializers.ValidationError("Narx 1000 000 dan oshmasligi kerak!")
        return value
    
    def validate(self, data):
        if data['rating'] < 5 and data['price'] > 50000:
            raise serializers.ValidationError("Rating 5 dan kichik bulganlarni narxi, 50 000 dan oshmasligi kerak!")
        if data['duration'] > 180 and data['rating'] <= 6:
            raise serializers.ValidationError("Movie davomiyligi 180 daqiqadan katta bulsa, rating 6 dan katta bulishi kerak!")
        if not data['rejissor'].replace(" ", "").isalpha():
            raise serializers.ValidationError("Rejissor faqat harflar va bush joylardan iborat bulishi kerak!")
        
        return data
    

