from vpython import cylinder, vector, color, compound
import math

class EstacionEspacial:
    """Representa una estación espacial cilíndrica (Módulo Unity) en órbita."""

    def __init__(self, distancia_orbita: float, escala: float = 0.4):
        self.distancia_orbita = distancia_orbita
        self.angulo_orbita = 0.0  # Ángulo inicial de traslación
        
        # --- DISEÑO SIMPLIFICADO DEL MÓDULO UNITY ---
        # 1. Cuerpo cilíndrico principal (Gris metálico anodizado)
        cuerpo_principal = cylinder(
            pos=vector(-0.5, 0, 0),
            axis=vector(0.5, 0, 0),
            radius=0.25 * escala,
            color=vector(0.75, 0.75, 0.8),
            shininess=0.9
        )
        
        # 2. Adaptador de acoplamiento frontal (Cilindro más delgado y oscuro)
        adaptador_acople = cylinder(
            pos=vector(0.04, 0, 0),
            axis=vector(0.18, 0, 0),
            radius=0.15 * escala,
            color=vector(0.2, 0.2, 0.25),
            shininess=0.6
        )

        # Fusionamos las geometrías en un solo objeto compuesto
        self.visual = compound([cuerpo_principal, adaptador_acople])
        
        # Posición inicial en el espacio
        self.visual.pos = vector(self.distancia_orbita, 0, 0)

    def actualizar_orbita(self, velocidad: float, eje_inclinado: vector):
        """Calcula la traslación de la estación sobre el plano del ecuador inclinado."""
        self.angulo_orbita += velocidad
        
        # 1. Calcular órbita plana en el plano X-Z
        x_plano = self.distancia_orbita * math.cos(self.angulo_orbita)
        z_plano = self.distancia_orbita * math.sin(self.angulo_orbita)
        posicion_plana = vector(x_plano, 0, z_plano)
        
        # 2. Reorientar la posición para que coincida con la inclinación de 24° del planeta
        # Usamos el eje Y original vector(0,1,0) como punto de partida para rotar hacia el eje axial
        eje_y_original = vector(0, 1, 0)
        self.visual.pos = posicion_plana.rotate(angle=eje_y_original.diff_angle(eje_inclinado), 
                                                axis=vector(0, 0, 1))
        
        # 3. Orientar la estación para que apunte hacia la dirección de su movimiento (Efecto aerodinámico/órbita)
        self.visual.axis = eje_inclinado.cross(self.visual.pos).norm()