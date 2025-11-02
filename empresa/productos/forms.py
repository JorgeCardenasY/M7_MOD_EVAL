from django import forms
from .models import Producto, Categoria, Etiqueta, DetallesProducto

class ProductoForm(forms.ModelForm):
    etiquetas = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'border border-black'}),
        required=False,
        help_text='Introduce las etiquetas separadas por comas.'
    )

    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'stock', 'categoria']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'border border-black'}),
            'descripcion': forms.Textarea(attrs={'class': 'border border-black'}),
            'precio': forms.NumberInput(attrs={'class': 'border border-black'}),
            'stock': forms.NumberInput(attrs={'class': 'border border-black'}),
            'categoria': forms.Select(attrs={'class': 'border border-black'}),
        }

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'border border-black'}),
        }

class EtiquetaForm(forms.ModelForm):
    class Meta:
        model = Etiqueta
        fields = ['nombre']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'border border-black'}),
        }