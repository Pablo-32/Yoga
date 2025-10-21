"""from app import app
from models import db, Nivel, Estilo, Video

with app.app_context():
    # Crear solo las tablas que faltan, sin borrar datos existentes
    db.create_all()

    # Crear niveles si no existen
    if Nivel.query.count() == 0:
        principiante = Nivel(nombre="Principiante")
        intermedio = Nivel(nombre="Intermedio")
        avanzado = Nivel(nombre="Avanzado")
        db.session.add_all([principiante, intermedio, avanzado])
        db.session.commit()
    else:
        principiante = Nivel.query.filter_by(nombre="Principiante").first()
        intermedio = Nivel.query.filter_by(nombre="Intermedio").first()
        avanzado = Nivel.query.filter_by(nombre="Avanzado").first()

    # Crear estilos si no existen
    if Estilo.query.count() == 0:
        hatha = Estilo(nombre="Hatha")
        vinyasa = Estilo(nombre="Vinyasa")
        kundalini = Estilo(nombre="Kundalini")
        db.session.add_all([hatha, vinyasa, kundalini])
        db.session.commit()
    else:
        hatha = Estilo.query.filter_by(nombre="Hatha").first()
        vinyasa = Estilo.query.filter_by(nombre="Vinyasa").first()
        kundalini = Estilo.query.filter_by(nombre="Kundalini").first()

    # Insertar videos solo si no existen
    if Video.query.count() == 0:
        videos = [
            Video(
                titulo="Yoga principiante - Hatha",
                url="https://www.youtube.com/watch?v=AGjOuaFCQrg",
                nivel_id=principiante.id,
                estilo_id=hatha.id
            ),
            Video(
                titulo="Yoga principiante - Vinyasa",
                url="https://www.youtube.com/watch?v=7bGma50aUlI",
                nivel_id=principiante.id,
                estilo_id=vinyasa.id
            ),
            Video(
                titulo="Yoga intermedio - Kundalini",
                url="https://www.youtube.com/watch?v=6m-wDwg6NRY&list=PLqDSr_S2arh0UhuGL-DVWpn6RaKdIYAeU",
                nivel_id=principiante.id,
                estilo_id=kundalini.id
            )
        ]

        db.session.add_all(videos)
        db.session.commit()

"""

from app import app
from models import db, Nivel, Estilo, Video

with app.app_context():
    db.create_all()

    # Niveles
    niveles_data = ["Principiante", "Intermedio", "Avanzado"]
    niveles = {}
    for nombre in niveles_data:
        nivel = Nivel.query.filter_by(nombre=nombre).first()
        if not nivel:
            nivel = Nivel(nombre=nombre)
            db.session.add(nivel)
            db.session.commit()  # ⚠️ ya persiste y mantiene la sesión
        niveles[nombre] = nivel.id  # Guardamos solo el ID

    # Estilos
    estilos_data = ["Hatha", "Vinyasa", "Kundalini"]
    estilos = {}
    for nombre in estilos_data:
        estilo = Estilo.query.filter_by(nombre=nombre).first()
        if not estilo:
            estilo = Estilo(nombre=nombre)
            db.session.add(estilo)
            db.session.commit()
        estilos[nombre] = estilo.id  # Guardamos solo el ID

    # Borrar todos los videos existentes
    Video.query.delete()
    db.session.commit()

    # Videos nuevos
    videos_data = [
    # Hatha
    ("Yoga principiante - Hatha", "https://drive.google.com/file/d/1JEUbQ5T3DWrRCDeqpVpS3faFnV38p7m7/view?usp=sharing", "Principiante", "Hatha"),
    ("Yoga intermedio - Hatha", "https://www.youtube.com/embed/PqVGI2b-zqk?si=yr37nC1X5lYZRd1y", "Intermedio", "Hatha"),
    ("Yoga avanzado 1 - Hatha", "https://www.youtube.com/embed/Nspb0_3E1QU?si=U2ScaSJrt96ZumZj""Avanzado", "Hatha"),
    ("Yoga avanzado 2 - Hatha", "https://www.youtube.com/embed/YUB4v5IH0Sw?si=vybSWNaamWUDkbCC", "Avanzado", "Hatha"),

    # Vinyasa
    ("Yoga principiante - Vinyasa", "https://www.youtube.com/embed/v7AYKMP6rOE", "Principiante", "Vinyasa"),
    ("Yoga intermedio - Vinyasa", "https://www.youtube.com/embed/wddhjaTmAwc?si=VCztp3EwxoUdNlY9", "Intermedio", "Vinyasa"),
    ("Yoga avanzado - Vinyasa", "https://www.youtube.com/embed/s3M_MMUeAHA?si=Z5x4yCf9b3G-wsNi", "Avanzado", "Vinyasa"),

    # Kundalini
    ("Yoga principiante - Kundalini", "https://www.youtube.com/embed/wnNjubA4n5s?si=krfeGSqNhnZA9_6q", "Principiante", "Kundalini"),
    ("Yoga intermedio - Kundalini", "https://www.youtube.com/embed/F2IN6CjyoYE?si=x_U9U6wIWFrtZAAE", "Intermedio", "Kundalini"),
    ("Yoga avanzado - Kundalini", "https://www.youtube.com/embed/HXGgwxn4UAs?si=7Y3xM4n-HXSrVHRl", "Avanzado", "Kundalini"),
]

    for titulo, url, nivel_nombre, estilo_nombre in videos_data:
        db.session.add(Video(
            titulo=titulo,
            url=url,
            nivel_id=niveles[nivel_nombre],   # ya es el ID
            estilo_id=estilos[estilo_nombre] # ya es el ID
        ))

    db.session.commit()
    print("Videos reiniciados correctamente.")



















































































































































    
    

    

    
    
    
    
    

    
    
    
    
    
    
    
    
    

    
    
































































































































