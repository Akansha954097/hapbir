from django.contrib import admin
from .models import Memory, LoveNote


@admin.register(Memory)
class MemoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_taken', 'created_at')
    list_filter = ('date_taken',)
    search_fields = ('title', 'caption')


@admin.register(LoveNote)
class LoveNoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'signature', 'updated_at')
