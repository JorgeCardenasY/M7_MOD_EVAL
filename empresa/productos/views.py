from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Producto, Categoria, Etiqueta, DetallesProducto
from .forms import ProductoForm, CategoriaForm, EtiquetaForm
from django.db.models import Q
from django.http import HttpResponseRedirect
from django.db import ProgrammingError

def index(request):
    return render(request, 'index.html')

# Vistas de Producto
class ProductoListView(ListView):
    model = Producto
    template_name = 'productos/lista.html'
    context_object_name = 'products'

    def get(self, request, *args, **kwargs):
        try:
            return super().get(request, *args, **kwargs)
        except ProgrammingError:
            return render(request, 'productos/no_productos.html')

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(nombre__icontains=query) |
                Q(categoria__nombre__icontains=query)
            ).distinct()
        return queryset

class ProductoDetailView(DetailView):
    model = Producto
    template_name = 'productos/detalle.html'
    context_object_name = 'producto'
    pk_url_kwarg = 'id'

class ProductoCreateView(CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'productos/crear.html'
    success_url = reverse_lazy('lista_productos')

    def form_valid(self, form):
        self.object = form.save()
        
        etiquetas_str = form.cleaned_data.get('etiquetas', '')
        etiquetas_list = [etiqueta.strip() for etiqueta in etiquetas_str.split(',') if etiqueta.strip()]
        
        etiquetas_obj = []
        for nombre_etiqueta in etiquetas_list:
            etiqueta, created = Etiqueta.objects.get_or_create(nombre=nombre_etiqueta)
            etiquetas_obj.append(etiqueta)
            
        self.object.etiquetas.set(etiquetas_obj)
        
        return HttpResponseRedirect(self.get_success_url())

class ProductoUpdateView(UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'productos/editar.html'
    success_url = reverse_lazy('lista_productos')
    pk_url_kwarg = 'id'

    def get_initial(self):
        initial = super().get_initial()
        if self.object.etiquetas.exists():
            initial['etiquetas'] = ', '.join([etiqueta.nombre for etiqueta in self.object.etiquetas.all()])
        return initial

    def form_valid(self, form):
        self.object = form.save()
        
        etiquetas_str = form.cleaned_data.get('etiquetas', '')
        etiquetas_list = [etiqueta.strip() for etiqueta in etiquetas_str.split(',') if etiqueta.strip()]
        
        etiquetas_obj = []
        for nombre_etiqueta in etiquetas_list:
            etiqueta, created = Etiqueta.objects.get_or_create(nombre=nombre_etiqueta)
            etiquetas_obj.append(etiqueta)
            
        self.object.etiquetas.set(etiquetas_obj)
        
        return HttpResponseRedirect(self.get_success_url())

class ProductoDeleteView(DeleteView):
    model = Producto
    template_name = 'productos/eliminar.html'
    success_url = reverse_lazy('lista_productos')
    pk_url_kwarg = 'id'

# Vistas de Categoria
class CategoriaListView(ListView):
    model = Categoria
    template_name = 'categorias/lista.html'
    context_object_name = 'categories'

class CategoriaCreateView(CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/formulario.html'
    success_url = reverse_lazy('lista_categorias')

class CategoriaUpdateView(UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/formulario.html'
    success_url = reverse_lazy('lista_categorias')
    pk_url_kwarg = 'id'

class CategoriaDeleteView(DeleteView):
    model = Categoria
    template_name = 'categorias/eliminar.html'
    success_url = reverse_lazy('lista_categorias')
    pk_url_kwarg = 'id'

# Vistas de Etiqueta
class EtiquetaListView(ListView):
    model = Etiqueta
    template_name = 'etiquetas/lista.html'
    context_object_name = 'tags'

class EtiquetaCreateView(CreateView):
    model = Etiqueta
    form_class = EtiquetaForm
    template_name = 'etiquetas/formulario.html'
    success_url = reverse_lazy('lista_etiquetas')

class EtiquetaUpdateView(UpdateView):
    model = Etiqueta
    form_class = EtiquetaForm
    template_name = 'etiquetas/formulario.html'
    success_url = reverse_lazy('lista_etiquetas')
    pk_url_kwarg = 'id'

class EtiquetaDeleteView(DeleteView):
    model = Etiqueta
    template_name = 'etiquetas/eliminar.html'
    success_url = reverse_lazy('lista_etiquetas')
    pk_url_kwarg = 'id'

# Custom SQL
def productos_caros(request):
    productos = Producto.objects.raw('SELECT * FROM productos_producto WHERE precio > 500')
    return render(request, 'productos/productos_caros.html', {'productos': productos})