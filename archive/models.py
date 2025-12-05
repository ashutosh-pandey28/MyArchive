from django.db import models
import pytesseract
from PIL import Image
from django.db.models.signals import post_save
from django.dispatch import receiver
import os

# Collection = Folder
class Collection(models.Model):
    name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Document(models.Model):
    TYPE_CHOICES = (
        ('image', 'Image'),
        ('pdf', 'PDF'),
        ('video', 'Video'),
        ('audio', 'Audio'),
        ('other', 'Other'),
    )

    # Link to a folder (Optional - if null, it's a loose file)
    collection = models.ForeignKey(Collection, on_delete=models.CASCADE, null=True, blank=True, related_name='documents')
    
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='documents/%Y/%m/')
    file_type = models.CharField(max_length=20, choices=TYPE_CHOICES, blank=True)
    extracted_text = models.TextField(blank=True, help_text="Text extracted via OCR")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        ext = os.path.splitext(self.file.name)[1].lower()
        if ext in ['.jpg', '.jpeg', '.png', '.gif']:
            self.file_type = 'image'
        elif ext == '.pdf':
            self.file_type = 'pdf'
        elif ext in ['.mp4', '.mov']:
            self.file_type = 'video'
        elif ext in ['.mp3', '.wav']:
            self.file_type = 'audio'
        else:
            self.file_type = 'other'
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

@receiver(post_save, sender=Document)
def extract_text_from_image(sender, instance, created, **kwargs):
    if created and instance.file_type == 'image':
        try:
            img = Image.open(instance.file.path)
            text = pytesseract.image_to_string(img)
            instance.extracted_text = text
            instance.save(update_fields=['extracted_text'])
        except Exception as e:
            print(f"OCR Error: {e}")