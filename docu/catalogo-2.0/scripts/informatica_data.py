"""Sobre el curso / qué aprenderás / contenido del curso for every course in
"informática y software", transcribed verbatim from the original one-pager fichas in
catalogo 2026/Informática y software/. Keyed by codigo (matches cursos.json)."""

INFORMATICA = {
    1238084235: None,  # Inteligencia Artificial en acción — already in data.py (IA_SOBRE etc.)

    1238060887: {  # Excel Avanzado
        "sobre": ("En un mundo donde la toma de decisiones se basa cada vez más en el análisis de datos, "
            "contar con habilidades avanzadas en Excel te permitirá destacarte y aportar mayor valor en tu "
            "entorno laboral. Este curso te ayudará a desarrollar una mentalidad analítica y estratégica, "
            "optimizando tu capacidad para gestionar información compleja, automatizar procesos y visualizar "
            "datos de manera eficiente. Aprenderás a trabajar con herramientas avanzadas que te permitirán "
            "simplificar tareas repetitivas, mejorar la precisión de tus análisis y optimizar el flujo de "
            "trabajo en cualquier área profesional."),
        "aprenderas": ("Aprenderás a utilizar herramientas avanzadas de Excel para gestionar y analizar datos "
            "con mayor precisión y eficiencia. Dominarás funciones y fórmulas complejas, optimizarás procesos "
            "mediante la automatización, consolidarás y filtrarás información de forma estratégica, y crearás "
            "visualizaciones avanzadas para presentar datos de manera impactante."),
        "modulos": [
            ("1", "Funciones y fórmulas", [
                "funciones lógicas", "funciones de búsqueda", "repaso de tablas dinámicas",
                "repaso de auditoría", "repaso de anidación de funciones",
            ]),
            ("2", "Tablas y gráficos avanzados", [
                "consolidación de datos", "filtros avanzados", "manejo de escenarios en excel",
            ]),
            ("3", "Manejo de escenarios", [
                "creación de un formulario", "formularios con cuadros de controles", "automatización",
            ]),
        ],
    },

    1238058441: {  # Excel Intermedio
        "sobre": ("¡Dale un giro profesional a tus habilidades con Excel! Este curso intermedio te ayudará a "
            "dominar funciones y herramientas clave para optimizar tareas, analizar datos y destacarte en tu "
            "ámbito laboral. Aprende a utilizar funciones lógicas, fórmulas avanzadas, gráficos personalizados "
            "y tablas dinámicas para mejorar tu productividad y abrirte a nuevas oportunidades."),
        "aprenderas": ("Aprenderás a manejar funciones y fórmulas intermedias de Excel, a crear gráficos "
            "personalizados, a usar herramientas avanzadas como tablas dinámicas y filtros, y a optimizar "
            "tareas para analizar datos de manera eficiente y destacarte profesionalmente."),
        "modulos": [
            ("1", "Funciones y fórmulas intermedias", [
                "funciones lógicas y de búsqueda (si, y, o, no, buscar h, buscar v)",
                "fórmulas de texto (concatenar, izquierda, largo)",
                "fórmulas de fecha (fecha, dias, hora)",
                "funciones de base de datos (sumar.si, contar.si, promedio.si)",
            ]),
            ("2", "Herramientas de análisis de datos", [
                "tipos de gráficos y sus usos",
                "personalización de diseño, estilo y formatos de los gráficos",
                "vista en 3d y giro en 3d",
            ]),
            ("3", "Optimización de tareas", [
                "filtros avanzados y segmentación de datos", "tablas dinámicas", "auditoría", "validación de datos",
            ]),
        ],
    },

    1238057720: {  # Excel Básico
        "sobre": ("¡Desata el poder de Excel y transforma tu eficiencia laboral! Descubre cómo este programa "
            "puede simplificar tu trabajo diario a través de nuestro curso integral que cubre desde la "
            "introducción y manejo de datos, hasta fórmulas y herramientas fundamentales de visualización. "
            "Aprenderás a organizar, calcular y presentar información de manera profesional. Este es tu primer "
            "paso hacia el dominio de Excel, donde cada herramienta ampliará tu potencial profesional y te "
            "equipará para enfrentar desafíos laborales con total confianza."),
        "aprenderas": ("Adquirirás conocimientos que te permitirán navegar la interfaz de Excel y comprender "
            "sus elementos básicos, ingresar y manipular datos con confianza, personalizar tus celdas, crear "
            "y editar fórmulas sencillas para cálculos precisos, utilizar funciones clave para análisis de "
            "datos, y guardar tus archivos de Excel de manera eficiente."),
        "modulos": [
            ("1", "Introducción a Excel", [
                "definiciones básicas de excel", "cómo acceder a excel desde el menú inicio",
                "exploración de los elementos de la ventana de excel",
                "uso de celdas, filas, columnas y hojas",
                "importancia de la barra de fórmulas y la hoja de cálculo",
                "proceso para crear y abrir libros de trabajo en excel",
                "métodos para guardar y cerrar libros de trabajo",
                "opciones de guardado",
                "funciones para guardar automáticamente y recuperar archivos",
                "pasos para cerrar un libro de trabajo correctamente",
            ]),
            ("2", "Manejo y formato de celdas", [
                "ingreso de datos en las celdas",
                "manipulación de datos",
                "personalización del formato de celdas",
                "aplicación de estilos y formatos condicionales",
                "ajustes en el tamaño de filas y columnas",
                "organización y alineación del contenido",
                "inclusión de objetos como imágenes y wordart",
                "configuración de la presentación de la página para impresión",
            ]),
            ("3", "Fórmulas y funciones", [
                "conceptos básicos de fórmulas en excel",
                "creación y edición de fórmulas sencillas",
                "uso de referencias relativas, absolutas y mixtas",
                "técnicas de direccionamiento en fórmulas",
                "exploración de funciones comunes en excel",
                "aplicación práctica de funciones en ejemplos",
                "descripción y uso de diez funciones esenciales en excel",
                "ejemplos prácticos de cada función",
                "introducción a la función si",
            ]),
        ],
    },

    1238041287: {  # Introducción al Power BI
        "sobre": ("Este curso entrega las herramientas necesarias para poder iniciarte en el programa Power "
            "BI, analizando datos de manera simplificada en tu área de trabajo. Al ser un curso inicial, "
            "aprenderás desde conceptos fundamentales como su instalación y descarga hasta otras "
            "características más avanzadas como carga de datos y generación de informes. Se espera que los "
            "participantes al terminar este curso comprendan la importancia y utilidad de esta interfaz, "
            "pudiendo ocupar día a día este programa en el lugar de trabajo."),
        "aprenderas": ("Distinguirás los elementos básicos que componen Power BI, en cuanto a su descarga, "
            "instalación y estructura. Luego revisarás las herramientas que permiten cargar datos en Power BI "
            "en el contexto laboral. Finalmente, aplicarás herramientas de análisis de datos para la creación "
            "de informes básicos en esta interfaz."),
        "modulos": [
            ("1", "¿Cómo empezar a usar Power BI?", [
                "conceptos fundamentales y características de power bi",
                "instalación y configuración inicial de power bi desktop",
                "estructura de funcionamiento de la interfaz (cinco bloques)",
                "principales vistas y entornos del programa",
            ]),
            ("2", "Carga de datos", [
                "aprendiendo a usar power query",
                "cómo ejecutar acciones en power query",
                "principales componentes de la transformación de datos",
                "ejercicio práctico para el uso de power query",
                "relaciones al interior de power bi",
                "tipos de relaciones",
            ]),
            ("3", "Generación de informes", [
                "generación de visualizaciones",
                "creación de informes con herramientas básicas (tabla, tarjeta y segmentador)",
                "formatos para visualizaciones específicas y edición de objetos",
                "aplicación de objetos en hojas distintas (matriz, ubicación geográfica, entre otros)",
            ]),
        ],
    },

    1238042913: {  # Microsoft 365
        "sobre": ("Con el curso de Microsoft 365, podrás adquirir todos los conocimientos necesarios para "
            "trabajar colaborativamente con las distintas aplicaciones y herramientas de uno de los programas "
            "informáticos más usados del mundo. Esperamos que te familiarices con las nuevas aplicaciones de "
            "esta versión de Microsoft Office, aprendiendo el uso de herramientas colaborativas que podrás "
            "aplicar conectándote con tus compañeros de trabajo, compartiendo, enviando y editando documentos "
            "en línea, entre otros beneficios para tu desarrollo laboral."),
        "aprenderas": ("Todas las herramientas para el uso colaborativo de las distintas aplicaciones de "
            "Microsoft 365, desde el manejo de OneDrive para trabajar en línea con documentos como Word, "
            "Excel y PowerPoint, hasta conocer los distintos usos de Microsoft Teams para la coordinación y "
            "administración dentro de tu lugar de trabajo."),
        "modulos": [
            ("1", "Introducción a Microsoft 365", [
                "¿qué es microsoft 365?", "grupos de usuarios",
                "principales aplicaciones (word, excel, powerpoint, defender, clipchamp) y sus usos",
            ]),
            ("2", "Documentos colaborativos", [
                "cómo usar de manera colaborativa las aplicaciones", "alcances y usos de outlook",
                "cómo crear una plantilla de correo y manejo de nube onedrive",
                "recomendaciones para proteger la información de la nube",
            ]),
            ("3", "Herramientas de colaboración", [
                "uso de microsoft teams", "funcionamiento de apps secundarias (to do, onedrive, sway)",
                "uso de yammer", "uso de sharepoint",
            ]),
        ],
    },

    1238058951: {  # Microsoft Teams
        "sobre": ("Sumérgete en el mundo de Microsoft Teams y domina el arte de la colaboración digital. Este "
            "curso está diseñado para transformarte en un experto en coordinar y gestionar equipos de trabajo "
            "eficientemente dentro de Teams. Desde las funciones básicas hasta las más avanzadas, aprenderás "
            "a crear y administrar equipos, optimizar tus reuniones virtuales y colaborar en documentos en "
            "tiempo real."),
        "aprenderas": ("Aprenderás a configurar y personalizar Microsoft Teams para mejorar la comunicación y "
            "colaboración dentro de tu equipo. Descubrirás cómo crear y gestionar equipos y canales, realizar "
            "reuniones efectivas, coeditar documentos y utilizar pestañas para una colaboración más eficiente. "
            "Además, dominarás las herramientas avanzadas como la moderación de reuniones y la integración de "
            "OneNote, optimizando así tu entorno de trabajo virtual."),
        "modulos": [
            ("1", "Conociendo Microsoft Teams", [
                "¿qué es microsoft teams?", "comunicación en teams",
                "configuración personal y gestión de notificaciones",
            ]),
            ("2", "Colaboración y gestión de equipos", [
                "creación y administración de equipos y canales", "reuniones efectivas en teams",
                "colaboración en documentos y uso de pestañas",
            ]),
            ("3", "Funcionalidades avanzadas en Teams", [
                "procesos avanzados en reuniones de teams", "uso efectivo de onenote en teams",
                "gestión y uso de salas de chat en teams",
            ]),
        ],
    },

    1238044827: {  # Power BI Avanzado
        "sobre": ("El curso avanzado de Power BI otorga un conocimiento más profundo de esta interesante "
            "herramienta de inteligencia de negocios. Se espera que cada participante sea capaz de emplear "
            "elementos más complejos en la creación de informes personalizados, aplicando opciones de Power "
            "Query junto con el lenguaje de programación DAX e incluso mapas de georreferencia."),
        "aprenderas": ("Herramientas para anexar o combinar consultas, personalizar consultas con Power Query "
            "y aplicar lenguaje de programación DAX en columnas y medidas calculadas. También conocerás "
            "elementos de nivel avanzado para lograr informes con una visualización de datos más completa."),
        "modulos": [
            ("1", "Relaciones entre tablas", [
                "combinar consultas", "anexar consultas",
                "ejercicios prácticos para diferenciar combinar y anexar consultas",
                "columnas personalizadas en power query",
            ]),
            ("2", "Fórmulas DAX para medidas y columnas calculadas", [
                "lenguaje de programación dax", "diferencias y similitudes entre dax y power query",
                "recomendaciones para su uso", "aplicación práctica de columnas y medidas calculadas",
            ]),
            ("3", "Visualizaciones avanzadas", [
                "similitudes visuales entre columnas y medidas calculadas",
                "sección de visualizaciones (compilar visual, formato visual y analytics)",
                "visualizaciones personalizadas avanzadas",
                "análisis de pareto y mapa de georreferencia",
            ]),
        ],
    },

    1238041924: {  # Power BI Intermedio
        "sobre": ("Con el curso Power BI en nivel intermedio, es posible obtener conocimientos más avanzados "
            "para la creación de informes por medio del uso de este servicio. Al finalizar la ruta de "
            "aprendizaje propuesta, se espera que los participantes logren aplicar las herramientas de "
            "modelamiento y visualización de datos de mayor complejidad, lo cual garantiza una presentación "
            "de la información más completa que en un nivel básico."),
        "aprenderas": ("Herramientas para una correcta carga de base de datos y para su transformación, "
            "depuración y posterior modelamiento. También conocerás elementos de nivel intermedio para una "
            "adecuada visualización de datos y creación de informes."),
        "modulos": [
            ("1", "Carga de datos", [
                "obtener base de datos", "tipos de fuentes de datos", "edición de datos",
            ]),
            ("2", "Transformar datos", [
                "editor de power query", "tipos de datos", "reemplazar valores",
                "dividir y extraer datos", "dinamización de columnas",
            ]),
            ("3", "Formato de texto", [
                "modelamiento y visualización de datos", "tablas y matrices en los informes",
                "tipos de gráficos y tarjetas", "relacionar tablas",
            ]),
        ],
    },
}
