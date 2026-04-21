from rest_framework import serializers
from .models import CustomUserAcct

# pip install djangorestframework

class CustomUserAcctSerializer(serializers.ModelSerializer):
    class Meta:
        model=CustomUserAcct()
        fields=["id","full_name","email","password","phone_num","address"] #this is what you pass to the user or what you want to retrieve from the uuser

        extra_kwargs= {
            "id":{"read_only":True},
            "password":{"write_only":True}
        }


    def create(self, validated_data):
            # validated data are the data that are coming from the clients side
        password=validated_data.pop("password",None)
        instance=self.Meta.model(**validated_data)
        if password:
            instance.set_password(password)
        instance.save()
        return instance
    
    def validate_phone_num(self, value):
        if len(value) != 11:
            raise serializers.ValidationError("phone number must be 11 digit")
        

    def update(self,instance,validated_data):
        user = self.context['request'].user

        # if the person editing is an Admin, but NOT the owner
        if user.is_staff and user != instance:
            # prevent them from changing the password
            if 'password' in validated_data:
                raise serializers.ValidationError("Admins cannot change user passwords directly. Send a reset link instead.")
            
        return super().update(instance, validated_data)
