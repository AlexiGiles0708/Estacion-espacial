from vpython import sphere, vector, color, ring, label
import math

class Sphere3D:
    """Esfera geométrica con propiedades de material de Phong, inclinación y texturas de continentes."""

    def __init__(self, radius: float, name: str = "esfera"):
        if radius <= 0:
            raise ValueError("El radio debe ser un valor positivo.")
        self.radius = radius
        self.name = name
        self.objects = []

        angulo_inclinacion = math.radians(24)
        # Vector del Polo Norte inclinado
        self.eje_axial = vector(math.sin(angulo_inclinacion), math.cos(angulo_inclinacion), 0)

        # 1. LINK DE LA TEXTURA DE LOS CONTINENTES
        # Esta imagen envuelve la esfera. Usamos una versión con relieve continental.
        url_textura = "planeta.jpg"

        # 2. ESFERA PRINCIPAL CON MAPEO DE TEXTURA
        # El parámetro 'texture' proyecta automáticamente el mapa de los continentes.
        self.visual = sphere(
            pos=vector(0, 0, 0),
            radius=self.radius,
            texture=url_textura,
            shininess=0.4,
            emissive=False
        )
        
        # 1. Corregir desplazamiento horizontal de la textura
        OFFSET_LONGITUD = -131

        self.visual.rotate(
            angle=math.radians(OFFSET_LONGITUD),
            axis=vector(0, 1, 0),
            origin=vector(0, 0, 0)
        )
        self.visual.rotate(
            angle=angulo_inclinacion,
            axis=vector(0, 0, 1),
            origin=vector(0, 0, 0)
        )
        
        self.objects.append(self.visual)


        # LÍNEAS DE LATITUD
        num_lat = 6 
        for i in range(1, num_lat):
            angle = math.pi * i / num_lat
            distancia_centro = self.radius * math.cos(angle)
            r = self.radius * math.sin(angle)
            posicion_anillo = self.eje_axial * distancia_centro
            
            ring_lat = ring(
                pos=posicion_anillo,
                axis=self.eje_axial,
                radius=r * 1.002,            
                thickness=self.radius * 0.008,
                color=color.white,
                opacity=0.25
            )
            self.objects.append(ring_lat)

        # LÍNEAS DE LONGITUD
        num_lon = 6
        for i in range(num_lon):
            angle = math.pi * i / num_lon
            eje_perpendicular = vector(math.cos(angulo_inclinacion), -math.sin(angulo_inclinacion), 0)
            eje_meridiano = eje_perpendicular.rotate(angle=angle, axis=self.eje_axial)
            
            ring_lon = ring(
                pos=vector(0, 0, 0),
                axis=eje_meridiano,
                radius=self.radius * 1.002,  # Flota milimétricamente sobre los continentes
                thickness=self.radius * 0.008,
                color=color.white,
                opacity=0.25
            )
            self.objects.append(ring_lon)

        # ECUADOR DESTACADO
        ecuador = ring(
            pos=vector(0, 0, 0),
            axis=self.eje_axial,
            radius=self.radius * 1.003,      # Un toque más afuera para destacar sobre el relieve
            thickness=self.radius * 0.015,
            color=color.red,
            opacity=0.5
            )
        self.objects.append(ecuador)

        

    def rotate_all(self, angle, axis):
        for obj in self.objects:
            obj.rotate(angle=angle, axis=axis, origin=vector(0, 0, 0))