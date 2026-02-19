# Formulario de Campaña de Email

Una aplicación web simple en Python/Flask para crear campañas de email marketing.

## 📋 Características

- Formulario intuitivo con 3 secciones: Campaña, Asunto y Diseño
- Carga de imágenes
- Página de confirmación con resumen de datos
- Diseño moderno y responsivo

## 🚀 Instalación

1. Instala las dependencias:
```bash
pip install -r requirements.txt
```

2. Ejecuta la aplicación:
```bash
python app.py
```

3. Abre tu navegador en: `http://localhost:5000`

## 📁 Estructura del Proyecto

```
.
├── app.py                    # Aplicación Flask principal
├── requirements.txt          # Dependencias
├── templates/
│   ├── formulario.html      # Página del formulario
│   └── confirmacion.html    # Página de confirmación
└── static/
    └── uploads/             # Carpeta para imágenes subidas
```

## 🔧 Campos del Formulario

### Campaña
- Nombre de la campaña

### Asunto
- Asunto del mensaje
- Texto de vista previa

### Diseño
- Título
- Texto
- Imagen

## 💡 Próximos Pasos

Puedes extender esta aplicación para:
- Guardar datos en una base de datos (SQLite, PostgreSQL, etc.)
- Enviar emails reales usando SMTP
- Agregar autenticación de usuarios
- Implementar plantillas de email prediseñadas
- Agregar vista previa del email antes de enviar
