from vpython import canvas, color, distant_light, vector, rate
from esfera import Sphere3D
from estacionEspacial import EstacionEspacial 

if __name__ == '__main__':

    scene = canvas(
        title="<b>Esfera Inclinada y Estación Espacial (Módulo Unity)</b>",
        width=1000,
        height=700,
        background=color.black,
        center=vector(0, 0, 0)
    )
    
    scene.lights = [] 
    
    luz_solar = distant_light(
        direction=vector(1, 0, -0.2), 
        color=vector(1.0, 1.0, 0.9) 
    )
    
    scene.ambient = color.gray(0.15)

    # Creamos el planeta
    mi_esfera = Sphere3D(radius=2.0, name="Planeta Lab")
    
    # Creamos la estación espacial (Radio del planeta es 2.0, la órbita estará a 3.2)
    estacion = EstacionEspacial(distancia_orbita=3.2, escala=1.0)

    scene.append_to_caption("\n  Arrastra con el mouse para orbitar la cámara. La estación sigue el Ecuador inclinado.")
    
    while True:
        rate(60)
        
        # 1. Rotación del planeta sobre su propio eje
        mi_esfera.rotate_all(angle=0.005, axis=mi_esfera.eje_axial)
        
        # 2. Traslación de la estación alrededor del planeta (Eje inclinado)
        # Velocidad de traslación: 0.015 radianes por frame
        estacion.actualizar_orbita(velocidad=0.015, eje_inclinado=mi_esfera.eje_axial)