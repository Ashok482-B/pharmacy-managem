from rest_framework import serializers
from apps.supplier.models import Supplier
from rest_framework.validators import ValidationError


class SupplierSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)

    class Meta:
        model = Supplier
        fields = "__all__"

    # validation in field level
    def validate_company_name(self, company_name):
        print("the value of company is", company_name)
        if len(company_name) < 3:
            raise ValidationError("company name should be greater than 3!")
        return company_name

    def validate_email(self, email):
        
        print("this is from validate email")
