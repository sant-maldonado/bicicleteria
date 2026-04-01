from django.core.management.base import BaseCommand
from apps.bikes.models import Categoria, Marca, Bicicleta
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = 'Carga datos de ejemplo en la base de datos'

    def handle(self, *args, **options):
        self.stdout.write('Creando categorias...')
        categorias_data = [
            {'nombre': 'Montaña', 'descripcion': 'Bicicletas para todo terreno y senderos'},
            {'nombre': 'Ruta', 'descripcion': 'Bicicletas de velocidad para asfalto'},
            {'nombre': 'Urbanas', 'descripcion': 'Ideales para desplazamientos en ciudad'},
            {'nombre': 'Electricas', 'descripcion': 'Bicicletas con asistencia electrica'},
            {'nombre': 'Infantiles', 'descripcion': 'Bicicletas para los mas chicos'},
        ]
        categorias = {}
        for cat_data in categorias_data:
            cat, _ = Categoria.objects.get_or_create(nombre=cat_data['nombre'], defaults=cat_data)
            categorias[cat.nombre] = cat
            self.stdout.write(f'  - {cat.nombre}')

        self.stdout.write('Creando marcas...')
        marcas_data = [
            'Trek', 'Specialized', 'Giant', 'Scott', 'Merida',
            'Olympus', 'Venzo', 'Raleigh', 'GW', 'Olmo',
        ]
        marcas = {}
        for marca_nombre in marcas_data:
            marca, _ = Marca.objects.get_or_create(nombre=marca_nombre)
            marcas[marca_nombre] = marca
            self.stdout.write(f'  - {marca_nombre}')

        self.stdout.write('Creando bicicletas...')
        bicicletas_data = [
            {'nombre': 'Marlin 5', 'descripcion': 'Bicicleta de montaña entry-level con frenos de disco hidraulicos, ideal para principiantes que quieren explorar senderos.', 'precio': 450000, 'stock': 8, 'tipo': 'MTB', 'marca': 'Trek', 'categoria': 'Montaña', 'destacada': True},
            {'nombre': 'Rockhopper Comp', 'descripcion': 'Cuadro de aluminio premium, horquilla con 100mm de recorrido, transmision Shimano 2x8.', 'precio': 520000, 'stock': 5, 'tipo': 'MTB', 'marca': 'Specialized', 'categoria': 'Montaña', 'destacada': True},
            {'nombre': 'Talon 1', 'descripcion': 'Bicicleta de montaña versatil con cuadro ALUXX, ruedas 29 y horquilla con bloqueo.', 'precio': 380000, 'stock': 12, 'tipo': 'MTB', 'marca': 'Giant', 'categoria': 'Montaña'},
            {'nombre': 'Scale 930', 'descripcion': 'Cuadro de carbono HMF, horquilla RockShox, transmision SRAM NX Eagle 12v.', 'precio': 890000, 'stock': 3, 'tipo': 'MTB', 'marca': 'Scott', 'categoria': 'Montaña', 'destacada': True},
            {'nombre': 'Big Nine 100', 'descripcion': 'Bicicleta de montaña con cuadro de aluminio, frenos de disco mecanicos y 18 velocidades.', 'precio': 320000, 'stock': 15, 'tipo': 'MTB', 'marca': 'Merida', 'categoria': 'Montaña'},
            {'nombre': 'Domane AL 2', 'descripcion': 'Bicicleta de ruta de entrada con cuadro de aluminio, horquilla de carbono y grupo Shimano Claris.', 'precio': 580000, 'stock': 6, 'tipo': 'RUTA', 'marca': 'Trek', 'categoria': 'Ruta', 'destacada': True},
            {'nombre': 'Allez Sport', 'descripcion': 'Cuadro de aluminio E5 premium, grupo Shimano Tiagra 10v, frenos de llanta.', 'precio': 650000, 'stock': 4, 'tipo': 'RUTA', 'marca': 'Specialized', 'categoria': 'Ruta'},
            {'nombre': 'TCR Advanced', 'descripcion': 'Cuadro de carbono, grupo Shimano 105 R7000, peso competitivo de 8.2kg.', 'precio': 1200000, 'stock': 2, 'tipo': 'RUTA', 'marca': 'Giant', 'categoria': 'Ruta', 'destacada': True},
            {'nombre': 'Speedster 10', 'descripcion': 'Bicicleta de ruta con cuadro de aluminio, horquilla carbono, grupo Shimano 105.', 'precio': 780000, 'stock': 3, 'tipo': 'RUTA', 'marca': 'Scott', 'categoria': 'Ruta'},
            {'nombre': 'Reacto 400', 'descripcion': 'Bicicleta aerodinamica de ruta, cuadro de aluminio con detalles de carbono.', 'precio': 720000, 'stock': 5, 'tipo': 'RUTA', 'marca': 'Merida', 'categoria': 'Ruta'},
            {'nombre': 'FX 3 Disc', 'descripcion': 'Bicicleta urbana hibrida con frenos de disco hidraulicos, ideal para ir al trabajo.', 'precio': 350000, 'stock': 10, 'tipo': 'URBANA', 'marca': 'Trek', 'categoria': 'Urbanas', 'destacada': True},
            {'nombre': 'Sirrus 3.0', 'descripcion': 'Cuadro de aluminio, grupo Shimano Alivio, frenos de disco hidraulicos, guardabarros incluidos.', 'precio': 320000, 'stock': 8, 'tipo': 'URBANA', 'marca': 'Specialized', 'categoria': 'Urbanas'},
            {'nombre': 'Escape 2', 'descripcion': 'Bicicleta urbana comoda y eficiente, con portaequipajes y luces integradas.', 'precio': 280000, 'stock': 14, 'tipo': 'URBANA', 'marca': 'Giant', 'categoria': 'Urbanas'},
            {'nombre': 'Sub Cross 20', 'descripcion': 'Bicicleta urbana con suspension, frenos de disco y transmision 3x9.', 'precio': 290000, 'stock': 7, 'tipo': 'URBANA', 'marca': 'Merida', 'categoria': 'Urbanas'},
            {'nombre': 'Allant+ 7', 'descripcion': 'Bicicleta electrica urbana con motor Bosch Performance, autonomia de hasta 100km.', 'precio': 1800000, 'stock': 3, 'tipo': 'ELECTRICA', 'marca': 'Trek', 'categoria': 'Electricas', 'destacada': True},
            {'nombre': 'Turbo Vado', 'descripcion': 'E-bike urbana con motor Specialized 1.2, bateria integrada, pantalla TCD-W.', 'precio': 1650000, 'stock': 4, 'tipo': 'ELECTRICA', 'marca': 'Specialized', 'categoria': 'Electricas'},
            {'nombre': 'Explore E+', 'descripcion': 'Bicicleta electrica trekking, motor SyncDrive, horquilla con suspension, portaequipajes.', 'precio': 1450000, 'stock': 5, 'tipo': 'ELECTRICA', 'marca': 'Giant', 'categoria': 'Electricas'},
            {'nombre': 'eSpresso 400', 'descripcion': 'E-bike urbana con motor Shimano STEPS, frenos de disco hidraulicos, bateria extraible.', 'precio': 1350000, 'stock': 6, 'tipo': 'ELECTRICA', 'marca': 'Merida', 'categoria': 'Electricas'},
            {'nombre': 'Precaliber 20', 'descripcion': 'Bicicleta infantil con ruedas de 20 pulgadas, frenos V-brake, ideal para 6-9 anos.', 'precio': 120000, 'stock': 20, 'tipo': 'INFANTIL', 'marca': 'Trek', 'categoria': 'Infantiles'},
            {'nombre': 'Jett 20', 'descripcion': 'Bicicleta infantil con cuadro ligero, ruedas de 20, frenos de llanta, disponible en varios colores.', 'precio': 135000, 'stock': 18, 'tipo': 'INFANTIL', 'marca': 'Specialized', 'categoria': 'Infantiles'},
            {'nombre': 'ARX 20', 'descripcion': 'Bicicleta infantil ultraligera con ruedas de 20, frenos V-brake, disponible en 4 colores.', 'precio': 110000, 'stock': 25, 'tipo': 'INFANTIL', 'marca': 'Giant', 'categoria': 'Infantiles'},
            {'nombre': 'Matt J. 20', 'descripcion': 'Bicicleta infantil robusta con ruedas de 20, horquilla rigidia, frenos V-brake.', 'precio': 95000, 'stock': 22, 'tipo': 'INFANTIL', 'marca': 'Merida', 'categoria': 'Infantiles'},
            {'nombre': 'Checkpoint ALR 4', 'descripcion': 'Bicicleta gravel con cuadro de aluminio, grupo Shimano GRX, capacidad para ruedas hasta 45mm.', 'precio': 750000, 'stock': 4, 'tipo': 'GRAVEL', 'marca': 'Trek', 'categoria': 'Montaña', 'destacada': True},
            {'nombre': 'Diverge E5', 'descripcion': 'Gravel bike con cuadro de aluminio E5, horquilla de carbono, grupo Shimano Claris.', 'precio': 520000, 'stock': 6, 'tipo': 'GRAVEL', 'marca': 'Specialized', 'categoria': 'Ruta'},
        ]

        for bici_data in bicicletas_data:
            marca = marcas[bici_data.pop('marca')]
            categoria = categorias[bici_data.pop('categoria')]
            Bicicleta.objects.get_or_create(
                nombre=bici_data['nombre'],
                marca=marca,
                defaults={**bici_data, 'marca': marca, 'categoria': categoria}
            )
            self.stdout.write(f'  - {marca.nombre} {bici_data["nombre"]}')

        self.stdout.write('Creando usuario admin...')
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@bicishop.com', 'admin123')
            self.stdout.write('  - admin (pass: admin123)')

        self.stdout.write(self.style.SUCCESS('\nDatos de ejemplo cargados exitosamente!'))
