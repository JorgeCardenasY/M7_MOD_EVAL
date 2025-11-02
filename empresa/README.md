# Sistema de Gestión de Productos - Django

## Descripción del Proyecto

Este proyecto implementa un sistema completo de gestión de productos desarrollado con Django, que incluye funcionalidades CRUD, relaciones de base de datos avanzadas, consultas ORM, y una interfaz web responsiva con funcionalidades de cambio de tema.

## Implementación de Requerimientos

### 1. Conexión a PostgreSQL

**Configuración en `empresa/settings.py`:**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'm7_mod_eval',
        'USER': 'postgres',
        'PASSWORD': '**********', # Se ha omitido por seguridad
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

El proyecto está configurado para conectarse a una base de datos PostgreSQL local con las credenciales especificadas.

### 2. Modelos de Datos

**Implementación en `productos/models.py`:**

#### Modelo Producto
```python
class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    etiquetas = models.ManyToManyField(Etiqueta)
    detalles = models.OneToOneField(DetallesProducto, on_delete=models.CASCADE, null=True, blank=True)
```

#### Modelo Categoría
```python
class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
```

#### Relaciones Implementadas:

- **Relación Muchos a Uno**: Un producto pertenece a una categoría (`ForeignKey`)
- **Relación Muchos a Muchos**: Productos pueden tener múltiples etiquetas (`ManyToManyField`)
- **Relación Uno a Uno**: Cada producto tiene detalles únicos (`OneToOneField`)

#### Modelo DetallesProducto
```python
class DetallesProducto(models.Model):
    dimensiones = models.CharField(max_length=100, blank=True)
    peso = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
```

### 3. Migraciones en Django

El proyecto incluye tres migraciones principales:

1. **0001_initial.py**: Creación inicial de modelos Producto, Categoría y Etiqueta
2. **0002_detallesproducto_producto_detalles.py**: Adición del modelo DetallesProducto y relación uno a uno
3. **0003_producto_stock.py**: Adición del campo stock al modelo Producto

### 4. Operaciones CRUD

**Vistas implementadas en `productos/views.py`:**

#### Para Productos:
- `ProductoListView`: Lista todos los productos con búsqueda
- `ProductoDetailView`: Muestra detalles de un producto
- `ProductoCreateView`: Crea nuevos productos
- `ProductoUpdateView`: Edita productos existentes
- `ProductoDeleteView`: Elimina productos

#### Para Categorías y Etiquetas:
- Vistas similares para gestión completa (Listar, Crear, Editar, Eliminar)

**Formularios en `productos/forms.py`:**
```python
class ProductoForm(forms.ModelForm):
    etiquetas = forms.CharField(required=False, help_text='Introduce las etiquetas separadas por comas.')
```

### 5. Consultas con el ORM de Django

**Implementadas en `productos/views.py`:**

#### Búsqueda por nombre y categoría:
```python
def get_queryset(self):
    queryset = super().get_queryset()
    query = self.request.GET.get('q')
    if query:
        queryset = queryset.filter(
            Q(nombre__icontains=query) |
            Q(categoria__nombre__icontains=query)
        ).distinct()
    return queryset
```

#### Consultas avanzadas:
- Filtros usando `filter()`, `exclude()`
- Búsquedas con `Q` objects para consultas complejas
- Relaciones entre modelos mediante `__` (double underscore)

### 6. SQL Personalizado

**Implementado en la vista `productos_caros` en el archivo `productos/views.py`:**
```python
def productos_caros(request):
    productos = Producto.objects.raw('SELECT * FROM productos_producto WHERE precio > 500')
    return render(request, 'productos/productos_caros.html', {'productos': productos})
```

### 7. Seguridad

**Configuraciones implementadas:**

#### CSRF Protection:
- Middleware `CsrfViewMiddleware` activado en `settings.py`
- Tokens CSRF incluidos automáticamente en formularios Django

#### Middleware de Seguridad:
```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
```

### 8. Interacción con Aplicaciones Preinstaladas

#### Django Admin:
```python
# En productos/admin.py
admin.site.register(Producto)
admin.site.register(Categoria)
admin.site.register(Etiqueta)
admin.site.register(DetallesProducto)
```

#### Autenticación de Usuarios:
- `django.contrib.auth` incluido en `INSTALLED_APPS`
- Sistema de autenticación completo disponible

### 9. Interfaz Web y Funcionalidades Avanzadas

#### Template Base (`base.html`):
- Diseño responsivo con Tailwind CSS
- Sistema de cambio de tema (light/dark mode)
- Navegación entre secciones
- Imagen del footer con inversión de colores

#### JavaScript para Cambio de Tema (`static/js/main.js`):
```javascript
// Modo Light: Fondo blanco, texto negro, bordes negros
// Modo Dark: Fondo gris oscuro, texto blanco, bordes blancos
// Inversión de colores para imagen del footer
footerImage.style.filter = 'invert(1)'; // Dark mode
footerImage.style.filter = 'invert(0)'; // Light mode
```

#### Archivos Estáticos Organizados:
- `static/css/styles.css`: Estilos personalizados
- `static/js/main.js`: Funcionalidades JavaScript
- `static/img/`: Imágenes del proyecto

### 10. URLs y Rutas

**Configuradas en `productos/urls.py`:**
- Rutas RESTful para todas las operaciones CRUD
- URLs amigables con parámetros de ID
- Separación lógica por módulos (productos, categorías, etiquetas)

## Estructura del Proyecto

```
empresa/
├── empresa/
│   ├── settings.py      # Configuración principal
│   ├── urls.py          # URLs del proyecto
│   └── ...
├── productos/
│   ├── models.py        # Modelos de datos
│   ├── views.py         # Vistas y lógica de negocio
│   ├── forms.py         # Formularios
│   ├── admin.py         # Configuración del admin
│   ├── urls.py          # URLs de la aplicación
│   └── templates/       # Plantillas HTML
├── static/
│   ├── css/            # Archivos CSS
│   ├── js/             # Archivos JavaScript
│   └── img/            # Imágenes
└── media/              # Archivos multimedia
```

## Características Técnicas Destacadas

1. **Arquitectura MVC**: Separación clara entre modelos, vistas y templates
2. **ORM Avanzado**: Uso completo de las capacidades del ORM de Django
3. **Seguridad Integrada**: Protección CSRF y middleware de seguridad
4. **Interfaz Responsiva**: Diseño adaptable con Tailwind CSS
5. **Gestión de Estado**: Sistema de temas persistente en el cliente
6. **Validación de Datos**: Formularios con validación integrada
7. **Manejo de Errores**: Captura de excepciones y páginas de error
<br><br>-eof-
