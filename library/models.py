from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=200, verbose_name="Имя автора")
    birth_year = models.IntegerField(verbose_name="Год рождения")
    
    class Meta:
        verbose_name = "Автор"
        verbose_name_plural = "Авторы"
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.birth_year})"


class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название книги")
    publication_year = models.IntegerField(verbose_name="Год издания")
    author = models.ForeignKey(
        Author, 
        on_delete=models.CASCADE, 
        related_name='books',
        verbose_name="Автор"
    )
    
    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"
        ordering = ['title']
    
    def __str__(self):
        return f"{self.title} ({self.publication_year}) - {self.author.name}"
