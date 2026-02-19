from flask import Flask, render_template, request, redirect, url_for
import os
from pathlib import Path
import urllib.parse
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

# Obtener la ruta absoluta del directorio donde está este archivo
BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__, 
            template_folder=str(BASE_DIR / 'templates'),
            static_folder=str(BASE_DIR / 'static'))

app.config['UPLOAD_FOLDER'] = str(BASE_DIR / 'static' / 'uploads')

# Crear directorio para uploads si no existe
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Configuración de la base de datos
# Opción 1: SQL Authentication (actual)
params_sql = urllib.parse.quote_plus(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=bidevdbsql001.database.windows.net,1433;"
    "DATABASE=AZ-EU2-BI-DEV-DF-DBSQL-001;"
    "UID=cgmadmin;"
    "PWD=N2xF9t&DNz8n;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
    "Connection Timeout=30;"
)


params = params_sql
DATABASE_URL = f"mssql+pyodbc:///?odbc_connect={params}"

# Crear engine y session
engine = create_engine(DATABASE_URL, echo=True)
Session = sessionmaker(bind=engine)
Base = declarative_base()

# Modelo de la tabla Campañas en esquema BDS
class Campana(Base):
    __tablename__ = 'CAMPANAS_MARKETING'
    __table_args__ = {'schema': 'BDS'}
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre_campana = Column(String(255, collation='SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    asunto = Column(String(500, collation='SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    texto_vista_previa = Column(String(500, collation='SQL_Latin1_General_CP1_CI_AS'))
    titulo = Column(String(255, collation='SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    texto = Column(Text(collation='SQL_Latin1_General_CP1_CI_AS'), nullable=False)
    imagen = Column(String(255, collation='SQL_Latin1_General_CP1_CI_AS'))
    fecha_creacion = Column(DateTime, default=datetime.now)
    
    def __repr__(self):
        return f"<Campana(nombre='{self.nombre_campana}', asunto='{self.asunto}')>"

# Crear tablas si no existen
try:
    Base.metadata.create_all(engine)
    print("✅ Tablas creadas o verificadas exitosamente")
except Exception as e:
    print(f"⚠️ Error al crear tablas: {e}")

@app.route('/')
def index():
    return render_template('formulario.html')

@app.route('/campanas')
def listar_campanas():
    session = Session()
    try:
        campanas = session.query(Campana).order_by(Campana.fecha_creacion.desc()).all()
        return render_template('lista_campanas.html', campanas=campanas)
    except Exception as e:
        print(f"❌ Error al listar campañas: {e}")
        return f"Error al listar campañas: {str(e)}", 500
    finally:
        session.close()

@app.route('/enviar', methods=['POST'])
def enviar():
    session = Session()
    try:
        # Capturar datos del formulario
        nombre_campana = request.form.get('nombre_campana')
        asunto = request.form.get('asunto')
        texto_vista_previa = request.form.get('texto_vista_previa')
        titulo = request.form.get('titulo')
        texto = request.form.get('texto')
        
        # Manejar la imagen subida
        imagen = request.files.get('imagen')
        imagen_filename = None
        if imagen and imagen.filename:
            imagen_filename = imagen.filename
            imagen.save(os.path.join(app.config['UPLOAD_FOLDER'], imagen_filename))
        
        # Crear nueva campaña en la base de datos
        nueva_campana = Campana(
            nombre_campana=nombre_campana,
            asunto=asunto,
            texto_vista_previa=texto_vista_previa,
            titulo=titulo,
            texto=texto,
            imagen=imagen_filename
        )
        
        session.add(nueva_campana)
        session.commit()
        
        campana_id = nueva_campana.id
        print(f"✅ Campaña guardada con ID: {campana_id}")
        
        return render_template('confirmacion.html', 
                             nombre_campana=nombre_campana,
                             asunto=asunto,
                             texto_vista_previa=texto_vista_previa,
                             titulo=titulo,
                             texto=texto,
                             imagen=imagen_filename,
                             campana_id=campana_id)
    
    except Exception as e:
        session.rollback()
        print(f"❌ Error al guardar campaña: {e}")
        return f"Error al guardar la campaña: {str(e)}", 500
    
    finally:
        session.close()

if __name__ == '__main__':
    print(f"📁 Directorio base: {BASE_DIR}")
    print(f"📁 Carpeta de templates: {BASE_DIR / 'templates'}")
    print(f"📁 Carpeta de uploads: {app.config['UPLOAD_FOLDER']}")
    print("🚀 Iniciando servidor Flask...")
    app.run(debug=True, host='0.0.0.0', port=5000)