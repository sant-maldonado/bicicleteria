from django.core.management.base import BaseCommand
from apps.servicios.models import Servicio


class Command(BaseCommand):
    help = 'Carga datos de ejemplo de servicios'

    def handle(self, *args, **options):
        self.stdout.write('Creando servicios...')
        servicios_data = [
            {'nombre': 'Service Completo', 'descripcion': 'Revisión integral de toda la bicicleta: frenos, cambios, ruedas, torque de tornillería, lubricación de cadena y ajuste general.', 'precio': 25000, 'duracion': '2-3 horas', 'destacado': True},
            {'nombre': 'Service Basico', 'descripcion': 'Revisión de frenos, cambios, presión de cubiertas y lubricación de cadena.', 'precio': 12000, 'duracion': '1 hora'},
            {'nombre': 'Ajuste de Frenos', 'descripcion': 'Alineación de pastillas/disco, ajuste de tensión de cable o sangrado de frenos hidráulicos.', 'precio': 8000, 'duracion': '30 minutos'},
            {'nombre': 'Ajuste de Cambios', 'descripcion': 'Indexación de cambios delantero y trasero, ajuste de tensión de cables y limites.', 'precio': 7000, 'duracion': '30 minutos'},
            {'nombre': 'Armado de Rueda', 'descripcion': 'Enrayado completo, centrado y tensado de rueda con rayos nuevos.', 'precio': 15000, 'duracion': '1-2 horas'},
            {'nombre': 'Armado Completo de Bici', 'descripcion': 'Armado de bicicleta nueva desde cero, incluye ajuste de todos los componentes.', 'precio': 35000, 'duracion': '3-4 horas', 'destacado': True},
            {'nombre': 'Sangrado de Frenos', 'descripcion': 'Sangrado completo del sistema de frenos hidráulicos con fluido nuevo.', 'precio': 10000, 'duracion': '45 minutos'},
            {'nombre': 'Cambio de Cadena y Cassette', 'descripcion': 'Reemplazo de cadena y cassette, incluye ajuste de cambios.', 'precio': 18000, 'duracion': '1 hora'},
            {'nombre': 'Instalacion de Accesorios', 'descripcion': 'Montaje de accesorios (portaequipajes, luces, guardabarros, etc).', 'precio': 5000, 'duracion': '30 minutos'},
            {'nombre': 'Pintura y Estetica', 'descripcion': 'Limpieza profunda, pulido de cuadro, protección de vinilo y detalles estéticos.', 'precio': 20000, 'duracion': '4 horas'},
            {'nombre': 'Service E-Bike', 'descripcion': 'Service especializado para bicicletas eléctricas: revisión de motor, batería, display y componentes mecánicos.', 'precio': 40000, 'duracion': '3-4 horas', 'destacado': True},
            {'nombre': 'Diagnostico General', 'descripcion': 'Evaluación completa del estado de la bicicleta con informe detallado de lo que necesita.', 'precio': 5000, 'duracion': '30 minutos'},
        ]

        for data in servicios_data:
            Servicio.objects.get_or_create(
                nombre=data['nombre'],
                defaults=data
            )
            self.stdout.write(f'  - {data["nombre"]}')

        self.stdout.write(self.style.SUCCESS('\nServicios de ejemplo cargados!'))
