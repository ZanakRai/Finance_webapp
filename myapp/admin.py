from django.contrib import admin
from .models import Transaction,TargetGoal
#from import_export import resources
#from import_export.admin import ExportMixin

admin.site.site_header = "My Project Admin"
admin.site.site_title = "My Project Portal"
admin.site.index_title = "Welcome to My Dashboard"

admin.site.register(Transaction)
admin.site.register(TargetGoal)


