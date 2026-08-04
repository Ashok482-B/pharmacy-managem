from django.urls import path
from apps.supplier.api.views import supplier_list, supplier_create, supplier_update,supplier_delete

urlpatterns = [
    path("list", supplier_list, name="supplier_list"),
    path("create", supplier_create, name="supplier_create"),
    path("update/<int:id>", supplier_update, name="supplier_update"),
    path('delete/<int:id>',supplier_delete,name="supplier_delete"),
]
