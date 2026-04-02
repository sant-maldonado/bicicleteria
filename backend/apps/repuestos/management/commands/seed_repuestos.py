from django.core.management.base import BaseCommand
from apps.repuestos.models import CategoriaRepuesto, Repuesto
from apps.bikes.models import Marca


class Command(BaseCommand):
    help = 'Carga datos de ejemplo de repuestos'

    def handle(self, *args, **options):
        self.stdout.write('Creando categorias de repuestos...')
        categorias_data = [
            'Frenos', 'Transmision', 'Neumaticos', 'Cubiertas',
            'Cadenas', 'Sillin', 'Manubrio', 'Horquillas',
        ]
        categorias = {}
        for nombre in categorias_data:
            cat, _ = CategoriaRepuesto.objects.get_or_create(nombre=nombre)
            categorias[nombre] = cat
            self.stdout.write(f'  - {nombre}')

        self.stdout.write('Usando marcas existentes...')
        marcas = {}
        for marca in Marca.objects.all():
            marcas[marca.nombre] = marca

        self.stdout.write('Creando repuestos...')
        repuestos_data = [
            {'nombre': 'Deore BR-M6100', 'descripcion': 'Freno de disco hidraulico trasero, pinza de 2 pistones, compatible con discos 160-180mm.', 'precio': 35000, 'stock': 20, 'marca': 'Shimano', 'categoria': 'Frenos', 'destacado': True},
            {'nombre': 'MT200 Set', 'descripcion': 'Set de frenos hidraulicos delantero y trasero, con discos de 160mm incluidos.', 'precio': 55000, 'stock': 15, 'marca': 'Shimano', 'categoria': 'Frenos'},
            {'nombre': 'Pastillas B01S', 'descripcion': 'Juego de pastillas organicas para frenos Shimano, frenado progresivo y silencioso.', 'precio': 8500, 'stock': 60, 'marca': 'Shimano', 'categoria': 'Frenos'},
            {'nombre': 'Disco RT56 160mm', 'descripcion': 'Disco de freno de 160mm con sistema Center Lock, acero inoxidable.', 'precio': 12000, 'stock': 40, 'marca': 'Shimano', 'categoria': 'Frenos'},
            {'nombre': 'Deore RD-M6100', 'descripcion': 'Cambio trasero 12v Shadow+, tecnologia Shadow+ para mayor estabilidad de cadena.', 'precio': 42000, 'stock': 12, 'marca': 'Shimano', 'categoria': 'Transmision', 'destacado': True},
            {'nombre': 'Deore SL-M6100', 'descripcion': 'Manija de cambio 12v rapidfire plus, display optico de posicion.', 'precio': 22000, 'stock': 18, 'marca': 'Shimano', 'categoria': 'Transmision'},
            {'nombre': '105 FD-R7000', 'descripcion': 'Desviador delantero para ruta 2x11v, accionamiento lateral para mayor rigidez.', 'precio': 28000, 'stock': 10, 'marca': 'Shimano', 'categoria': 'Transmision'},
            {'nombre': 'Cassette M6100 10-51', 'descripcion': 'Cassette 12v Hyperglide+ con rango 10-51, diseño optimizado para cambios suaves.', 'precio': 38000, 'stock': 14, 'marca': 'Shimano', 'categoria': 'Transmision'},
            {'nombre': 'Smart Sam 29x2.25', 'descripcion': 'Cubierta todo terreno con protector RaceGuard, traccion optimizada en seco y mojado.', 'precio': 18000, 'stock': 30, 'marca': 'Scott', 'categoria': 'Cubiertas', 'destacado': True},
            {'nombre': 'Marathon Plus 700x32', 'descripcion': 'Cubierta antipinchazos con tecnologia SmartGuard, ideal para urbano y trekking.', 'precio': 22000, 'stock': 25, 'marca': 'Specialized', 'categoria': 'Cubiertas'},
            {'nombre': 'Rocket Ron 29x2.25', 'descripcion': 'Cubierta de carreras XC con compuesto Addix Speed, bajo rodado y agarre.', 'precio': 32000, 'stock': 15, 'marca': 'Scott', 'categoria': 'Cubiertas'},
            {'nombre': 'Turbo Cotton 700x26', 'descripcion': 'Cubierta de ruta de algodon con compuesto Gripton, maxima velocidad y comfort.', 'precio': 28000, 'stock': 20, 'marca': 'Specialized', 'categoria': 'Cubiertas'},
            {'nombre': 'Camara Presta 29', 'descripcion': 'Camara de aire 29x2.10-2.40 valvula Presta, butyl de alta calidad.', 'precio': 3500, 'stock': 80, 'marca': 'Giant', 'categoria': 'Neumaticos'},
            {'nombre': 'Camara Schrader 700', 'descripcion': 'Camara de ruta 700x23-25 valvula Schrader, resistente a pinchazos.', 'precio': 3000, 'stock': 70, 'marca': 'Giant', 'categoria': 'Neumaticos'},
            {'nombre': 'CN-HG 601 12v', 'descripcion': 'Cadena 12 velocidades con tecnologia Hyperglide+, 126 eslabones, con pin de conexion.', 'precio': 15000, 'stock': 35, 'marca': 'Shimano', 'categoria': 'Cadenas', 'destacado': True},
            {'nombre': 'CN-E6090 E-Bike', 'descripcion': 'Cadena reforzada para e-bike, compatible 9/10/11v, mayor resistencia a la tension.', 'precio': 12000, 'stock': 28, 'marca': 'Shimano', 'categoria': 'Cadenas'},
            {'nombre': 'Power Comp', 'descripcion': 'Sillin anatomico con tecnologia Body Geometry, canaleta central, gel de densidad dual.', 'precio': 45000, 'stock': 10, 'marca': 'Specialized', 'categoria': 'Sillin', 'destacado': True},
            {'nombre': 'X-Bow Race', 'descripcion': 'Sillin ligero con rails de titanio, tapizado en microfibra, peso 220g.', 'precio': 35000, 'stock': 12, 'marca': 'Scott', 'categoria': 'Sillin'},
            {'nombre': 'Contact SLR', 'descripcion': 'Sillin de carbono con canaleta central, rails de carbono, peso ultraligero 145g.', 'precio': 85000, 'stock': 5, 'marca': 'Giant', 'categoria': 'Sillin'},
            {'nombre': 'Pro Vibe Carbon', 'descripcion': 'Manubrio de carbono compact drop 80mm reach, diametro 31.8mm, peso 195g.', 'precio': 95000, 'stock': 8, 'marca': 'Scott', 'categoria': 'Manubrio', 'destacado': True},
            {'nombre': 'Contact SL 720mm', 'descripcion': 'Manubrio flat de aluminio 720mm, diametro 31.8mm, rise 15mm, para MTB.', 'precio': 22000, 'stock': 25, 'marca': 'Giant', 'categoria': 'Manubrio'},
            {'nombre': 'Recon Gold RL 29', 'descripcion': 'Horquilla de suspension 29", 100mm de recorrido, bloqueo remoto, eje 15x110.', 'precio': 280000, 'stock': 4, 'marca': 'Scott', 'categoria': 'Horquillas', 'destacado': True},
            {'nombre': 'Judy Gold RL 29', 'descripcion': 'Horquilla 29" con 100mm de recorrido, bloqueo por corona, eje QR.', 'precio': 195000, 'stock': 6, 'marca': 'Scott', 'categoria': 'Horquillas'},
        ]

        for data in repuestos_data:
            marca = marcas.get(data.pop('marca'))
            categoria = categorias[data.pop('categoria')]
            if marca:
                Repuesto.objects.get_or_create(
                    nombre=data['nombre'],
                    marca=marca,
                    defaults={**data, 'marca': marca, 'categoria': categoria}
                )
                self.stdout.write(f'  - {marca.nombre} {data["nombre"]}')

        self.stdout.write(self.style.SUCCESS('\nRepuestos de ejemplo cargados!'))
