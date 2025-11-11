import customtkinter as ctk
import numpy as np
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SistemaOptimizacionRedes(ctk.CTk):
    
    def __init__(self):
        super().__init__()
        
        self.title("Optimizador de Redes URL - Nueva Versión")
        self.geometry("1500x950")
        self.configure(fg_color="#1a1a2e")
        
        self.colores = {
            'principal': '#00d4ff',      # Cyan brillante
            'secundario': '#ff6b35',     # Naranja
            'terciario': '#7b68ee',      # Morado medio
            'acento': '#ffd700',         # Dorado
            'success': '#00ff88',        # Verde neón
            'warning': '#ff3366',        # Rosa fuerte
            'bg_main': '#1a1a2e',        # Azul muy oscuro
            'bg_card': '#16213e',        # Azul oscuro
            'bg_light': '#0f3460',       # Azul medio
            'text_main': '#e8e8e8',      # Blanco humo
            'text_sec': '#a8a8a8'        # Gris claro
        }
        
        self.n = 3
        self.A = None
        self.b = None
        self.A_inv = None
        self.x = None
        self.fase = 0
        self.escenarios = []
        self.A_original = None
        self.b_original = None
        
        self.mostrar_bienvenida()
    
    def mostrar_manual_usuario(self):
        ventana = ctk.CTkToplevel(self)
        ventana.title("📖 Manual de Usuario")
        ventana.geometry("1400x900")
        ventana.configure(fg_color=self.colores['bg_main'])
        
        header = ctk.CTkFrame(ventana, fg_color=self.colores['terciario'], 
                             corner_radius=0, height=100)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header,
            text="📖 MANUAL DE USUARIO",
            font=ctk.CTkFont(size=36, weight="bold"),
            text_color="white"
        ).pack(pady=30)
        
        tab_view = ctk.CTkTabview(ventana, height=680,
                                   fg_color=self.colores['bg_card'],
                                   segmented_button_fg_color=self.colores['bg_light'],
                                   segmented_button_selected_color=self.colores['principal'],
                                   segmented_button_selected_hover_color=self.colores['secundario'])
        tab_view.pack(fill="both", expand=True, padx=25, pady=(0, 20))
        
        tab_intro = tab_view.add("🎯 Introducción")
        self.crear_seccion_manual_intro(tab_intro)
        
        tab_guia = tab_view.add("📝 Guía Paso a Paso")
        self.crear_seccion_manual_guia(tab_guia)
        
        tab_func = tab_view.add("⚙️ Funcionalidades")
        self.crear_seccion_manual_funcionalidades(tab_func)
        
        tab_faq = tab_view.add("❓ FAQ")
        self.crear_seccion_manual_faq(tab_faq)
        
        ctk.CTkButton(
            ventana,
            text="✓ CERRAR MANUAL",
            width=250,
            height=60,
            corner_radius=30,
            fg_color=self.colores['success'],
            hover_color=self.colores['principal'],
            text_color=self.colores['bg_main'],
            font=ctk.CTkFont(size=17, weight="bold"),
            command=ventana.destroy
        ).pack(pady=15)
    
    def crear_seccion_manual_intro(self, parent):
        scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=20)
        
        contenido = [
            {
                'titulo': '🌟 Bienvenido al Sistema de Optimización de Redes',
                'color': self.colores['principal'],
                'texto': '''Este software educativo te permite resolver sistemas de ecuaciones lineales aplicados a redes de comunicaciones usando Álgebra Lineal.

El sistema utiliza matrices inversas para optimizar el flujo de datos en una red de nodos interconectados, resolviendo la ecuación:

    A · x = b

Donde:
- A = Matriz de coeficientes (representa las conexiones de la red)
- x = Vector solución (flujo de datos que buscamos)
- b = Vector de demandas (tráfico requerido en cada nodo)'''
            },
            {
                'titulo': '🎓 Objetivo Académico',
                'color': self.colores['secundario'],
                'texto': '''Este proyecto demuestra la aplicación práctica de:

✓ Sistemas de ecuaciones lineales
✓ Matrices inversas y método de Gauss-Jordan
✓ Verificación de soluciones
✓ Interpretación física de resultados matemáticos
✓ Optimización de recursos en redes

Es ideal para estudiantes de Ingeniería que desean comprender cómo el álgebra lineal se aplica en problemas reales de telecomunicaciones.'''
            },
            {
                'titulo': '💻 Requisitos del Sistema',
                'color': self.colores['terciario'],
                'texto': '''• Python 3.8 o superior
- CustomTkinter para la interfaz gráfica
- NumPy para cálculos matriciales
- Matplotlib para gráficos

El sistema es multiplataforma (Windows, macOS, Linux).'''
            }
        ]
        
        for item in contenido:
            self.crear_card_manual(scroll, item['titulo'], item['texto'], item['color'])
    
    def crear_seccion_manual_guia(self, parent):
        scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=20)
        
        pasos = [
            {
                'numero': '1',
                'titulo': 'Pantalla de Inicio',
                'descripcion': 'Haz clic en "⚡ INICIAR SISTEMA" para comenzar.',
                'consejos': ['Lee la introducción para entender el contexto', 
                           'Puedes acceder al manual en cualquier momento']
            },
            {
                'numero': '2',
                'titulo': 'Configuración del Sistema',
                'descripcion': 'Configura tu red de comunicaciones:',
                'consejos': [
                    '• Usa el slider para seleccionar el número de nodos (2-6)',
                    '• Elige "Generar Ejemplo" para valores automáticos',
                    '• Elige "Entrada Manual" para ingresar tus propios datos',
                    '• Haz clic en "CONTINUAR" cuando estés listo'
                ]
            },
            {
                'numero': '3',
                'titulo': 'Ingreso de Datos (Manual)',
                'descripcion': 'Si elegiste entrada manual:',
                'consejos': [
                    '• Ingresa valores en la Matriz A (coeficientes de la red)',
                    '• Valores negativos en diagonal = capacidad de envío',
                    '• Valores positivos fuera diagonal = conexiones',
                    '• Ingresa el Vector b (demandas de cada nodo)',
                    '• Haz clic en "VALIDAR Y CONTINUAR"'
                ]
            },
            {
                'numero': '4',
                'titulo': 'Revisión de Datos',
                'descripcion': 'Verifica la información ingresada:',
                'consejos': [
                    '• Revisa que la Matriz A sea correcta',
                    '• Verifica el Vector b',
                    '• Observa el determinante (debe ser ≠ 0)',
                    '• Haz clic en "ANALIZAR" para ver detalles',
                    '• Haz clic en "COMENZAR RESOLUCIÓN" para continuar'
                ]
            },
            {
                'numero': '5',
                'titulo': 'Análisis del Sistema',
                'descripcion': 'El sistema resolverá automáticamente:',
                'consejos': [
                    '✓ Verifica si la matriz es invertible',
                    '✓ Calcula la matriz inversa A⁻¹',
                    '✓ Muestra el procedimiento Gauss-Jordan completo',
                    '✓ Calcula la solución x = A⁻¹·b',
                    '✓ Verifica que A·x = b',
                    '✓ Interpreta los resultados físicamente',
                    '✓ Muestra gráficos de distribución'
                ]
            },
            {
                'numero': '6',
                'titulo': 'Ver Procedimiento Gauss-Jordan',
                'descripcion': 'Para entender cómo se calculó la inversa:',
                'consejos': [
                    '• Busca el botón "🔬 VER PROCEDIMIENTO GAUSS-JORDAN"',
                    '• Se encuentra en la sección "Matriz Inversa"',
                    '• Verás todos los pasos detallados',
                    '• Puedes copiar o exportar el procedimiento'
                ]
            },
            {
                'numero': '7',
                'titulo': 'Optimización y Simulación',
                'descripcion': 'Explora diferentes escenarios:',
                'consejos': [
                    '• Simula "Carga Alta", "Carga Máxima", etc.',
                    '• Modifica demandas manualmente con sliders',
                    '• Cambia conexiones de la matriz',
                    '• Compara resultados entre escenarios',
                    '• Revisa las recomendaciones del sistema'
                ]
            },
            {
                'numero': '8',
                'titulo': 'Exportar Resultados',
                'descripcion': 'Guarda tu trabajo:',
                'consejos': [
                    '• Usa "💾 Exportar" en cualquier sección',
                    '• Copia el procedimiento Gauss-Jordan',
                    '• Guarda gráficos y comparaciones',
                    '• Exporta todo el análisis completo'
                ]
            }
        ]
        
        for paso in pasos:
            self.crear_card_paso_manual(scroll, paso)
    
    def crear_seccion_manual_funcionalidades(self, parent):
        scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=20)
        
        funcionalidades = [
            {
                'titulo': '🔷 Análisis Matricial Completo',
                'items': [
                    'Verificación de invertibilidad (determinante ≠ 0)',
                    'Cálculo de matriz inversa usando Gauss-Jordan',
                    'Procedimiento paso a paso detallado',
                    'Verificación A × A⁻¹ = I',
                    'Análisis de estructura de la matriz'
                ]
            },
            {
                'titulo': '🔶 Resolución de Sistemas',
                'items': [
                    'Cálculo de solución x = A⁻¹·b',
                    'Verificación A·x = b',
                    'Error de aproximación < 10⁻¹⁰',
                    'Interpretación física de resultados',
                    'Estadísticas de flujo (máx, mín, promedio)'
                ]
            },
            {
                'titulo': '📊 Visualización',
                'items': [
                    'Gráficos de barras comparativos',
                    'Distribución de flujo por nodo',
                    'Comparación demanda vs flujo',
                    'Gráficos de múltiples escenarios',
                    'Colores intuitivos para identificar patrones'
                ]
            },
            {
                'titulo': '⚙️ Simulación de Escenarios',
                'items': [
                    'Escenarios predefinidos (Carga Alta, Máxima, etc.)',
                    'Modificación manual de demandas con sliders',
                    'Modificación de conexiones (Matriz A)',
                    'Comparación automática entre escenarios',
                    'Recomendaciones de optimización'
                ]
            },
            {
                'titulo': '💾 Exportación de Datos',
                'items': [
                    'Exportar procedimiento Gauss-Jordan completo',
                    'Guardar resultados en formato .txt',
                    'Copiar al portapapeles',
                    'Exportar análisis completo con todos los escenarios',
                    'Formato académico listo para reportes'
                ]
            },
            {
                'titulo': '🎨 Interfaz Moderna',
                'items': [
                    'Diseño dark mode profesional',
                    'Navegación intuitiva con tabs',
                    'Botones claramente identificados',
                    'Colores distintivos por sección',
                    'Tooltips y descripciones útiles'
                ]
            }
        ]
        
        for func in funcionalidades:
            card = ctk.CTkFrame(scroll, fg_color=self.colores['bg_light'], corner_radius=15)
            card.pack(fill="x", pady=10)
            
            ctk.CTkLabel(
                card,
                text=func['titulo'],
                font=ctk.CTkFont(size=20, weight="bold"),
                text_color=self.colores['principal']
            ).pack(anchor="w", padx=25, pady=(20, 10))
            
            for item in func['items']:
                item_frame = ctk.CTkFrame(card, fg_color=self.colores['bg_main'], 
                                         corner_radius=8)
                item_frame.pack(fill="x", padx=20, pady=4)
                
                ctk.CTkLabel(
                    item_frame,
                    text=f"✓ {item}",
                    font=ctk.CTkFont(size=13),
                    text_color=self.colores['text_main'],
                    anchor="w"
                ).pack(anchor="w", padx=15, pady=10)
            
            ctk.CTkFrame(card, fg_color="transparent", height=10).pack()
    
    def crear_seccion_manual_faq(self, parent):
        scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=20)
        
        faqs = [
            {
                'pregunta': '❓ ¿Qué significa que una matriz sea invertible?',
                'respuesta': '''Una matriz es invertible cuando su determinante es diferente de cero (det(A) ≠ 0). Esto significa que existe una única solución al sistema de ecuaciones.

En términos de redes: Si la matriz NO es invertible, significa que la configuración de la red tiene problemas estructurales y no se puede resolver de manera única.'''
            },
            {
                'pregunta': '❓ ¿Qué significan los valores negativos en la diagonal?',
                'respuesta': '''En el contexto de redes de comunicaciones, los valores negativos en la diagonal representan la CAPACIDAD DE ENVÍO de cada nodo.

Ejemplo: Si a[1,1] = -3, significa que el Nodo 1 puede ENVIAR 3 unidades de datos hacia otros nodos.'''
            },
            {
                'pregunta': '❓ ¿Cómo interpreto el vector solución x?',
                'respuesta': '''El vector x representa el FLUJO DE DATOS en cada nodo:

- Valores NEGATIVOS: Flujo de SALIDA (el nodo está enviando datos)
- Valores POSITIVOS: Flujo de ENTRADA (el nodo está recibiendo datos)
- La magnitud indica la cantidad de datos

El objetivo es que este flujo satisfaga exactamente las demandas (vector b).'''
            },
            {
                'pregunta': '❓ ¿Qué es el "desbalance" en la optimización?',
                'respuesta': '''El desbalance es la diferencia entre el flujo máximo y el flujo mínimo en la red:

Desbalance = Flujo_máximo - Flujo_mínimo

- Desbalance BAJO (< 30% del promedio): Red bien balanceada ✓
- Desbalance MEDIO (30-60%): Considerar optimización ⚠️
- Desbalance ALTO (> 60%): Requiere atención urgente ❌

Un desbalance bajo significa que la carga está distribuida uniformemente.'''
            },
            {
                'pregunta': '❓ ¿Por qué el método de la inversa optimiza la red?',
                'respuesta': '''La solución x = A⁻¹·b es ÓPTIMA porque:

1. UNICIDAD: Es la única solución exacta al sistema
2. MINIMIZACIÓN: Minimiza el error ||A·x - b||²
3. EFICIENCIA: Respeta las capacidades de la red
4. VERIFICABLE: Podemos comprobar que A·x = b

Matemáticamente, NO existe otra distribución de flujo que cumpla mejor con las demandas dadas las restricciones de la red.'''
            },
            {
                'pregunta': '❓ ¿Qué hacer si la matriz no es invertible?',
                'respuesta': '''Si det(A) ≈ 0, tienes dos opciones:

1. MODIFICAR LA MATRIZ:
   • Cambia los valores de capacidad (diagonal)
   • Ajusta las conexiones entre nodos
   • Asegúrate de que las filas sean linealmente independientes

2. USAR EJEMPLO AUTOMÁTICO:
   • El sistema genera matrices invertibles válidas
   • Puedes estudiar estos ejemplos para entender la estructura correcta'''
            },
            {
                'pregunta': '❓ ¿Cómo uso el simulador de escenarios?',
                'respuesta': '''En la Fase 3 (Optimización) puedes:

1. ESCENARIOS PREDEFINIDOS:
   • Haz clic en "▶ Simular" junto al escenario deseado
   • El sistema automáticamente calcula el nuevo flujo

2. DEMANDAS PERSONALIZADAS:
   • Usa los sliders para ajustar cada nodo
   • Haz clic en "Simular con estas Demandas"

3. MODIFICAR CONEXIONES:
   • Cambia valores en la Matriz A
   • Haz clic en "Simular con esta Matriz"

Todos los escenarios se comparan automáticamente.'''
            },
            {
                'pregunta': '❓ ¿Dónde encuentro el procedimiento Gauss-Jordan?',
                'respuesta': '''El botón del procedimiento está en la sección de ANÁLISIS (Fase 2):

1. Después de hacer clic en "INICIAR ANÁLISIS"
2. Busca la sección "🔷 MATRIZ INVERSA A⁻¹"
3. Verás un botón grande amarillo que dice:
   "🔬 VER PROCEDIMIENTO GAUSS-JORDAN COMPLETO"
4. Haz clic para ver todos los pasos detallados

El procedimiento incluye:
- Todos los pasos de transformación [A|I] → [I|A⁻¹]
- Operaciones elementales explicadas
- Matriz aumentada en cada paso
- Verificación del resultado'''
            },
            {
                'pregunta': '❓ ¿Puedo usar mis propios datos?',
                'respuesta': '''¡SÍ! En la configuración inicial:

1. Selecciona "Entrada Manual"
2. Ingresa tu Matriz A y Vector b
3. El sistema validará automáticamente:
   • Que sean valores numéricos
   • Que la matriz sea cuadrada
   • Que sea invertible

Si tienes datos de una red real, puedes ingresarlos directamente.'''
            },
            {
                'pregunta': '❓ ¿Cómo exporto mis resultados?',
                'respuesta': '''Hay varios botones de exportación:

- 💾 Exportar Resultados (Fase 2): Guarda el análisis básico
- 💾 Exportar Todo (Fase 3): Incluye todos los escenarios
- 📋 Copiar (ventanas emergentes): Copia al portapapeles
- 💾 Exportar PDF (procedimiento): Guarda pasos detallados

Los archivos se guardan en formato .txt en la misma carpeta del programa.'''
            }
        ]
        
        for faq in faqs:
            card = ctk.CTkFrame(scroll, fg_color=self.colores['bg_light'], corner_radius=15)
            card.pack(fill="x", pady=8)
            
            pregunta_frame = ctk.CTkFrame(card, fg_color=self.colores['terciario'], 
                                         corner_radius=15)
            pregunta_frame.pack(fill="x", padx=15, pady=15)
            
            ctk.CTkLabel(
                pregunta_frame,
                text=faq['pregunta'],
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color="white",
                wraplength=1200,
                justify="left"
            ).pack(anchor="w", padx=20, pady=15)
            
            ctk.CTkLabel(
                card,
                text=faq['respuesta'],
                font=ctk.CTkFont(size=13),
                text_color=self.colores['text_main'],
                wraplength=1200,
                justify="left"
            ).pack(anchor="w", padx=20, pady=(0, 15))
    
    def crear_card_manual(self, parent, titulo, texto, color):
        card = ctk.CTkFrame(parent, fg_color=self.colores['bg_light'], corner_radius=15)
        card.pack(fill="x", pady=10)
        
        ctk.CTkLabel(
            card,
            text=titulo,
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color=color
        ).pack(anchor="w", padx=25, pady=(20, 10))
        
        ctk.CTkLabel(
            card,
            text=texto,
            font=ctk.CTkFont(size=14),
            text_color=self.colores['text_main'],
            wraplength=1200,
            justify="left"
        ).pack(anchor="w", padx=25, pady=(0, 20))
    
    def crear_card_paso_manual(self, parent, paso):
        card = ctk.CTkFrame(parent, fg_color=self.colores['bg_light'], corner_radius=15)
        card.pack(fill="x", pady=8)
        
        header = ctk.CTkFrame(card, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=15)
        
        num_badge = ctk.CTkFrame(header, fg_color=self.colores['principal'], 
                                corner_radius=15, width=60, height=60)
        num_badge.pack(side="left", padx=(0, 15))
        num_badge.pack_propagate(False)
        
        ctk.CTkLabel(
            num_badge,
            text=paso['numero'],
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="white"
        ).pack(expand=True)
        
        text_frame = ctk.CTkFrame(header, fg_color="transparent")
        text_frame.pack(side="left", fill="x", expand=True)
        
        ctk.CTkLabel(
            text_frame,
            text=paso['titulo'],
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=self.colores['text_main'],
            anchor="w"
        ).pack(anchor="w")
        
        ctk.CTkLabel(
            text_frame,
            text=paso['descripcion'],
            font=ctk.CTkFont(size=14),
            text_color=self.colores['text_sec'],
            anchor="w"
        ).pack(anchor="w", pady=(5, 0))
        
        consejos_frame = ctk.CTkFrame(card, fg_color=self.colores['bg_main'], 
                                     corner_radius=10)
        consejos_frame.pack(fill="x", padx=20, pady=(0, 15))
        
        for consejo in paso['consejos']:
            ctk.CTkLabel(
                consejos_frame,
                text=consejo,
                font=ctk.CTkFont(size=13),
                text_color=self.colores['text_main'],
                anchor="w",
                wraplength=1100
            ).pack(anchor="w", padx=15, pady=6)
    
    def mostrar_bienvenida(self):
        self.limpiar()
        
        contenedor = ctk.CTkScrollableFrame(self, fg_color=self.colores['bg_main'])
        contenedor.pack(fill="both", expand=True)
        
        hero_section = ctk.CTkFrame(contenedor, fg_color=self.colores['bg_card'], 
                                    corner_radius=25, height=450)
        hero_section.pack(fill="x", padx=40, pady=(40, 20))
        
        tag_frame = ctk.CTkFrame(hero_section, fg_color=self.colores['terciario'], 
                                 corner_radius=30, height=45)
        tag_frame.pack(pady=(35, 20))
        
        ctk.CTkLabel(
            tag_frame,
            text="★ PROYECTO DE ÁLGEBRA LINEAL ★",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="white"
        ).pack(padx=35, pady=12)
        
        ctk.CTkLabel(
            hero_section,
            text="Optimizador de Redes",
            font=ctk.CTkFont(size=64, weight="bold"),
            text_color=self.colores['principal']
        ).pack(pady=(10, 5))
        
        ctk.CTkLabel(
            hero_section,
            text="de Comunicaciones",
            font=ctk.CTkFont(size=48, weight="bold"),
            text_color=self.colores['text_main']
        ).pack(pady=(0, 15))
        
        ctk.CTkLabel(
            hero_section,
            text="Análisis matricial avanzado para sistemas de telecomunicaciones",
            font=ctk.CTkFont(size=19),
            text_color=self.colores['text_sec']
        ).pack(pady=(0, 25))
        
        btn_inicio = ctk.CTkButton(
            hero_section,
            text="⚡ INICIAR SISTEMA",
            font=ctk.CTkFont(size=26, weight="bold"),
            height=85,
            width=450,
            corner_radius=42,
            fg_color=self.colores['principal'],
            hover_color=self.colores['secundario'],
            text_color=self.colores['bg_main'],
            command=self.mostrar_configuracion,
            border_width=3,
            border_color=self.colores['acento']
        )
        btn_inicio.pack(pady=(10, 15))
        
        btn_manual = ctk.CTkButton(
            hero_section,
            text="📖 MANUAL DE USUARIO",
            font=ctk.CTkFont(size=18, weight="bold"),
            height=60,
            width=350,
            corner_radius=30,
            fg_color=self.colores['terciario'],
            hover_color=self.colores['principal'],
            text_color="white",
            command=self.mostrar_manual_usuario,
            border_width=2,
            border_color=self.colores['acento']
        )
        btn_manual.pack(pady=(0, 35))
        
        ctk.CTkLabel(
            contenedor,
            text="⚙ Funcionalidades Principales",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color=self.colores['text_main']
        ).pack(pady=(30, 25))
        
        grid_features = ctk.CTkFrame(contenedor, fg_color="transparent")
        grid_features.pack(padx=40, pady=(0, 30))
        
        caracteristicas = [
            ("🔷", "Modelado Matricial", "Sistemas Ax=b con verificación automática", 
             self.colores['principal']),
            ("🔶", "Gauss-Jordan", "Inversión de matrices paso a paso", 
             self.colores['secundario']),
            ("🔸", "Simulación", "Múltiples escenarios de optimización", 
             self.colores['terciario']),
            ("⭐", "Análisis Gráfico", "Visualización interactiva de resultados", 
             self.colores['acento']),
            ("💡", "Verificación", "Comprobación matemática completa", 
             self.colores['success']),
            ("📊", "Comparación", "Evaluación de diferentes configuraciones", 
             self.colores['warning'])
        ]
        
        for idx, (emoji, titulo, desc, color) in enumerate(caracteristicas):
            card = ctk.CTkFrame(grid_features, fg_color=self.colores['bg_light'], 
                               corner_radius=18, width=420, height=180)
            card.grid(row=idx//3, column=idx%3, padx=15, pady=15, sticky="nsew")
            
            ctk.CTkLabel(
                card,
                text=emoji,
                font=ctk.CTkFont(size=52)
            ).pack(pady=(25, 8))
            
            ctk.CTkLabel(
                card,
                text=titulo,
                font=ctk.CTkFont(size=19, weight="bold"),
                text_color=color
            ).pack(pady=(0, 8))
            
            ctk.CTkLabel(
                card,
                text=desc,
                font=ctk.CTkFont(size=12),
                text_color=self.colores['text_sec'],
                wraplength=380
            ).pack(pady=(0, 20), padx=25)
        
        footer = ctk.CTkFrame(contenedor, fg_color=self.colores['bg_card'], 
                             corner_radius=20, height=140)
        footer.pack(fill="x", padx=40, pady=(20, 40))
        
        ctk.CTkLabel(
            footer,
            text="Universidad Rafael Landívar",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=self.colores['principal']
        ).pack(pady=(25, 5))
        
        ctk.CTkLabel(
            footer,
            text="Facultad de Ingeniería • Departamento de Ciencias Básicas",
            font=ctk.CTkFont(size=15),
            text_color=self.colores['text_sec']
        ).pack(pady=(0, 5))
        
        ctk.CTkLabel(
            footer,
            text="Álgebra Lineal • 2025",
            font=ctk.CTkFont(size=13),
            text_color=self.colores['text_sec']
        ).pack(pady=(0, 20))
    
    def mostrar_configuracion(self):
        self.limpiar()
        self.fase = 1
        
        main_container = ctk.CTkFrame(self, fg_color=self.colores['bg_main'])
        main_container.pack(fill="both", expand=True)
        
        navbar = ctk.CTkFrame(main_container, fg_color=self.colores['bg_card'], 
                             height=85, corner_radius=0)
        navbar.pack(fill="x", side="top")
        navbar.pack_propagate(False)
        
        logo_frame = ctk.CTkFrame(navbar, fg_color="transparent")
        logo_frame.pack(side="left", padx=35)
        
        ctk.CTkLabel(
            logo_frame,
            text="⚡ OPT-NET",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=self.colores['principal']
        ).pack(side="left")
        
        ctk.CTkLabel(
            navbar,
            text="Paso 1 de 3 • Configuración Inicial",
            font=ctk.CTkFont(size=15),
            text_color=self.colores['text_sec']
        ).pack(side="left", padx=25)
        
        ctk.CTkButton(
            navbar,
            text="← Regresar",
            width=140,
            height=50,
            corner_radius=25,
            fg_color="transparent",
            border_width=2,
            border_color=self.colores['text_sec'],
            hover_color=self.colores['bg_light'],
            font=ctk.CTkFont(size=14),
            command=self.mostrar_bienvenida
        ).pack(side="right", padx=35)
        
        content_area = ctk.CTkFrame(main_container, fg_color="transparent")
        content_area.pack(fill="both", expand=True, padx=50, pady=35)
        
        title_frame = ctk.CTkFrame(content_area, fg_color="transparent", height=90)
        title_frame.pack(fill="x", pady=(0, 25))
        title_frame.pack_propagate(False)
        
        ctk.CTkLabel(
            title_frame,
            text="⚙ Configuración del Sistema",
            font=ctk.CTkFont(size=44, weight="bold"),
            text_color=self.colores['text_main'],
            anchor="w"
        ).pack(side="left")
        
        two_cols = ctk.CTkFrame(content_area, fg_color="transparent")
        two_cols.pack(fill="both", expand=True)
        
        col_left = ctk.CTkFrame(two_cols, fg_color=self.colores['bg_card'], 
                                corner_radius=22)
        col_left.pack(side="left", fill="both", expand=True, padx=(0, 15))
        
        ctk.CTkLabel(
            col_left,
            text="🔷 Tamaño de la Red",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=self.colores['principal']
        ).pack(anchor="w", padx=35, pady=(30, 10))
        
        ctk.CTkLabel(
            col_left,
            text="Selecciona el número de nodos del sistema",
            font=ctk.CTkFont(size=14),
            text_color=self.colores['text_sec']
        ).pack(anchor="w", padx=35, pady=(0, 30))
        
        self.display_nodos = ctk.CTkLabel(
            col_left,
            text="3",
            font=ctk.CTkFont(size=110, weight="bold"),
            text_color=self.colores['principal']
        )
        self.display_nodos.pack(pady=35)
        
        ctk.CTkLabel(
            col_left,
            text="NODOS",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=self.colores['text_sec']
        ).pack(pady=(0, 25))
        
        slider_frame = ctk.CTkFrame(col_left, fg_color=self.colores['bg_light'], 
                                    corner_radius=15)
        slider_frame.pack(fill="x", padx=35, pady=(15, 35))
        
        self.slider_dimension = ctk.CTkSlider(
            slider_frame,
            from_=2,
            to=6,
            number_of_steps=4,
            width=420,
            height=25,
            button_color=self.colores['principal'],
            button_hover_color=self.colores['secundario'],
            progress_color=self.colores['terciario'],
            fg_color=self.colores['bg_main'],
            command=self.update_display_nodos
        )
        self.slider_dimension.set(3)
        self.slider_dimension.pack(pady=25, padx=30)
        
        labels_frame = ctk.CTkFrame(slider_frame, fg_color="transparent")
        labels_frame.pack(fill="x", padx=30, pady=(0, 20))
        
        ctk.CTkLabel(
            labels_frame,
            text="Min: 2",
            font=ctk.CTkFont(size=12),
            text_color=self.colores['text_sec']
        ).pack(side="left")
        
        ctk.CTkLabel(
            labels_frame,
            text="Max: 6",
            font=ctk.CTkFont(size=12),
            text_color=self.colores['text_sec']
        ).pack(side="right")
        
        col_right = ctk.CTkFrame(two_cols, fg_color=self.colores['bg_card'], 
                                 corner_radius=22)
        col_right.pack(side="right", fill="both", expand=True, padx=(15, 0))
        
        ctk.CTkLabel(
            col_right,
            text="🔶 Método de Ingreso",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=self.colores['secundario']
        ).pack(anchor="w", padx=35, pady=(30, 10))
        
        ctk.CTkLabel(
            col_right,
            text="Elige cómo deseas ingresar los datos",
            font=ctk.CTkFont(size=14),
            text_color=self.colores['text_sec']
        ).pack(anchor="w", padx=35, pady=(0, 35))
        
        self.metodo_entrada = ctk.StringVar(value="ejemplo")
        
        opcion1 = ctk.CTkFrame(col_right, fg_color=self.colores['bg_light'], 
                               corner_radius=18, height=140)
        opcion1.pack(fill="x", padx=30, pady=10)
        opcion1.pack_propagate(False)
        
        radio1_container = ctk.CTkFrame(opcion1, fg_color="transparent")
        radio1_container.pack(expand=True)
        
        ctk.CTkRadioButton(
            radio1_container,
            text="",
            variable=self.metodo_entrada,
            value="ejemplo",
            font=ctk.CTkFont(size=16),
            fg_color=self.colores['principal'],
            hover_color=self.colores['secundario'],
            radiobutton_width=28,
            radiobutton_height=28
        ).pack(side="left", padx=(20, 15))
        
        text_container1 = ctk.CTkFrame(radio1_container, fg_color="transparent")
        text_container1.pack(side="left")
        
        ctk.CTkLabel(
            text_container1,
            text="🎲 Generar Ejemplo Automático",
            font=ctk.CTkFont(size=17, weight="bold"),
            text_color=self.colores['text_main']
        ).pack(anchor="w")
        
        ctk.CTkLabel(
            text_container1,
            text="El sistema creará valores de prueba",
            font=ctk.CTkFont(size=13),
            text_color=self.colores['text_sec']
        ).pack(anchor="w", pady=(3, 0))
        
        opcion2 = ctk.CTkFrame(col_right, fg_color=self.colores['bg_light'], 
                               corner_radius=18, height=140)
        opcion2.pack(fill="x", padx=30, pady=10)
        opcion2.pack_propagate(False)
        
        radio2_container = ctk.CTkFrame(opcion2, fg_color="transparent")
        radio2_container.pack(expand=True)
        
        ctk.CTkRadioButton(
            radio2_container,
            text="",
            variable=self.metodo_entrada,
            value="manual",
            font=ctk.CTkFont(size=16),
            fg_color=self.colores['principal'],
            hover_color=self.colores['secundario'],
            radiobutton_width=28,
            radiobutton_height=28
        ).pack(side="left", padx=(20, 15))
        
        text_container2 = ctk.CTkFrame(radio2_container, fg_color="transparent")
        text_container2.pack(side="left")
        
        ctk.CTkLabel(
            text_container2,
            text="✏️ Ingreso Manual de Datos",
            font=ctk.CTkFont(size=17, weight="bold"),
            text_color=self.colores['text_main']
        ).pack(anchor="w")
        
        ctk.CTkLabel(
            text_container2,
            text="Introduce tus propios valores personalizados",
            font=ctk.CTkFont(size=13),
            text_color=self.colores['text_sec']
        ).pack(anchor="w", pady=(3, 0))
        
        ctk.CTkFrame(col_right, fg_color="transparent", height=20).pack(expand=True)
        
        action_frame = ctk.CTkFrame(content_area, fg_color="transparent", height=100)
        action_frame.pack(fill="x", pady=(25, 0))
        action_frame.pack_propagate(False)
        
        ctk.CTkButton(
            action_frame,
            text="CONTINUAR AL SIGUIENTE PASO →",
            font=ctk.CTkFont(size=24, weight="bold"),
            height=75,
            corner_radius=37,
            fg_color=self.colores['success'],
            hover_color=self.colores['principal'],
            text_color=self.colores['bg_main'],
            command=self.procesar_config,
            border_width=3,
            border_color=self.colores['acento']
        ).pack(fill="x")
    
    def update_display_nodos(self, valor):
        self.n = int(valor)
        self.display_nodos.configure(text=str(self.n))
    
    def procesar_config(self):
        if self.metodo_entrada.get() == "ejemplo":
            self.A = np.zeros((self.n, self.n))
            for i in range(self.n):
                for j in range(self.n):
                    if i == j:
                        self.A[i, j] = -(self.n + 1)
                    else:
                        self.A[i, j] = 0.5
            
            self.b = np.array([150 * (i + 1) for i in range(self.n)])
            
            if self.A_original is None:
                self.A_original = self.A.copy()
                self.b_original = self.b.copy()
            
            self.mostrar_revision_datos()
        else:
            self.mostrar_entrada_manual()
    
    def mostrar_entrada_manual(self):
        self.limpiar()
        
        main_scroll = ctk.CTkScrollableFrame(self, fg_color=self.colores['bg_main'])
        main_scroll.pack(fill="both", expand=True, padx=45, pady=40)
        
        header = ctk.CTkFrame(main_scroll, fg_color="transparent", height=100)
        header.pack(fill="x", pady=(0, 30))
        header.pack_propagate(False)
        
        badge = ctk.CTkFrame(header, fg_color=self.colores['terciario'], 
                            corner_radius=25, height=45)
        badge.pack(side="left")
        
        ctk.CTkLabel(
            badge,
            text="FASE 1",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="white"
        ).pack(padx=25, pady=12)
        
        ctk.CTkLabel(
            header,
            text=f"Entrada Manual • Sistema {self.n}×{self.n}",
            font=ctk.CTkFont(size=40, weight="bold"),
            text_color=self.colores['text_main']
        ).pack(side="left", padx=25)
        
        panel_matriz = ctk.CTkFrame(main_scroll, fg_color=self.colores['bg_card'], 
                                    corner_radius=20)
        panel_matriz.pack(fill="x", pady=(0, 25))
        
        header_matriz = ctk.CTkFrame(panel_matriz, fg_color=self.colores['bg_light'], 
                                     corner_radius=20, height=70)
        header_matriz.pack(fill="x", padx=25, pady=25)
        header_matriz.pack_propagate(False)
        
        ctk.CTkLabel(
            header_matriz,
            text="🔷 MATRIZ DE COEFICIENTES [A]",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color=self.colores['principal']
        ).pack(pady=20)
        
        grid_matriz = ctk.CTkFrame(panel_matriz, fg_color="transparent")
        grid_matriz.pack(pady=25, padx=25)
        
        self.entries_A = []
        for i in range(self.n):
            fila_entries = []
            for j in range(self.n):
                entry = ctk.CTkEntry(
                    grid_matriz,
                    width=105,
                    height=55,
                    font=ctk.CTkFont(size=17, weight="bold"),
                    justify="center",
                    fg_color=self.colores['bg_light'],
                    border_color=self.colores['principal'] if i == j else self.colores['text_sec'],
                    border_width=3,
                    corner_radius=12
                )
                entry.grid(row=i, column=j, padx=8, pady=8)
                valor = -(self.n + 1) if i == j else 0.5
                entry.insert(0, str(valor))
                fila_entries.append(entry)
            self.entries_A.append(fila_entries)
        
        ctk.CTkLabel(
            panel_matriz,
            text=f"Matriz {self.n}×{self.n} • Diagonal = -(n+1), Resto = 0.5",
            font=ctk.CTkFont(size=13),
            text_color=self.colores['text_sec']
        ).pack(pady=(0, 25))
        
        panel_vector = ctk.CTkFrame(main_scroll, fg_color=self.colores['bg_card'], 
                                    corner_radius=20)
        panel_vector.pack(fill="x", pady=(0, 30))
        
        header_vector = ctk.CTkFrame(panel_vector, fg_color=self.colores['bg_light'], 
                                     corner_radius=20, height=70)
        header_vector.pack(fill="x", padx=25, pady=25)
        header_vector.pack_propagate(False)
        
        ctk.CTkLabel(
            header_vector,
            text="🔶 VECTOR DE DEMANDAS [b]",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color=self.colores['secundario']
        ).pack(pady=20)
        
        vector_container = ctk.CTkFrame(panel_vector, fg_color="transparent")
        vector_container.pack(pady=25)
        
        self.entries_b = []
        for i in range(self.n):
            col_frame = ctk.CTkFrame(vector_container, fg_color="transparent")
            col_frame.pack(side="left", padx=10)
            
            ctk.CTkLabel(
                col_frame,
                text=f"b[{i+1}]",
                font=ctk.CTkFont(size=13, weight="bold"),
                text_color=self.colores['text_sec']
            ).pack(pady=(0, 5))
            
            entry = ctk.CTkEntry(
                col_frame,
                width=130,
                height=55,
                font=ctk.CTkFont(size=17, weight="bold"),
                justify="center",
                fg_color=self.colores['bg_light'],
                border_color=self.colores['secundario'],
                border_width=3,
                corner_radius=12
            )
            entry.pack()
            entry.insert(0, str(150 * (i + 1)))
            self.entries_b.append(entry)
        
        ctk.CTkLabel(
            panel_vector,
            text="Valores de demanda por nodo",
            font=ctk.CTkFont(size=13),
            text_color=self.colores['text_sec']
        ).pack(pady=(15, 25))
        
        btns_container = ctk.CTkFrame(main_scroll, fg_color="transparent")
        btns_container.pack(pady=30)
        
        ctk.CTkButton(
            btns_container,
            text="← Cancelar",
            width=220,
            height=65,
            corner_radius=32,
            fg_color="transparent",
            border_width=3,
            border_color=self.colores['warning'],
            hover_color=self.colores['bg_light'],
            font=ctk.CTkFont(size=16),
            text_color=self.colores['warning'],
            command=self.mostrar_configuracion
        ).pack(side="left", padx=12)
        
        ctk.CTkButton(
            btns_container,
            text="✓ VALIDAR Y CONTINUAR",
            width=400,
            height=65,
            corner_radius=32,
            fg_color=self.colores['success'],
            hover_color=self.colores['principal'],
            text_color=self.colores['bg_main'],
            font=ctk.CTkFont(size=19, weight="bold"),
            command=self.validar_y_guardar,
            border_width=3,
            border_color=self.colores['acento']
        ).pack(side="left", padx=12)
    
    def validar_y_guardar(self):
        try:
            A_temp = np.zeros((self.n, self.n))
            for i in range(self.n):
                for j in range(self.n):
                    A_temp[i, j] = float(self.entries_A[i][j].get())
            
            b_temp = np.zeros(self.n)
            for i in range(self.n):
                b_temp[i] = float(self.entries_b[i].get())
            
            self.A = A_temp
            self.b = b_temp
            
            if self.A_original is None:
                self.A_original = self.A.copy()
                self.b_original = self.b.copy()
            
            messagebox.showinfo("✓ Validación Exitosa", 
                              "Los datos ingresados son válidos")
            self.mostrar_revision_datos()
            
        except ValueError:
            messagebox.showerror("✗ Error de Validación", 
                               "Solo se permiten valores numéricos")
    
    def mostrar_revision_datos(self):
        self.limpiar()
        
        main_frame = ctk.CTkFrame(self, fg_color=self.colores['bg_main'])
        main_frame.pack(fill="both", expand=True, padx=45, pady=40)
        
        header_section = ctk.CTkFrame(main_frame, fg_color="transparent", height=110)
        header_section.pack(fill="x", pady=(0, 25))
        header_section.pack_propagate(False)
        
        title_container = ctk.CTkFrame(header_section, fg_color="transparent")
        title_container.pack(side="left")
        
        ctk.CTkLabel(
            title_container,
            text="📋 Revisión de Datos",
            font=ctk.CTkFont(size=46, weight="bold"),
            text_color=self.colores['text_main']
        ).pack(anchor="w")
        
        ctk.CTkLabel(
            title_container,
            text="Verifica la información antes de continuar",
            font=ctk.CTkFont(size=16),
            text_color=self.colores['text_sec']
        ).pack(anchor="w", pady=(5, 0))
        
        det = np.linalg.det(self.A)
        estado_color = self.colores['success'] if abs(det) > 1e-10 else self.colores['warning']
        estado_texto = "✓ SISTEMA VÁLIDO" if abs(det) > 1e-10 else "✗ MATRIZ SINGULAR"
        
        estado_badge = ctk.CTkFrame(header_section, fg_color=estado_color, 
                                    corner_radius=28, height=56)
        estado_badge.pack(side="right", padx=25)
        
        ctk.CTkLabel(
            estado_badge,
            text=estado_texto,
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(padx=35, pady=16)
        
        data_grid = ctk.CTkFrame(main_frame, fg_color="transparent")
        data_grid.pack(fill="both", expand=True, pady=20)
        
        col_matriz = ctk.CTkFrame(data_grid, fg_color=self.colores['bg_card'], 
                                  corner_radius=22)
        col_matriz.pack(side="left", fill="both", expand=True, padx=(0, 12))
        
        header_a = ctk.CTkFrame(col_matriz, fg_color=self.colores['principal'], 
                               corner_radius=22, height=65)
        header_a.pack(fill="x", padx=0, pady=0)
        header_a.pack_propagate(False)
        
        ctk.CTkLabel(
            header_a,
            text="🔷 MATRIZ [A]",
            font=ctk.CTkFont(size=21, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(pady=20)
        
        textbox_a = ctk.CTkTextbox(
            col_matriz,
            font=ctk.CTkFont(family="Courier New", size=14, weight="bold"),
            fg_color=self.colores['bg_light'],
            wrap="none",
            activate_scrollbars=True
        )
        textbox_a.pack(fill="both", expand=True, padx=22, pady=22)
        textbox_a.insert("1.0", self.formatear_matriz(self.A))
        textbox_a.configure(state="disabled")
        
        col_derecha = ctk.CTkFrame(data_grid, fg_color="transparent")
        col_derecha.pack(side="right", fill="both", expand=True, padx=(12, 0))
        
        panel_b = ctk.CTkFrame(col_derecha, fg_color=self.colores['bg_card'], 
                              corner_radius=22)
        panel_b.pack(fill="x", pady=(0, 15))
        
        header_b = ctk.CTkFrame(panel_b, fg_color=self.colores['secundario'], 
                               corner_radius=22, height=65)
        header_b.pack(fill="x")
        header_b.pack_propagate(False)
        
        ctk.CTkLabel(
            header_b,
            text="🔶 VECTOR [b]",
            font=ctk.CTkFont(size=21, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(pady=20)
        
        textbox_b = ctk.CTkTextbox(
            panel_b,
            font=ctk.CTkFont(family="Courier New", size=14, weight="bold"),
            fg_color=self.colores['bg_light'],
            height=220,
            activate_scrollbars=False
        )
        textbox_b.pack(fill="x", padx=22, pady=22)
        textbox_b.insert("1.0", self.formatear_vector(self.b))
        textbox_b.configure(state="disabled")
        
        panel_props = ctk.CTkFrame(col_derecha, fg_color=self.colores['bg_card'], 
                                   corner_radius=22)
        panel_props.pack(fill="both", expand=True, pady=(15, 0))
        
        ctk.CTkLabel(
            panel_props,
            text="📊 Propiedades del Sistema",
            font=ctk.CTkFont(size=19, weight="bold"),
            text_color=self.colores['acento']
        ).pack(pady=(25, 20))
        
        rango = np.linalg.matrix_rank(self.A)
        props = [
            ("Dimensión", f"{self.n} × {self.n}", self.colores['principal']),
            ("Determinante", f"{det:.8f}", estado_color),
            ("Rango", f"{rango} / {self.n}", self.colores['terciario']),
            ("Estado", "Invertible" if abs(det) > 1e-10 else "Singular", estado_color)
        ]
        
        for label, valor, color in props:
            prop_row = ctk.CTkFrame(panel_props, fg_color=self.colores['bg_light'], 
                                   corner_radius=12)
            prop_row.pack(fill="x", padx=22, pady=6)
            
            ctk.CTkLabel(
                prop_row,
                text=label,
                font=ctk.CTkFont(size=14),
                text_color=self.colores['text_sec']
            ).pack(side="left", padx=20, pady=12)
            
            ctk.CTkLabel(
                prop_row,
                text=valor,
                font=ctk.CTkFont(size=14, weight="bold"),
                text_color=color
            ).pack(side="right", padx=20, pady=12)
        
        btns_analisis = ctk.CTkFrame(main_frame, fg_color="transparent")
        btns_analisis.pack(pady=(20, 15))

        ctk.CTkButton(
            btns_analisis,
            text="🔍 VER ANÁLISIS MATEMÁTICO",
            width=380,
            height=70,
            corner_radius=35,
            fg_color=self.colores['acento'],
            hover_color=self.colores['secundario'],
            text_color=self.colores['bg_main'],
            font=ctk.CTkFont(size=18, weight="bold"),
            command=self.abrir_analisis_completo,
            border_width=3,
            border_color=self.colores['principal']
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            btns_analisis,
            text="🚀 IR A OPTIMIZACIÓN",
            width=380,
            height=70,
            corner_radius=35,
            fg_color=self.colores['success'],
            hover_color=self.colores['principal'],
            text_color=self.colores['bg_main'],
            font=ctk.CTkFont(size=18, weight="bold"),
            command=self.mostrar_optimizacion,
            border_width=3,
            border_color=self.colores['acento']
        ).pack(side="left", padx=10)

        btns_final = ctk.CTkFrame(main_frame, fg_color="transparent")
        btns_final.pack(pady=20)
        
        ctk.CTkButton(
            btns_final,
            text="← Modificar Datos",
            width=240,
            height=70,
            corner_radius=35,
            fg_color="transparent",
            border_width=3,
            border_color=self.colores['text_sec'],
            hover_color=self.colores['bg_light'],
            font=ctk.CTkFont(size=16),
            command=self.mostrar_configuracion
        ).pack(side="left", padx=12)
        
        ctk.CTkButton(
            btns_final,
            text="⚡ EJECUTAR ANÁLISIS COMPLETO",
            width=480,
            height=70,
            corner_radius=35,
            fg_color=self.colores['success'],
            hover_color=self.colores['principal'],
            text_color=self.colores['bg_main'],
            font=ctk.CTkFont(size=22, weight="bold"),
            command=self.ejecutar_analisis,
            border_width=4,
            border_color=self.colores['acento']
        ).pack(side="left", padx=12)
    
    def abrir_analisis_completo(self):
        ventana = ctk.CTkToplevel(self)
        ventana.title("Análisis Matemático Completo")
        ventana.geometry("1450x920")
        ventana.configure(fg_color=self.colores['bg_main'])
        
        header_vent = ctk.CTkFrame(ventana, fg_color=self.colores['bg_card'], height=90)
        header_vent.pack(fill="x")
        header_vent.pack_propagate(False)
        
        ctk.CTkLabel(
            header_vent,
            text="🔬 ANÁLISIS MATEMÁTICO DETALLADO",
            font=ctk.CTkFont(size=30, weight="bold"),
            text_color=self.colores['acento']
        ).pack(pady=28)
        
        scroll_content = ctk.CTkScrollableFrame(ventana, fg_color="transparent")
        scroll_content.pack(fill="both", expand=True, padx=35, pady=25)
        
        analisis_secciones = self.generar_analisis_detallado()
        
        for seccion in analisis_secciones:
            sec_frame = ctk.CTkFrame(scroll_content, fg_color=self.colores['bg_card'], 
                                    corner_radius=18)
            sec_frame.pack(fill="x", pady=12)
            
            sec_header = ctk.CTkFrame(sec_frame, fg_color=seccion['color'], 
                                     corner_radius=18, height=60)
            sec_header.pack(fill="x")
            sec_header.pack_propagate(False)
            
            ctk.CTkLabel(
                sec_header,
                text=seccion['titulo'],
                font=ctk.CTkFont(size=20, weight="bold"),
                text_color=self.colores['bg_main']
            ).pack(pady=18)
            
            if 'items' in seccion:
                for item in seccion['items']:
                    item_frame = ctk.CTkFrame(sec_frame, fg_color=self.colores['bg_light'], 
                                             corner_radius=10)
                    item_frame.pack(fill="x", padx=22, pady=7)
                    
                    ctk.CTkLabel(
                        item_frame,
                        text=item['texto'],
                        font=ctk.CTkFont(size=14),
                        text_color=item.get('color', self.colores['text_main']),
                        wraplength=1300,
                        justify="left"
                    ).pack(anchor="w", padx=18, pady=14)
            
            ctk.CTkFrame(scroll_content, fg_color="transparent", height=5).pack()
        
        ctk.CTkButton(
            scroll_content,
            text="🔬 VER PROCEDIMIENTO GAUSS-JORDAN COMPLETO",
            height=70,
            corner_radius=35,
            fg_color=self.colores['terciario'],
            hover_color=self.colores['principal'],
            text_color="white",
            font=ctk.CTkFont(size=22, weight="bold"),
            command=self.abrir_ventana_gauss_jordan,
            border_width=4,
            border_color=self.colores['acento']
        ).pack(fill="x", padx=35, pady=25)
        
        btn_frame = ctk.CTkFrame(ventana, fg_color="transparent")
        btn_frame.pack(pady=20)
        
        ctk.CTkButton(
            btn_frame,
            text="← Volver",
            width=200,
            height=60,
            corner_radius=30,
            fg_color="transparent",
            border_width=3,
            border_color=self.colores['text_sec'],
            hover_color=self.colores['bg_light'],
            text_color=self.colores['text_sec'],
            font=ctk.CTkFont(size=16, weight="bold"),
            command=ventana.destroy
        ).pack(side="left", padx=10)
        
        ctk.CTkButton(
            btn_frame,
            text="✓ CERRAR ANÁLISIS",
            width=280,
            height=60,
            corner_radius=30,
            fg_color=self.colores['success'],
            hover_color=self.colores['principal'],
            text_color=self.colores['bg_main'],
            font=ctk.CTkFont(size=17, weight="bold"),
            command=ventana.destroy
        ).pack(side="left", padx=10)
    
    def generar_analisis_detallado(self):
        analisis = []
        
        analisis.append({
            'titulo': '📐 MATRIZ INGRESADA',
            'color': self.colores['principal'],
            'items': [{'texto': self.formatear_matriz(self.A), 
                      'color': self.colores['text_main']}]
        })
        
        items_diag = []
        for i in range(self.n):
            val = self.A[i, i]
            if val < 0:
                texto = f"• Elemento [{i+1},{i+1}] = {val:.3f} → Capacidad de salida del nodo {i+1}: {abs(val):.2f} unidades"
                color = self.colores['warning']
            else:
                texto = f"• Elemento [{i+1},{i+1}] = {val:.3f} → Capacidad positiva (inusual)"
                color = self.colores['acento']
            items_diag.append({'texto': texto, 'color': color})
        
        analisis.append({
            'titulo': '🔸 ANÁLISIS DE LA DIAGONAL',
            'color': self.colores['warning'],
            'items': items_diag
        })
        
        items_conex = []
        for i in range(self.n):
            for j in range(self.n):
                if i != j and self.A[i, j] != 0:
                    val = self.A[i, j]
                    if val > 0:
                        texto = f"• a[{i+1},{j+1}] = {val:.3f} → Conexión: Nodo {j+1} envía {val:.2f} al Nodo {i+1}"
                        color = self.colores['success']
                    else:
                        texto = f"• a[{i+1},{j+1}] = {val:.3f} → Conexión: Nodo {i+1} envía {abs(val):.2f} al Nodo {j+1}"
                        color = self.colores['secundario']
                    items_conex.append({'texto': texto, 'color': color})
        
        if items_conex:
            analisis.append({
                'titulo': '🔗 CONEXIONES ENTRE NODOS',
                'color': self.colores['secundario'],
                'items': items_conex
            })
        
        det = np.linalg.det(self.A)
        rango = np.linalg.matrix_rank(self.A)
        
        items_props = [
            {
                'texto': f"Determinante: {det:.10f}",
                'color': self.colores['principal']
            },
            {
                'texto': f"Rango: {rango} (matriz {'de rango completo' if rango == self.n else 'deficiente'})",
                'color': self.colores['success'] if rango == self.n else self.colores['warning']
            },
            {
                'texto': f"Invertibilidad: {'SÍ - La matriz es invertible' if abs(det) > 1e-10 else 'NO - La matriz es singular'}",
                'color': self.colores['success'] if abs(det) > 1e-10 else self.colores['warning']
            }
        ]
        
        analisis.append({
            'titulo': '⚙ PROPIEDADES MATEMÁTICAS',
            'color': self.colores['terciario'],
            'items': items_props
        })
        
        return analisis
    
    def ejecutar_analisis(self):
        print("DEBUG: ejecutar_analisis() iniciado")  # DEBUG
        
        if self.A_original is None:
            self.A_original = self.A.copy()
            self.b_original = self.b.copy()
        
        self.limpiar()
        self.fase = 2
        
        main_scroll = ctk.CTkScrollableFrame(self, fg_color=self.colores['bg_main'])
        main_scroll.pack(fill="both", expand=True, padx=40, pady=35)
        
        header_principal = ctk.CTkFrame(main_scroll, fg_color=self.colores['bg_card'], 
                                       corner_radius=25, height=100)
        header_principal.pack(fill="x", pady=(0, 30))
        header_principal.pack_propagate(False)

        ctk.CTkButton(
            main_scroll,
            text="⏩ SALTAR A OPTIMIZACIÓN",
            width=400,
            height=70,
            corner_radius=35,
            fg_color=self.colores['acento'],
            hover_color=self.colores['secundario'],
            text_color=self.colores['bg_main'],
            font=ctk.CTkFont(size=20, weight="bold"),
            command=self.mostrar_optimizacion,
            border_width=4,
            border_color=self.colores['principal']
        ).pack(pady=20)
                
        ctk.CTkLabel(
            header_principal,
            text="⚡ ANÁLISIS Y RESOLUCIÓN DEL SISTEMA",
            font=ctk.CTkFont(size=42, weight="bold"),
            text_color=self.colores['principal']
        ).pack(pady=30)
        
        self.crear_seccion_invertibilidad(main_scroll)
        
        det = np.linalg.det(self.A)
        print(f"DEBUG: Determinante = {det}")  # DEBUG
        
        if abs(det) < 1e-10:
            print("DEBUG: Matriz singular, deteniendo")  # DEBUG
            return
        
        self.crear_seccion_matriz_inversa(main_scroll)
        self.crear_seccion_verificacion_inversa(main_scroll)
        self.crear_seccion_solucion(main_scroll)
        self.crear_seccion_verificacion_solucion(main_scroll)
        self.crear_seccion_interpretacion(main_scroll)
        self.crear_seccion_fundamento_teorico(main_scroll)
        
        ctk.CTkFrame(main_scroll, fg_color="transparent", height=50).pack()

        separador = ctk.CTkFrame(main_scroll, fg_color=self.colores['acento'], 
                                height=8, corner_radius=4)
        separador.pack(fill="x", padx=30, pady=40)

        nav_principal = ctk.CTkFrame(main_scroll, 
                                    fg_color=self.colores['principal'],
                                    corner_radius=30,
                                    border_width=6,
                                    border_color=self.colores['acento'])
        nav_principal.pack(fill="x", padx=25, pady=30)

        exito = ctk.CTkFrame(nav_principal, fg_color=self.colores['acento'],
                            corner_radius=25, height=120)
        exito.pack(fill="x", padx=15, pady=(15, 20))
        exito.pack_propagate(False)

        ctk.CTkLabel(exito, text="🎉", font=ctk.CTkFont(size=60)).pack(pady=(20, 5))
        ctk.CTkLabel(exito, text="¡ANÁLISIS COMPLETADO!", 
                    font=ctk.CTkFont(size=26, weight="bold"),
                    text_color=self.colores['bg_main']).pack()

        ctk.CTkLabel(nav_principal, text="📊 SIGUIENTE PASO",
                    font=ctk.CTkFont(size=22, weight="bold"),
                    text_color="white").pack(pady=(25, 5))

        ctk.CTkLabel(nav_principal, text="Optimización y Simulación de Escenarios",
                    font=ctk.CTkFont(size=18),
                    text_color=self.colores['text_sec']).pack(pady=(0, 30))

        btn_frame = ctk.CTkFrame(nav_principal, fg_color="transparent")
        btn_frame.pack(pady=(0, 25))

        ctk.CTkButton(
            btn_frame,
            text="🚀 IR A OPTIMIZACIÓN",
            width=280,
            height=75,
            corner_radius=55,
            fg_color=self.colores['acento'],
            hover_color=self.colores['secundario'],
            text_color=self.colores['bg_main'],
            font=ctk.CTkFont(size=32, weight="bold"),
            command=self.mostrar_optimizacion,
            border_width=7,
            border_color="white"
        ).pack(pady=15)

        desc = ctk.CTkFrame(nav_principal, fg_color=self.colores['bg_light'], corner_radius=20)
        desc.pack(fill="x", padx=30, pady=(0, 25))

        items = [
            "✓ Simular escenarios de carga",
            "✓ Comparar configuraciones",
            "✓ Visualizar gráficos comparativos"
        ]

        for item in items:
            ctk.CTkLabel(desc, text=item, font=ctk.CTkFont(size=15),
                        text_color=self.colores['text_main'], anchor="w").pack(
                        anchor="w", padx=30, pady=5)

        ctk.CTkFrame(desc, fg_color="transparent", height=15).pack()

        ctk.CTkFrame(nav_principal, fg_color=self.colores['bg_light'], 
                    height=3).pack(fill="x", padx=40, pady=25)

        ctk.CTkLabel(nav_principal, text="O también puedes:",
                    font=ctk.CTkFont(size=19, weight="bold"),
                    text_color=self.colores['text_sec']).pack(pady=(15, 20))

        btns = ctk.CTkFrame(nav_principal, fg_color="transparent")
        btns.pack(pady=(0, 30))

        
        def scorll_al_inicio():
            main_scroll._parent_canvas.yview_moveto(0)

        ctk.CTkButton(btns, text="📊 Revisar Análisis", width=280, height=75,
                    corner_radius=37, fg_color=self.colores['secundario'],
                    hover_color=self.colores['principal'], text_color="white",
                    font=ctk.CTkFont(size=18, weight="bold"),
                    command=scorll_al_inicio).pack(side="left", padx=15)
        
        ctk.CTkButton(btns, text="🔄 Nuevo Sistema", width=280, height=75,
                    corner_radius=37, fg_color="transparent", border_width=4,
                    border_color=self.colores['text_sec'],
                    hover_color=self.colores['bg_light'],
                    text_color=self.colores['text_sec'],
                    font=ctk.CTkFont(size=18, weight="bold"),
                    command=self.mostrar_bienvenida).pack(side="left", padx=15)
        


        ctk.CTkFrame(main_scroll, fg_color="transparent", height=100).pack()

        main_scroll.update_idletasks()
        self.update_idletasks()
        self.after(100, lambda: main_scroll._parent_canvas.yview_moveto(1.0))
    
    def crear_seccion_invertibilidad(self, parent):
        frame = ctk.CTkFrame(parent, fg_color=self.colores['bg_card'], corner_radius=20)
        frame.pack(fill="x", pady=12)
        
        header = ctk.CTkFrame(frame, fg_color=self.colores['secundario'], 
                             corner_radius=20, height=65)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header,
            text="🔍 VERIFICACIÓN DE INVERTIBILIDAD",
            font=ctk.CTkFont(size=23, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(pady=20)
        
        det = np.linalg.det(self.A)
        rango = np.linalg.matrix_rank(self.A)
        
        content_frame = ctk.CTkFrame(frame, fg_color=self.colores['bg_light'], 
                                    corner_radius=15)
        content_frame.pack(fill="x", padx=25, pady=20)
        
        info_text = f"""
Determinante de la matriz: {det:.12f}
Rango de la matriz: {rango} de {self.n}
        """
        
        ctk.CTkLabel(
            content_frame,
            text=info_text.strip(),
            font=ctk.CTkFont(family="Courier New", size=16, weight="bold"),
            text_color=self.colores['text_main'],
            justify="left"
        ).pack(padx=30, pady=20)
        
        if abs(det) > 1e-10:
            badge = ctk.CTkFrame(frame, fg_color=self.colores['success'], corner_radius=25)
            badge.pack(pady=20)
            ctk.CTkLabel(
                badge,
                text="✓ MATRIZ INVERTIBLE - SISTEMA RESOLUBLE",
                font=ctk.CTkFont(size=19, weight="bold"),
                text_color=self.colores['bg_main']
            ).pack(padx=40, pady=18)
        else:
            badge = ctk.CTkFrame(frame, fg_color=self.colores['warning'], corner_radius=25)
            badge.pack(pady=20)
            ctk.CTkLabel(
                badge,
                text="✗ MATRIZ SINGULAR - NO INVERTIBLE",
                font=ctk.CTkFont(size=19, weight="bold"),
                text_color="white"
            ).pack(padx=40, pady=18)
    
    def crear_seccion_matriz_inversa(self, parent):
        frame = ctk.CTkFrame(parent, fg_color=self.colores['bg_card'], corner_radius=20)
        frame.pack(fill="x", pady=12)
        
        header = ctk.CTkFrame(frame, fg_color=self.colores['principal'], 
                             corner_radius=20, height=65)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header,
            text="🔷 MATRIZ INVERSA A⁻¹",
            font=ctk.CTkFont(size=23, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(pady=20)
        
        self.A_inv = np.linalg.inv(self.A)
        
        textbox = ctk.CTkTextbox(
            frame,
            height=200,
            font=ctk.CTkFont(family="Courier New", size=13, weight="bold"),
            fg_color=self.colores['bg_light']
        )
        textbox.pack(fill="x", padx=25, pady=(20, 15))
        
        contenido = f"A⁻¹ =\n\n{self.formatear_matriz(self.A_inv)}"
        textbox.insert("1.0", contenido)
        textbox.configure(state="disabled")
        
        ctk.CTkButton(
            frame,
            text="🔬 VER PROCEDIMIENTO GAUSS-JORDAN COMPLETO",
            height=65,
            corner_radius=32,
            fg_color=self.colores['acento'],
            hover_color=self.colores['secundario'],
            text_color=self.colores['bg_main'],
            font=ctk.CTkFont(size=20, weight="bold"),
            command=self.abrir_ventana_gauss_jordan,
            border_width=4,
            border_color=self.colores['principal']
        ).pack(fill="x", padx=25, pady=20)
    
    def crear_seccion_verificacion_inversa(self, parent):
        frame = ctk.CTkFrame(parent, fg_color=self.colores['bg_card'], corner_radius=20)
        frame.pack(fill="x", pady=12)
        
        header = ctk.CTkFrame(frame, fg_color=self.colores['success'], 
                             corner_radius=20, height=65)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header,
            text="✓ VERIFICACIÓN: A × A⁻¹ = I",
            font=ctk.CTkFont(size=23, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(pady=20)
        
        producto = np.matmul(self.A, self.A_inv)
        error = np.linalg.norm(producto - np.eye(self.n))
        
        info_frame = ctk.CTkFrame(frame, fg_color=self.colores['bg_light'], corner_radius=15)
        info_frame.pack(fill="x", padx=25, pady=20)
        
        ctk.CTkLabel(
            info_frame,
            text=f"Error de aproximación: {error:.2e}",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=self.colores['text_main']
        ).pack(pady=20)
        
        if error < 1e-10:
            ctk.CTkLabel(
                info_frame,
                text="✓ Verificación exitosa (error despreciable)",
                font=ctk.CTkFont(size=15),
                text_color=self.colores['success']
            ).pack(pady=(0, 20))
    
    def crear_seccion_solucion(self, parent):
        frame = ctk.CTkFrame(parent, fg_color=self.colores['bg_card'], corner_radius=20)
        frame.pack(fill="x", pady=12)
        
        header = ctk.CTkFrame(frame, fg_color=self.colores['acento'], 
                             corner_radius=20, height=65)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header,
            text="⭐ SOLUCIÓN DEL SISTEMA",
            font=ctk.CTkFont(size=23, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(pady=20)
        
        self.x = np.matmul(self.A_inv, self.b)
        
        textbox = ctk.CTkTextbox(
            frame,
            height=170,
            font=ctk.CTkFont(family="Courier New", size=14, weight="bold"),
            fg_color=self.colores['bg_light']
        )
        textbox.pack(fill="x", padx=25, pady=20)
        
        contenido = "x = A⁻¹ · b\n\n"
        contenido += self.formatear_vector(self.x, "x")
        
        textbox.insert("1.0", contenido)
        textbox.configure(state="disabled")
    
    def crear_seccion_verificacion_solucion(self, parent):
        frame = ctk.CTkFrame(parent, fg_color=self.colores['bg_card'], corner_radius=20)
        frame.pack(fill="x", pady=12)
        
        header = ctk.CTkFrame(frame, fg_color=self.colores['success'], 
                             corner_radius=20, height=65)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header,
            text="✓ VERIFICACIÓN: A · x = b",
            font=ctk.CTkFont(size=23, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(pady=20)
        
        Ax = np.matmul(self.A, self.x)
        error = np.linalg.norm(Ax - self.b)
        
        info_frame = ctk.CTkFrame(frame, fg_color=self.colores['bg_light'], corner_radius=15)
        info_frame.pack(fill="x", padx=25, pady=20)
        
        info_text = f"Error de verificación: {error:.2e}"
        if error < 1e-10:
            info_text += "\n✓ La solución es correcta"
        
        ctk.CTkLabel(
            info_frame,
            text=info_text,
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color=self.colores['text_main']
        ).pack(pady=20)
    
    def crear_seccion_interpretacion(self, parent):
        frame = ctk.CTkFrame(parent, fg_color=self.colores['bg_card'], corner_radius=20)
        frame.pack(fill="x", pady=12)
        
        header = ctk.CTkFrame(frame, fg_color=self.colores['secundario'], 
                             corner_radius=20, height=65)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header,
            text="📊 INTERPRETACIÓN DE RESULTADOS",
            font=ctk.CTkFont(size=23, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(pady=20)
        
        f_max = np.max(np.abs(self.x))
        f_min = np.min(np.abs(self.x))
        f_prom = np.mean(np.abs(self.x))
        desbalance = f_max - f_min
        
        stats_frame = ctk.CTkFrame(frame, fg_color=self.colores['bg_light'], corner_radius=15)
        stats_frame.pack(fill="x", padx=25, pady=20)
        
        stats_text = f"""
Flujo máximo: {f_max:.4f}
Flujo mínimo: {f_min:.4f}
Flujo promedio: {f_prom:.4f}
Desbalance: {desbalance:.4f}
        """
        
        ctk.CTkLabel(
            stats_frame,
            text=stats_text.strip(),
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color=self.colores['text_main'],
            justify="left"
        ).pack(padx=30, pady=20)
        
        self.crear_grafico_distribucion(frame)
    
    def crear_grafico_distribucion(self, parent):
        graf_container = ctk.CTkFrame(parent, fg_color=self.colores['bg_light'], 
                                      corner_radius=15)
        graf_container.pack(fill="x", padx=22, pady=(10, 20))
        
        fig = Figure(figsize=(12, 5), facecolor=self.colores['bg_light'])
        ax = fig.add_subplot(111)
        ax.set_facecolor(self.colores['bg_light'])
        
        nodos = [f'Nodo {i+1}' for i in range(self.n)]
        x_pos = np.arange(self.n)
        
        colores_barras = [self.colores['principal'], self.colores['secundario'], 
                          self.colores['terciario'], self.colores['acento'], 
                          self.colores['success'], self.colores['warning']][:self.n]
        
        barras = ax.bar(x_pos, np.abs(self.x), color=colores_barras, alpha=0.9, 
                       edgecolor='white', linewidth=3, width=0.6)
        
        ax.set_xlabel('Nodos de la Red', color=self.colores['text_main'], 
                     fontsize=14, weight='bold')
        ax.set_ylabel('Flujo de Datos', color=self.colores['text_main'], 
                     fontsize=14, weight='bold')
        ax.set_title('Distribución de Flujo por Nodo', 
                    color=self.colores['text_main'], fontsize=17, weight='bold', pad=20)
        ax.set_xticks(x_pos)
        ax.set_xticklabels(nodos, color=self.colores['text_main'], fontsize=12, weight='bold')
        ax.tick_params(colors=self.colores['text_main'], labelsize=11)
        ax.grid(True, alpha=0.2, color=self.colores['text_sec'], linestyle='--', linewidth=1.5)
        
        for spine in ax.spines.values():
            spine.set_color(self.colores['text_sec'])
            spine.set_linewidth(2)
        
        for i, (barra, valor) in enumerate(zip(barras, np.abs(self.x))):
            height = barra.get_height()
            ax.text(barra.get_x() + barra.get_width()/2., height,
                   f'{valor:.2f}',
                   ha='center', va='bottom', 
                   color=self.colores['text_main'], 
                   fontsize=11, weight='bold')
        
        canvas = FigureCanvasTkAgg(fig, master=graf_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=20)
    
    def crear_seccion_fundamento_teorico(self, parent):
        frame = ctk.CTkFrame(parent, fg_color=self.colores['bg_card'], corner_radius=20)
        frame.pack(fill="x", pady=12)
        
        header = ctk.CTkFrame(frame, fg_color=self.colores['acento'], 
                             corner_radius=20, height=65)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header,
            text="📚 FUNDAMENTO TEÓRICO DE LA OPTIMIZACIÓN",
            font=ctk.CTkFont(size=23, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(pady=20)
        
        texto = """
Este método optimiza la red porque:

1. UNICIDAD: La solución x = A⁻¹·b es única y matemáticamente exacta
2. MINIMIZACIÓN: Se minimiza el error ||A·x - b||² (norma euclidiana)
3. EFICIENCIA: El flujo se distribuye respetando las capacidades
4. EQUILIBRIO: Se evita congestión en los nodos del sistema

La inversión matricial garantiza que las demandas se satisfacen 
de forma óptima dadas las restricciones del sistema de comunicaciones.
        """
        
        text_frame = ctk.CTkFrame(frame, fg_color=self.colores['bg_light'], corner_radius=15)
        text_frame.pack(fill="x", padx=25, pady=20)
        
        ctk.CTkLabel(
            text_frame,
            text=texto.strip(),
            font=ctk.CTkFont(size=14),
            text_color=self.colores['text_main'],
            justify="left"
        ).pack(anchor="w", padx=30, pady=25)
    
    def abrir_ventana_gauss_jordan(self):
        if self.A_inv is None:
            try:
                self.A_inv = np.linalg.inv(self.A)
            except:
                messagebox.showerror("Error", "No se puede calcular la inversa. La matriz no es invertible.")
                return
        
        ventana = ctk.CTkToplevel(self)
        ventana.title("🔬 Procedimiento Gauss-Jordan")
        ventana.geometry("1500x950")
        ventana.configure(fg_color=self.colores['bg_main'])
        
        header_container = ctk.CTkFrame(ventana, fg_color="transparent", height=120)
        header_container.pack(fill="x")
        header_container.pack_propagate(False)
        
        header = ctk.CTkFrame(header_container, fg_color=self.colores['terciario'], 
                             corner_radius=0, height=120)
        header.pack(fill="both", expand=True)
        
        title_frame = ctk.CTkFrame(header, fg_color="transparent")
        title_frame.pack(expand=True)
        
        ctk.CTkLabel(
            title_frame,
            text="🔬",
            font=ctk.CTkFont(size=48)
        ).pack(pady=(15, 5))
        
        ctk.CTkLabel(
            title_frame,
            text="MÉTODO DE GAUSS-JORDAN",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color="white"
        ).pack()
        
        ctk.CTkLabel(
            title_frame,
            text="Transformación [A | I] → [I | A⁻¹] paso a paso",
            font=ctk.CTkFont(size=15),
            text_color=self.colores['text_sec']
        ).pack(pady=(5, 10))
        
        tab_view = ctk.CTkTabview(ventana, height=700,
                                   fg_color=self.colores['bg_card'],
                                   segmented_button_fg_color=self.colores['bg_light'],
                                   segmented_button_selected_color=self.colores['principal'],
                                   segmented_button_selected_hover_color=self.colores['secundario'])
        tab_view.pack(fill="both", expand=True, padx=25, pady=(0, 20))
        
        pasos_data = self.generar_pasos_gauss_jordan(self.A.copy())
        
        tab_general = tab_view.add("📋 Resumen")
        self.crear_tab_resumen_gauss(tab_general, pasos_data)
        
        tab_pasos = tab_view.add("🔢 Paso a Paso")
        self.crear_tab_pasos_detallados(tab_pasos, pasos_data)
        
        tab_verif = tab_view.add("✓ Verificación")
        self.crear_tab_verificacion_gauss(tab_verif, pasos_data)
        
        tab_texto = tab_view.add("📄 Texto Completo")
        texto_completo = self.generar_texto_completo_gauss(pasos_data)
        self.crear_tab_texto_completo(tab_texto, texto_completo)
        
        btn_container = ctk.CTkFrame(ventana, fg_color="transparent")
        btn_container.pack(pady=15)
        
        ctk.CTkButton(
            btn_container,
            text="📋 Copiar Todo",
            width=180,
            height=55,
            corner_radius=27,
            fg_color=self.colores['secundario'],
            hover_color=self.colores['principal'],
            text_color="white",
            font=ctk.CTkFont(size=16, weight="bold"),
            command=lambda: self.copiar_al_portapapeles(texto_completo, ventana)
        ).pack(side="left", padx=10)
        
        ctk.CTkButton(
            btn_container,
            text="💾 Exportar PDF",
            width=180,
            height=55,
            corner_radius=27,
            fg_color=self.colores['acento'],
            hover_color=self.colores['secundario'],
            text_color=self.colores['bg_main'],
            font=ctk.CTkFont(size=16, weight="bold"),
            command=lambda: self.exportar_gauss_jordan(texto_completo)
        ).pack(side="left", padx=10)
        
        ctk.CTkButton(
            btn_container,
            text="✕ Cerrar",
            width=180,
            height=55,
            corner_radius=27,
            fg_color=self.colores['warning'],
            hover_color=self.colores['warning'],
            text_color="white",
            font=ctk.CTkFont(size=16, weight="bold"),
            command=ventana.destroy
        ).pack(side="left", padx=10)
    
    def crear_tab_resumen_gauss(self, parent, pasos_data):
        scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=20)
        
        card_inicial = ctk.CTkFrame(scroll, fg_color=self.colores['bg_light'], corner_radius=18)
        card_inicial.pack(fill="x", pady=10)
        
        ctk.CTkLabel(
            card_inicial,
            text="🎯 Matriz Aumentada Inicial",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=self.colores['principal']
        ).pack(pady=15)
        
        textbox_inicial = ctk.CTkTextbox(
            card_inicial,
            height=150,
            font=ctk.CTkFont(family="Courier New", size=12),
            fg_color=self.colores['bg_main']
        )
        textbox_inicial.pack(fill="x", padx=20, pady=(0, 15))
        textbox_inicial.insert("1.0", pasos_data['matriz_inicial'])
        textbox_inicial.configure(state="disabled")
        
        stats_frame = ctk.CTkFrame(scroll, fg_color=self.colores['bg_light'], corner_radius=18)
        stats_frame.pack(fill="x", pady=10)
        
        ctk.CTkLabel(
            stats_frame,
            text="📊 Estadísticas del Proceso",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=self.colores['secundario']
        ).pack(pady=15)
        
        stats_grid = ctk.CTkFrame(stats_frame, fg_color="transparent")
        stats_grid.pack(pady=(0, 20))
        
        estadisticas = [
            ("Total de Pasos", str(pasos_data['total_pasos']), self.colores['principal']),
            ("Fase Escalonamiento", str(pasos_data['num_pasos_fase1']), self.colores['secundario']),
            ("Fase Reducción", str(pasos_data['num_pasos_fase2']), self.colores['terciario']),
            ("Dimensión Matriz", f"{self.n}×{self.n}", self.colores['acento'])
        ]
        
        for i, (label, valor, color) in enumerate(estadisticas):
            stat_card = ctk.CTkFrame(stats_grid, fg_color=self.colores['bg_main'], 
                                    corner_radius=12, width=200, height=100)
            stat_card.grid(row=i//2, column=i%2, padx=15, pady=15, sticky="nsew")
            
            ctk.CTkLabel(
                stat_card,
                text=valor,
                font=ctk.CTkFont(size=36, weight="bold"),
                text_color=color
            ).pack(pady=(15, 5))
            
            ctk.CTkLabel(
                stat_card,
                text=label,
                font=ctk.CTkFont(size=13),
                text_color=self.colores['text_sec']
            ).pack(pady=(0, 15))
        
        card_final = ctk.CTkFrame(scroll, fg_color=self.colores['bg_light'], corner_radius=18)
        card_final.pack(fill="x", pady=10)
        
        ctk.CTkLabel(
            card_final,
            text="🎉 Matriz Inversa Obtenida",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=self.colores['success']
        ).pack(pady=15)
        
        textbox_final = ctk.CTkTextbox(
            card_final,
            height=150,
            font=ctk.CTkFont(family="Courier New", size=12),
            fg_color=self.colores['bg_main']
        )
        textbox_final.pack(fill="x", padx=20, pady=(0, 15))
        textbox_final.insert("1.0", pasos_data['matriz_final'])
        textbox_final.configure(state="disabled")
    
    def crear_tab_pasos_detallados(self, parent, pasos_data):
        """Crea tab con pasos detallados en cards colapsables"""
        scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=20)
        
        info_frame = ctk.CTkFrame(scroll, fg_color=self.colores['acento'], 
                                 corner_radius=15, height=60)
        info_frame.pack(fill="x", pady=(0, 20))
        info_frame.pack_propagate(False)
        
        ctk.CTkLabel(
            info_frame,
            text="💡 Haz clic en cada paso para ver los detalles de la operación",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(pady=18)
        
        fase1_header = ctk.CTkFrame(scroll, fg_color=self.colores['principal'], 
                                    corner_radius=15, height=50)
        fase1_header.pack(fill="x", pady=(0, 10))
        fase1_header.pack_propagate(False)
        
        ctk.CTkLabel(
            fase1_header,
            text="🔹 FASE 1: ESCALONAMIENTO (Crear 1's en diagonal)",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="white"
        ).pack(pady=15)
        
        for i, paso in enumerate(pasos_data['pasos_fase1'], 1):
            self.crear_card_paso(scroll, i, paso, self.colores['principal'])
        
        fase2_header = ctk.CTkFrame(scroll, fg_color=self.colores['secundario'], 
                                    corner_radius=15, height=50)
        fase2_header.pack(fill="x", pady=(20, 10))
        fase2_header.pack_propagate(False)
        
        ctk.CTkLabel(
            fase2_header,
            text="🔸 FASE 2: REDUCCIÓN (Crear 0's sobre diagonal)",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="white"
        ).pack(pady=15)
        
        inicio_fase2 = len(pasos_data['pasos_fase1']) + 1
        for i, paso in enumerate(pasos_data['pasos_fase2'], inicio_fase2):
            self.crear_card_paso(scroll, i, paso, self.colores['secundario'])
    
    def crear_card_paso(self, parent, numero, paso, color):
        card = ctk.CTkFrame(parent, fg_color=self.colores['bg_light'], 
                           corner_radius=12)
        card.pack(fill="x", pady=6)
        
        header = ctk.CTkFrame(card, fg_color="transparent")
        header.pack(fill="x", padx=15, pady=12)
        
        num_badge = ctk.CTkFrame(header, fg_color=color, corner_radius=12, 
                                width=60, height=40)
        num_badge.pack(side="left", padx=(0, 15))
        num_badge.pack_propagate(False)
        
        ctk.CTkLabel(
            num_badge,
            text=str(numero),
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="white"
        ).pack(expand=True)
        
        ctk.CTkLabel(
            header,
            text=paso['descripcion'],
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=self.colores['text_main'],
            anchor="w"
        ).pack(side="left", fill="x", expand=True)
        
        content = ctk.CTkFrame(card, fg_color=self.colores['bg_main'], corner_radius=10)
        content.pack(fill="x", padx=15, pady=(0, 12))
        
        textbox = ctk.CTkTextbox(
            content,
            height=120,
            font=ctk.CTkFont(family="Courier New", size=11),
            fg_color=self.colores['bg_main']
        )
        textbox.pack(fill="x", padx=10, pady=10)
        textbox.insert("1.0", paso['matriz'])
        textbox.configure(state="disabled")
    
    def crear_tab_verificacion_gauss(self, parent, pasos_data):
        scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            scroll,
            text="✓ Verificación de la Inversa",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=self.colores['success']
        ).pack(pady=20)
        
        card_prueba = ctk.CTkFrame(scroll, fg_color=self.colores['bg_light'], 
                                   corner_radius=18)
        card_prueba.pack(fill="x", pady=10)
        
        ctk.CTkLabel(
            card_prueba,
            text="🔬 Prueba: A × A⁻¹ = I",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=self.colores['principal']
        ).pack(pady=15)
        
        producto = np.matmul(self.A, self.A_inv)
        error = np.linalg.norm(producto - np.eye(self.n))
        
        matrices_frame = ctk.CTkFrame(card_prueba, fg_color="transparent")
        matrices_frame.pack(padx=20, pady=10)
        
        col_a = ctk.CTkFrame(matrices_frame, fg_color=self.colores['bg_main'], 
                            corner_radius=12)
        col_a.pack(side="left", padx=10, pady=10)
        
        ctk.CTkLabel(
            col_a,
            text="Matriz A",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=self.colores['text_sec']
        ).pack(pady=10)
        
        text_a = ctk.CTkTextbox(col_a, width=250, height=150,
                                font=ctk.CTkFont(family="Courier New", size=10),
                                fg_color=self.colores['bg_light'])
        text_a.pack(padx=10, pady=(0, 10))
        text_a.insert("1.0", self.formatear_matriz(self.A))
        text_a.configure(state="disabled")
        
        ctk.CTkLabel(
            matrices_frame,
            text="×",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color=self.colores['acento']
        ).pack(side="left", padx=10)
        
        col_ainv = ctk.CTkFrame(matrices_frame, fg_color=self.colores['bg_main'], 
                               corner_radius=12)
        col_ainv.pack(side="left", padx=10, pady=10)
        
        ctk.CTkLabel(
            col_ainv,
            text="Matriz A⁻¹",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=self.colores['text_sec']
        ).pack(pady=10)
        
        text_ainv = ctk.CTkTextbox(col_ainv, width=250, height=150,
                                   font=ctk.CTkFont(family="Courier New", size=10),
                                   fg_color=self.colores['bg_light'])
        text_ainv.pack(padx=10, pady=(0, 10))
        text_ainv.insert("1.0", self.formatear_matriz(self.A_inv))
        text_ainv.configure(state="disabled")
        
        ctk.CTkLabel(
            matrices_frame,
            text="=",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color=self.colores['acento']
        ).pack(side="left", padx=10)
        
        
        col_prod = ctk.CTkFrame(matrices_frame, fg_color=self.colores['bg_main'], 
                               corner_radius=12)
        col_prod.pack(side="left", padx=10, pady=10)
        
        ctk.CTkLabel(
            col_prod,
            text="Producto",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=self.colores['text_sec']
        ).pack(pady=10)
        
        text_prod = ctk.CTkTextbox(col_prod, width=250, height=150,
                                   font=ctk.CTkFont(family="Courier New", size=10),
                                   fg_color=self.colores['bg_light'])
        text_prod.pack(padx=10, pady=(0, 10))
        text_prod.insert("1.0", self.formatear_matriz(producto))
        text_prod.configure(state="disabled")
        
        error_frame = ctk.CTkFrame(card_prueba, 
                                   fg_color=self.colores['success'] if error < 1e-10 else self.colores['warning'],
                                   corner_radius=15)
        error_frame.pack(fill="x", padx=20, pady=15)
        
        ctk.CTkLabel(
            error_frame,
            text=f"Error: {error:.2e}",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="white"
        ).pack(pady=15)
        
        if error < 1e-10:
            resultado = ctk.CTkFrame(scroll, fg_color=self.colores['success'], 
                                    corner_radius=20, height=80)
            resultado.pack(fill="x", pady=20)
            resultado.pack_propagate(False)
            
            ctk.CTkLabel(
                resultado,
                text="✓ VERIFICACIÓN EXITOSA - La inversa es correcta",
                font=ctk.CTkFont(size=22, weight="bold"),
                text_color="white"
            ).pack(expand=True)
    
    def crear_tab_texto_completo(self, parent, texto):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        info = ctk.CTkFrame(frame, fg_color=self.colores['bg_light'], 
                           corner_radius=15, height=60)
        info.pack(fill="x", pady=(0, 15))
        info.pack_propagate(False)
        
        ctk.CTkLabel(
            info,
            text="📄 Texto completo del procedimiento (listo para copiar o exportar)",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=self.colores['text_main']
        ).pack(pady=18)
        
        textbox = ctk.CTkTextbox(
            frame,
            font=ctk.CTkFont(family="Courier New", size=11),
            fg_color=self.colores['bg_light']
        )
        textbox.pack(fill="both", expand=True)
        textbox.insert("1.0", texto)
        textbox.configure(state="disabled")
    
    def generar_pasos_gauss_jordan(self, A):
        n = A.shape[0]
        aumentada = np.hstack([A, np.eye(n)])
        
        pasos_fase1_lista = []
        pasos_fase2_lista = []
        
        resultado = {
            'matriz_inicial': self.formatear_matriz_aumentada(aumentada, n),
            'pasos_fase1': [],
            'pasos_fase2': [],
            'matriz_final': '',
            'total_pasos': 0,
            'num_pasos_fase1': 0,
            'num_pasos_fase2': 0
        }
        
        for i in range(n):
            pivote = aumentada[i, i]
            
            if abs(pivote - 1.0) > 1e-10:
                aumentada[i, :] = aumentada[i, :] / pivote
                pasos_fase1_lista.append({
                    'descripcion': f"F{i+1} → F{i+1} / {pivote:.4f}  (normalizar diagonal)",
                    'matriz': self.formatear_matriz_aumentada(aumentada, n)
                })
            
            for j in range(i + 1, n):
                factor = aumentada[j, i]
                if abs(factor) > 1e-10:
                    aumentada[j, :] = aumentada[j, :] - factor * aumentada[i, :]
                    pasos_fase1_lista.append({
                        'descripcion': f"F{j+1} → F{j+1} - ({factor:.4f}) × F{i+1}  (eliminar bajo diagonal)",
                        'matriz': self.formatear_matriz_aumentada(aumentada, n)
                    })
        
        for i in range(n - 1, -1, -1):
            for j in range(i - 1, -1, -1):
                factor = aumentada[j, i]
                if abs(factor) > 1e-10:
                    aumentada[j, :] = aumentada[j, :] - factor * aumentada[i, :]
                    pasos_fase2_lista.append({
                        'descripcion': f"F{j+1} → F{j+1} - ({factor:.4f}) × F{i+1}  (eliminar sobre diagonal)",
                        'matriz': self.formatear_matriz_aumentada(aumentada, n)
                    })
        
        resultado['pasos_fase1'] = pasos_fase1_lista
        resultado['pasos_fase2'] = pasos_fase2_lista
        resultado['matriz_final'] = f"A⁻¹ =\n\n{self.formatear_matriz(aumentada[:, n:])}"
        resultado['total_pasos'] = len(pasos_fase1_lista) + len(pasos_fase2_lista)
        resultado['num_pasos_fase1'] = len(pasos_fase1_lista)
        resultado['num_pasos_fase2'] = len(pasos_fase2_lista)
        
        return resultado
    
    def generar_texto_completo_gauss(self, pasos_data):
        texto = "=" * 100 + "\n"
        texto += "MÉTODO DE GAUSS-JORDAN PARA INVERSIÓN DE MATRICES\n"
        texto += "=" * 100 + "\n\n"
        texto += "Objetivo: Transformar [A | I] → [I | A⁻¹]\n\n"
        
        texto += "MATRIZ AUMENTADA INICIAL:\n"
        texto += pasos_data['matriz_inicial'] + "\n\n"
        
        texto += "-" * 100 + "\n"
        texto += "FASE 1: ESCALONAMIENTO\n"
        texto += "-" * 100 + "\n\n"
        
        for i, paso in enumerate(pasos_data['pasos_fase1'], 1):
            texto += f"Paso {i}: {paso['descripcion']}\n\n"
            texto += paso['matriz'] + "\n\n"
        
        texto += "-" * 100 + "\n"
        texto += "FASE 2: REDUCCIÓN\n"
        texto += "-" * 100 + "\n\n"
        
        inicio = len(pasos_data['pasos_fase1']) + 1
        for i, paso in enumerate(pasos_data['pasos_fase2'], inicio):
            texto += f"Paso {i}: {paso['descripcion']}\n\n"
            texto += paso['matriz'] + "\n\n"
        
        texto += "=" * 100 + "\n"
        texto += "RESULTADO FINAL\n"
        texto += "=" * 100 + "\n\n"
        texto += pasos_data['matriz_final'] + "\n\n"
        texto += f"Total de pasos: {pasos_data['total_pasos']}\n"
        texto += "=" * 100 + "\n"
        
        return texto
    
    def exportar_gauss_jordan(self, texto):
        try:
            nombre = "gauss_jordan_procedimiento.txt"
            with open(nombre, 'w', encoding='utf-8') as f:
                f.write(texto)
            messagebox.showinfo("💾 Exportado", 
                              f"Procedimiento guardado en:\n{nombre}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo exportar:\n{e}")
    
    def mostrar_optimizacion(self):
        self.limpiar()
        self.fase = 3
        
        main_scroll = ctk.CTkScrollableFrame(self, fg_color=self.colores['bg_main'])
        main_scroll.pack(fill="both", expand=True, padx=40, pady=35)
        
        header_opt = ctk.CTkFrame(main_scroll, fg_color=self.colores['acento'], 
                                  corner_radius=25, height=110)
        header_opt.pack(fill="x", pady=(0, 30))
        header_opt.pack_propagate(False)
        
        ctk.CTkLabel(
            header_opt,
            text="🚀 OPTIMIZACIÓN Y SIMULACIÓN DE ESCENARIOS",
            font=ctk.CTkFont(size=40, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(pady=32)
        
        self.crear_panel_referencia(main_scroll)
        
        self.crear_panel_simulador(main_scroll)
        
        if self.escenarios:
            self.crear_panel_comparacion(main_scroll)
        
        btns_opt = ctk.CTkFrame(main_scroll, fg_color="transparent")
        btns_opt.pack(pady=45)
        
        ctk.CTkButton(
            btns_opt,
            text="🔄 Sistema Nuevo",
            width=300,
            height=70,
            corner_radius=35,
            fg_color="transparent",
            border_width=3,
            border_color=self.colores['text_sec'],
            hover_color=self.colores['bg_light'],
            font=ctk.CTkFont(size=18),
            command=self.mostrar_bienvenida
        ).pack(side="left", padx=12)
        
        ctk.CTkButton(
            btns_opt,
            text="← VOLVER AL ANÁLISIS",
            width=420,
            height=70,
            corner_radius=35,
            fg_color=self.colores['principal'],
            hover_color=self.colores['secundario'],
            text_color="white",
            font=ctk.CTkFont(size=20, weight="bold"),
            command=self.ejecutar_analisis
        ).pack(side="left", padx=12)
    
    def crear_panel_referencia(self, parent):
        frame = ctk.CTkFrame(parent, fg_color=self.colores['bg_card'], corner_radius=20)
        frame.pack(fill="x", pady=12)
        
        header = ctk.CTkFrame(frame, fg_color=self.colores['secundario'], 
                             corner_radius=20, height=65)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header,
            text="📌 SISTEMA DE REFERENCIA ACTUAL",
            font=ctk.CTkFont(size=23, weight="bold"),
            text_color="white"
        ).pack(pady=20)
        
        if self.x is not None:
            f_max = np.max(np.abs(self.x))
            f_min = np.min(np.abs(self.x))
            desb = f_max - f_min
            
            info_frame = ctk.CTkFrame(frame, fg_color=self.colores['bg_light'], 
                                     corner_radius=15)
            info_frame.pack(fill="x", padx=25, pady=20)
            
            stats = f"Desbalance Actual: {desb:.4f} • Flujo Máx: {f_max:.4f} • Flujo Mín: {f_min:.4f}"
            
            ctk.CTkLabel(
                info_frame,
                text=stats,
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=self.colores['text_main']
            ).pack(pady=20)
    
    def crear_panel_simulador(self, parent):
        frame = ctk.CTkFrame(parent, fg_color=self.colores['bg_card'], corner_radius=20)
        frame.pack(fill="x", pady=12)
        
        header = ctk.CTkFrame(frame, fg_color=self.colores['acento'], 
                             corner_radius=20, height=65)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header,
            text="⚙ SIMULADOR DE ESCENARIOS DE CARGA",
            font=ctk.CTkFont(size=23, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(pady=20)
        
        ctk.CTkLabel(
            frame,
            text="Selecciona un escenario para simular diferentes condiciones de carga en la red",
            font=ctk.CTkFont(size=14),
            text_color=self.colores['text_sec']
        ).pack(pady=(20, 15))
        
        escenarios_data = [
            ("💥", "Carga Alta", "Duplicar todas las demandas", "alta", 
             self.colores['warning']),
            ("⚡", "Carga Extrema", "Triplicar demanda del sistema", "maxima", 
             self.colores['principal']),
            ("⚖️", "Carga Balanceada", "Demanda uniforme en todos los nodos", "balanceada", 
             self.colores['success']),
            ("🎲", "Carga Aleatoria", "Valores aleatorios de demanda", "aleatoria", 
             self.colores['terciario'])
        ]
        
        for emoji, nombre, desc, tipo, color in escenarios_data:
            esc_card = ctk.CTkFrame(frame, fg_color=self.colores['bg_light'], 
                                   corner_radius=15, height=100)
            esc_card.pack(fill="x", padx=25, pady=8)
            esc_card.pack_propagate(False)
            
            ctk.CTkLabel(
                esc_card,
                text=emoji,
                font=ctk.CTkFont(size=32)
            ).pack(side="left", padx=(25, 15))
            
            text_container = ctk.CTkFrame(esc_card, fg_color="transparent")
            text_container.pack(side="left", fill="both", expand=True)
            
            ctk.CTkLabel(
                text_container,
                text=nombre,
                font=ctk.CTkFont(size=17, weight="bold"),
                text_color=self.colores['text_main'],
                anchor="w"
            ).pack(anchor="w", pady=(18, 3))
            
            ctk.CTkLabel(
                text_container,
                text=desc,
                font=ctk.CTkFont(size=13),
                text_color=self.colores['text_sec'],
                anchor="w"
            ).pack(anchor="w", pady=(0, 18))
            
            ctk.CTkButton(
                esc_card,
                text="▶ Simular",
                width=140,
                height=48,
                corner_radius=24,
                fg_color=color,
                hover_color=self.colores['secundario'],
                text_color="white",
                font=ctk.CTkFont(size=14, weight="bold"),
                command=lambda t=tipo, n=nombre: self.simular_escenario_nuevo(t, n)
            ).pack(side="right", padx=20)
        
        ctk.CTkFrame(frame, fg_color="transparent", height=20).pack()
    
    def simular_escenario_nuevo(self, tipo, nombre):
        b_nuevo = self.b_original.copy()
        
        if tipo == "alta":
            b_nuevo = b_nuevo * 2
        elif tipo == "maxima":
            b_nuevo = b_nuevo * 3
        elif tipo == "balanceada":
            b_nuevo = np.full(self.n, np.mean(self.b_original))
        elif tipo == "aleatoria":
            b_nuevo = np.random.uniform(80, 320, self.n)
        
        self.resolver_y_guardar_escenario(nombre, self.A_original.copy(), b_nuevo)
    
    def resolver_y_guardar_escenario(self, nombre, A, b):
        try:
            A_inv_esc = np.linalg.inv(A)
            x_esc = np.matmul(A_inv_esc, b)
            
            f_max = np.max(np.abs(x_esc))
            f_min = np.min(np.abs(x_esc))
            f_prom = np.mean(np.abs(x_esc))
            desb = f_max - f_min
            
            escenario = {
                'nombre': nombre,
                'A': A,
                'b': b,
                'x': x_esc,
                'desbalance': desb,
                'flujo_max': f_max,
                'flujo_min': f_min,
                'flujo_prom': f_prom
            }
            
            self.escenarios.append(escenario)
            
            messagebox.showinfo(
                "✓ Simulación Exitosa",
                f"Escenario: {nombre}\n\nDesbalance: {desb:.4f}\nEscenarios totales: {len(self.escenarios)}"
            )
            
            self.mostrar_optimizacion()  # Refrescar
            
        except:
            messagebox.showerror("✗ Error", "No se pudo simular el escenario")
    
    def crear_panel_comparacion(self, parent):
        frame = ctk.CTkFrame(parent, fg_color=self.colores['bg_card'], corner_radius=20)
        frame.pack(fill="x", pady=12)
        
        header_comp = ctk.CTkFrame(frame, fg_color="transparent", height=70)
        header_comp.pack(fill="x", padx=25, pady=(20, 10))
        header_comp.pack_propagate(False)
        
        title_frame = ctk.CTkFrame(header_comp, fg_color=self.colores['principal'], 
                                  corner_radius=20)
        title_frame.pack(side="left")
        
        ctk.CTkLabel(
            title_frame,
            text=f"📊 COMPARACIÓN DE ESCENARIOS ({len(self.escenarios)})",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color=self.colores['bg_main']
        ).pack(padx=30, pady=18)
        
        ctk.CTkButton(
            header_comp,
            text="🗑️ Limpiar Todo",
            width=160,
            height=50,
            corner_radius=25,
            fg_color=self.colores['warning'],
            hover_color=self.colores['secundario'],
            text_color="white",
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.limpiar_escenarios_confirmacion
        ).pack(side="right")
        
        for idx, esc in enumerate(self.escenarios):
            item = ctk.CTkFrame(frame, fg_color=self.colores['bg_light'], corner_radius=12)
            item.pack(fill="x", padx=25, pady=6)
            
            num_badge = ctk.CTkFrame(item, fg_color=self.colores['terciario'], 
                                    corner_radius=15, width=50, height=50)
            num_badge.pack(side="left", padx=15, pady=10)
            num_badge.pack_propagate(False)
            
            ctk.CTkLabel(
                num_badge,
                text=str(idx+1),
                font=ctk.CTkFont(size=20, weight="bold"),
                text_color="white"
            ).pack(expand=True)
            
            ctk.CTkLabel(
                item,
                text=esc['nombre'][:35],
                font=ctk.CTkFont(size=15, weight="bold"),
                text_color=self.colores['text_main'],
                width=250,
                anchor="w"
            ).pack(side="left", padx=15, pady=12)
            
            ctk.CTkLabel(
                item,
                text=f"Desbalance: {esc['desbalance']:.4f}",
                font=ctk.CTkFont(size=13),
                text_color=self.colores['text_sec']
            ).pack(side="left", padx=15)
            
            ctk.CTkLabel(
                item,
                text=f"Prom: {esc['flujo_prom']:.2f}",
                font=ctk.CTkFont(size=13),
                text_color=self.colores['text_sec']
            ).pack(side="left", padx=15)
        
        ctk.CTkFrame(frame, fg_color="transparent", height=20).pack()
    
    def limpiar_escenarios_confirmacion(self):
        if messagebox.askyesno("⚠️ Confirmar", 
                              "¿Eliminar todos los escenarios simulados?"):
            self.escenarios = []
            self.mostrar_optimizacion()
    
    
    def formatear_matriz(self, matriz):
        texto = ""
        for fila in matriz:
            texto += "  ["
            for val in fila:
                texto += f" {val:10.5f} "
            texto += "]\n"
        return texto
    
    def formatear_vector(self, vector, nombre="b"):
        texto = ""
        for i, val in enumerate(vector):
            texto += f"  {nombre}[{i+1}] = {val:10.5f}\n"
        return texto
    
    def formatear_matriz_aumentada(self, aumentada, n):
        texto = ""
        for i, fila in enumerate(aumentada):
            texto += f"  F{i+1}: ["
            for j in range(n):
                texto += f" {fila[j]:9.5f} "
            texto += " │ "
            for j in range(n, 2*n):
                texto += f" {fila[j]:9.5f} "
            texto += "]\n"
        return texto
    
    def copiar_al_portapapeles(self, texto, ventana):
        try:
            ventana.clipboard_clear()
            ventana.clipboard_append(texto)
            messagebox.showinfo("✓ Copiado", "Texto copiado al portapapeles exitosamente")
        except:
            messagebox.showerror("✗ Error", "No se pudo copiar al portapapeles")
    
    def limpiar(self):
        for widget in self.winfo_children():
            widget.destroy()
    
    def ejecutar(self):
        self.mainloop()


if __name__ == "__main__":
    app = SistemaOptimizacionRedes()
    app.ejecutar()