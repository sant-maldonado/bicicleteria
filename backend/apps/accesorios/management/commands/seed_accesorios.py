from django.core.management.base import BaseCommand
from apps.accesorios.models import CategoriaAccesorio, Accesorio
from apps.bikes.models import Marca


class Command(BaseCommand):
    help = 'Carga datos de ejemplo de accesorios'

    def handle(self, *args, **options):
        self.stdout.write('Creando categorias de accesorios...')
        categorias_data = [
            'Cascos', 'Luces', 'Candados', 'Portaequipajes',
            'Bicicleteros', 'Calzado', 'Indumentaria', 'GPS y Computadoras',
        ]
        categorias = {}
        for nombre in categorias_data:
            cat, _ = CategoriaAccesorio.objects.get_or_create(nombre=nombre)
            categorias[nombre] = cat
            self.stdout.write(f'  - {nombre}')

        self.stdout.write('Creando marcas de accesorios...')
        marcas_data = ['Giro', 'Cat Eye', 'Kryptonite', 'Topeak', 'Shimano', 'Garmin', 'Rockbros', 'Bell']
        marcas = {}
        for nombre in marcas_data:
            marca, _ = Marca.objects.get_or_create(nombre=nombre)
            marcas[nombre] = marca
            self.stdout.write(f'  - {nombre}')

        self.stdout.write('Creando accesorios...')
        accesorios_data = [
            {'nombre': 'Aether MIPS', 'descripcion': 'Casco de gama alta con tecnologia MIPS, ventilacion optimizada y ajuste de 360 grados.', 'precio': 85000, 'stock': 15, 'marca': 'Giro', 'categoria': 'Cascos', 'destacado': True},
            {'nombre': 'Isode MIPS', 'descripcion': 'Casco urbano con MIPS, diseño compacto y elegante para uso diario.', 'precio': 45000, 'stock': 20, 'marca': 'Giro', 'categoria': 'Cascos'},
            {'nombre': 'Ventura Aero', 'descripcion': 'Casco aerodinamico para ruta con 22 ventilaciones y visera integrada.', 'precio': 38000, 'stock': 18, 'marca': 'Bell', 'categoria': 'Cascos'},
            {'nombre': 'Volt 800', 'descripcion': 'Luz delantera USB recargable con 800 lumenes, 5 modos de iluminacion.', 'precio': 25000, 'stock': 30, 'marca': 'Cat Eye', 'categoria': 'Luces', 'destacado': True},
            {'nombre': 'Rapid X2', 'descripcion': 'Luz trasera recargable con 50 lumenes, modo dia y noche, visible a 2km.', 'precio': 18000, 'stock': 35, 'marca': 'Cat Eye', 'categoria': 'Luces'},
            {'nombre': 'HL1800', 'descripcion': 'Luz delantera potente con 1800 lumenes, bateria de larga duracion, ideal para MTB nocturno.', 'precio': 42000, 'stock': 12, 'marca': 'Cat Eye', 'categoria': 'Luces'},
            {'nombre': 'Set Iluminacion L1', 'descripcion': 'Kit de luces delantera y trasera con 400 lumenes, USB recargable, impermeable.', 'precio': 12000, 'stock': 50, 'marca': 'Rockbros', 'categoria': 'Luces'},
            {'nombre': 'New York Lock', 'descripcion': 'Candado U de alta seguridad con disco, certificacion Sold Gold, ideal para zonas de riesgo.', 'precio': 65000, 'stock': 10, 'marca': 'Kryptonite', 'categoria': 'Candados', 'destacado': True},
            {'nombre': 'Evolution Mini', 'descripcion': 'Candado U compacto con cable extensor, nivel de seguridad 7/10.', 'precio': 35000, 'stock': 25, 'marca': 'Kryptonite', 'categoria': 'Candados'},
            {'nombre': 'Keeper 585', 'descripcion': 'Candado de combinacion con cable de 12mm, resistente al corte.', 'precio': 15000, 'stock': 40, 'marca': 'Kryptonite', 'categoria': 'Candados'},
            {'nombre': 'BackLoader 15L', 'descripcion': 'Bolsa de asiento impermeable de 15 litros, sistema de enganche rapido.', 'precio': 48000, 'stock': 14, 'marca': 'Topeak', 'categoria': 'Portaequipajes', 'destacado': True},
            {'nombre': 'FrontLoader 8L', 'descripcion': 'Bolsa delantera impermeable de 8 litros para bikepacking.', 'precio': 38000, 'stock': 16, 'marca': 'Topeak', 'categoria': 'Portaequipajes'},
            {'nombre': 'MTX TrunkBag', 'descripcion': 'Bolsa de portaequipajes con expansion lateral, capacidad 7L expandible a 15L.', 'precio': 32000, 'stock': 20, 'marca': 'Topeak', 'categoria': 'Portaequipajes'},
            {'nombre': 'RideCase', 'descripcion': 'Soporte para smartphone con rotacion 360, compatible con iPhone y Android.', 'precio': 18000, 'stock': 45, 'marca': 'Topeak', 'categoria': 'Bicicleteros'},
            {'nombre': 'TR50 Bottle', 'descripcion': 'Botella termica de 750ml con aislamiento doble pared, mantiene frio 24hs.', 'precio': 12000, 'stock': 60, 'marca': 'Topeak', 'categoria': 'Bicicleteros'},
            {'nombre': 'AM5 SPD', 'descripcion': 'Zapatillas de ciclismo con sistema SPD, suela rígida de nylon, cierre con velcro.', 'precio': 95000, 'stock': 8, 'marca': 'Shimano', 'categoria': 'Calzado', 'destacado': True},
            {'nombre': 'RC3 SPD-SL', 'descripcion': 'Zapatillas de ruta con suela de carbono reforzada, cierre BOA.', 'precio': 145000, 'stock': 5, 'marca': 'Shimano', 'categoria': 'Calzado'},
            {'nombre': 'Maillot Team', 'descripcion': 'Maillot de ciclismo con tecnología DryFit, 3 bolsillos traseros, cierre completo.', 'precio': 35000, 'stock': 25, 'marca': 'Shimano', 'categoria': 'Indumentaria'},
            {'nombre': 'Short Pro', 'descripcion': 'Short de ciclismo con badana gel de densidad dual, tirantes siliconados.', 'precio': 42000, 'stock': 22, 'marca': 'Shimano', 'categoria': 'Indumentaria'},
            {'nombre': 'Edge 540', 'descripcion': 'Computadora GPS con pantalla de 2.6", navegacion turn-by-turn, ClimbPro, hasta 26h bateria.', 'precio': 280000, 'stock': 6, 'marca': 'Garmin', 'categoria': 'GPS y Computadoras', 'destacado': True},
            {'nombre': 'Edge 130 Plus', 'descripcion': 'GPS compacto con pantalla MIP, sensor de frecuencia cardiaca, seguimiento de rendimiento.', 'precio': 165000, 'stock': 10, 'marca': 'Garmin', 'categoria': 'GPS y Computadoras'},
            {'nombre': 'Cadence Sensor 2', 'descripcion': 'Sensor de cadencia Bluetooth y ANT+, bateria de 12 meses, fácil instalación.', 'precio': 28000, 'stock': 35, 'marca': 'Garmin', 'categoria': 'GPS y Computadoras'},
        ]

        for data in accesorios_data:
            marca = marcas[data.pop('marca')]
            categoria = categorias[data.pop('categoria')]
            Accesorio.objects.get_or_create(
                nombre=data['nombre'],
                marca=marca,
                defaults={**data, 'marca': marca, 'categoria': categoria}
            )
            self.stdout.write(f'  - {marca.nombre} {data["nombre"]}')

        self.stdout.write(self.style.SUCCESS('\nAccesorios de ejemplo cargados!'))
