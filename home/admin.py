from django.contrib import admin
# Register your models here.
from .models import Content, Tag




class ContentAdmin(admin.ModelAdmin):
    list_display = ['title','created', 'updated']
    list_filter = ['created','updated']
    search_fields = ['title','content']


admin.site.register(Content, ContentAdmin)
admin.site.register(Tag)
