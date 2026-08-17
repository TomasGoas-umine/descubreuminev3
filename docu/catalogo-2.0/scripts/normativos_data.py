"""Sobre el curso / qué aprenderás / contenido del curso for every course in
"cursos normativos", transcribed verbatim from the original one-pager fichas in
catalogo 2026/Cursos normativos/. Keyed by codigo (matches cursos.json)."""

NORMATIVOS = {
    1238066146: None,  # Ley Karin para líderes — already in data.py (KARIN_SOBRE etc.)

    1238044804: {  # Conciliación entre trabajo y vida personal
        "sobre": ("Con el curso de conciliación de trabajo y vida personal adquirirás las herramientas "
            "y consejos necesarios para equilibrar ambas facetas y promover una mejora de la gestión "
            "personal en tu propia organización. Ya sea si estás trabajando desde tu casa o necesitas "
            "mejorar el grado de bienestar entre los colaboradores de tu empresa, este curso te entregará "
            "herramientas, sugerencias y políticas que contribuyan a la felicidad organizacional y el "
            "bienestar de ti y cada uno de los colaboradores."),
        "aprenderas": ("Reflexionarás en torno a la complejidad de conciliar el trabajo y la vida personal, "
            "los desafíos para mantener estas dos facetas en equilibrio y las dificultades de lograrlo "
            "dentro de una sociedad de rendimiento cada vez más demandante. Conocerás herramientas y "
            "sugerencias prácticas para que desarrolles esta conciliación dentro de tu espacio laboral, "
            "además de políticas y medidas desde la directiva organizacional para implementar, desde la "
            "legalidad vigente, promoviendo la felicidad organizacional."),
        "modulos": [
            ("1", "Conciliación entre trabajo y familia", [
                "consejos para llevar una vida equilibrada",
                "sugerencias prácticas para compatibilizar vida personal y trabajo",
                "cómo compatibilizar teletrabajo y vida personal",
            ]),
            ("2", "Herramientas para la conciliación", [
                "estrategias para lograr la conciliación entre trabajo y vida personal",
                "tomando las riendas de las situaciones",
                "cómo mantener una actitud sana dentro de la organización",
                "autocoaching",
            ]),
            ("3", "El rol de las organizaciones y los equipos directivos", [
                "hacia la felicidad organizacional",
                "beneficios organizacionales",
                "un liderazgo para los buenos tiempos",
                "la importancia del salario emocional y de motivar a los colaboradores",
            ]),
            ("4", "Legislación y perspectiva de género en la conciliación", [
                "marco normativo en chile",
                "la doble presencia",
                "elaboración de un plan de conciliación",
            ]),
        ],
    },

    1238077244: {  # Prevención de riesgos laborales
        "sobre": ("Este curso entrega herramientas clave para identificar, prevenir y actuar frente a "
            "riesgos laborales, fortaleciendo una cultura de seguridad y autocuidado en el entorno de "
            "trabajo. A través de contenidos prácticos, actualizados conforme al Decreto Supremo N.º 44 "
            "y la Ley 16.744, se abordan accidentes del trabajo, enfermedades profesionales, protocolos "
            "ante emergencias y prevención de riesgos ergonómicos, físicos y psicosociales."),
        "aprenderas": ("Aprenderás a identificar y prevenir riesgos laborales, actuar correctamente ante "
            "emergencias, reconocer accidentes y enfermedades profesionales según la normativa vigente, "
            "aplicar técnicas de autocuidado y ergonomía, y utilizar elementos de protección personal."),
        "modulos": [
            ("1", "Salud y seguridad organizacional", [
                "definición de accidente del trabajo, de trayecto y enfermedad profesional",
                "cobertura y exclusiones según el decreto supremo n.º 44",
                "procedimientos ante accidentes laborales",
                "obligaciones legales de la empresa y derechos de los trabajadores",
                "prestaciones médicas, económicas y asesorías preventivas",
                "el autocuidado como responsabilidad individual",
            ]),
            ("2", "Qué hacer en caso de emergencias", [
                "tipos de emergencias: naturales, sociales y técnicas",
                "obligaciones del empleador ante riesgos graves e inminentes",
                "medidas de preparación y planificación ante emergencias",
                "protocolos de actuación en caso de incendio",
                "acciones de evacuación y primeros auxilios",
                "cómo actuar frente a robos o asaltos en el lugar de trabajo",
            ]),
            ("3", "Técnicas de prevención de riesgos", [
                "riesgos ergonómicos, físicos y psicosociales",
                "elaboración de matriz de riesgos y mapa de peligros",
                "postura adecuada y distribución del espacio",
                "procedimiento seguro para levantar y transportar cargas",
                "elementos de protección personal y límites legales de carga",
                "clases de fuego, tipos de extintores y amago de incendio",
            ]),
        ],
    },

    1238031731: {  # Protección para Trabajadores de la Salud (Norma 28)
        "sobre": ("Este curso permite abordar correctamente situaciones de agresión en el contexto de "
            "una atención de salud, de acuerdo a lo estipulado en la Norma General Administrativa 28. "
            "Presenta indicaciones para el personal sanitario sobre cómo prevenir integralmente estos "
            "hechos y protocolos de actuación para responder de manera adecuada en caso de que ocurran."),
        "aprenderas": ("Conocerás las indicaciones de la Norma General Administrativa 28 respecto a los "
            "factores de riesgo, protocolos y medidas de prevención de agresiones hacia el personal de "
            "atención en establecimientos de salud."),
        "modulos": [
            ("1", "Factores de riesgo", [
                "factores de riesgo socio-ambientales",
                "evaluación de riesgos de agresiones",
                "cuestionario suseso/istas 21",
                "periodicidad de las evaluaciones",
                "clasificación de riesgo y tipo de agresiones (físicas y psicológicas)",
            ]),
            ("2", "Prevención de agresiones", [
                "medidas de prevención de agresiones",
                "trabajo con la comunidad y mejoramiento interno",
                "población objetivo de las medidas de prevención",
                "medidas de seguridad pasivas y activas",
            ]),
            ("3", "Protocolos frente a agresiones", [
                "medidas de prevención de agresiones",
                "trabajo con la comunidad y mejoramiento interno",
                "población objetivo de las medidas de prevención de agresiones",
                "medidas de seguridad pasivas y activas",
            ]),
        ],
    },

    1238052580: {  # Prevención de riesgos en Retail
        "sobre": ("Un curso diseñado especialmente para trabajadores del retail, que brinda las "
            "habilidades necesarias para mantener un entorno laboral seguro y saludable. Explora la ley "
            "16.744 y aborda salud y seguridad ocupacional, junto con medidas preventivas clave, además "
            "de cómo reaccionar en situaciones de emergencia, desde incendios hasta sismos y robos."),
        "aprenderas": ("Aprenderás a aplicar medidas preventivas según la ley 16.744 en retail, abarcando "
            "salud y seguridad laboral. Identificarás los procedimientos para emergencias como incendios, "
            "sismos y situaciones de robo, y dominarás técnicas de prevención de riesgos, incluyendo "
            "identificación de peligros, uso de extintores, manejo de carga y ergonomía."),
        "modulos": [
            ("1", "Salud y seguridad organizacional", [
                "conociendo la ley 16.744",
                "concepto legal de salud y seguridad ocupacional",
                "acciones preventivas para evitar accidentes y enfermedades laborales",
            ]),
            ("2", "Qué hacer en caso de emergencias", [
                "zonas de seguridad y vías de evacuación",
                "cómo actuar en caso de incendios, sismos, robos, asaltos y accidentes comunes del rubro",
            ]),
            ("3", "Prevención de riesgos en el día a día", [
                "identificación de peligros",
                "manipulación de extintores",
                "manejo manual de carga",
                "técnicas ergonómicas",
            ]),
        ],
    },

    1238033067: {  # Manejo de Extintores
        "sobre": ("Este curso entrega los conocimientos fundamentales sobre la normativa legal vigente en "
            "cuanto al manejo y uso de extintores. Se espera que cada participante pueda reconocer las "
            "características de los extintores presentes en su puesto de trabajo y manipularlos de manera "
            "adecuada, contemplando las medidas de seguridad y protección dispuestas ante incidentes."),
        "aprenderas": ("Conocerás la normativa vigente para el uso correcto de extintores, los tipos de "
            "incendio y de agentes extintores, además de la rotulación, mantenimiento y medidas de "
            "protección en el manejo de extintores portátiles."),
        "modulos": [
            ("1", "Características del fuego", [
                "propiedades del fuego",
                "clasificación de los incendios y triángulo de fuego",
                "formas de apagar un foco de incendio",
                "tipos de fuego según la normativa vigente",
            ]),
            ("2", "Generalidades de los extintores", [
                "tipos de agentes extintores: water mist system",
                "características, uso y tipos del polvo químico seco (pqs)",
                "características del dióxido de carbono y las espumas",
                "criterios de ubicación, señalización, rotulación y mantenimiento de extintores",
            ]),
            ("3", "Extintores en el trabajo", [
                "medidas de prevención y protección contra incendios de acuerdo a la normativa",
                "medidas para una adecuada manipulación y uso de extintores",
            ]),
        ],
    },

    1238058608: {  # Regulación y legislación laboral
        "sobre": ("Un curso integral sobre legislación laboral chilena, diseñado especialmente para "
            "profesionales y líderes empresariales. A través de contenido actualizado, entrega "
            "conocimientos fundamentales sobre contratación, protección al trabajador, jornada laboral y "
            "liquidación de sueldo e indemnizaciones, con herramientas efectivas y aplicables para asegurar "
            "el cumplimiento legal, mejorar la gestión de RR.HH., y promover un entorno laboral justo y "
            "productivo."),
        "aprenderas": ("Adquirirás conocimientos esenciales sobre la legislación laboral chilena, desde la "
            "contratación hasta la gestión de indemnizaciones. Aprenderás sobre la Ley de Subcontratación, "
            "la Ley Karin contra el acoso laboral y los cambios de la Ley de las 40 horas. Profundizarás en "
            "la seguridad en el trabajo, igualdad de trato, protección a la maternidad, y cómo implementar "
            "medidas de prevención contra riesgos laborales, además de licencias médicas, fueros laborales "
            "y el seguro de cesantía."),
        "modulos": [
            ("1", "Generalidades de la contratación", [
                "aspectos básicos de la contratación", "clasificación y tipos de contrato",
                "transformación del tipo de contrato",
                "formalidades y documentación en la contratación", "requisitos documentales",
                "condiciones del contrato de trabajo",
                "nacionalidad de los trabajadores y contratos especiales",
                "ley de subcontratación (n° 20.123)",
                "normativa legal y responsabilidad solidaria/subsidiaria",
                "derecho de información, retención y certificación de cumplimiento",
            ]),
            ("2", "Protección a los trabajadores", [
                "normativas básicas de protección laboral",
                "especificidades en la protección de la maternidad",
                "seguros y prevención en el trabajo",
                "seguro de accidentes del trabajo y enfermedades profesionales",
                "prevención de acoso sexual y otros riesgos laborales",
                "ley karin contra el acoso laboral",
                "protocolo de prevención del acoso laboral y sexual",
                "procedimientos para denuncias y manejo de casos",
                "derechos y beneficios laborales",
                "fuero laboral, subsidio y seguro de cesantía",
                "licencias médicas y sus implicancias",
            ]),
            ("3", "La jornada de trabajo", [
                "tipos de jornada laboral y descansos", "distribución y jornada parcial",
                "requisitos y registros de control", "ley de las 40 horas (ley 21.561)",
                "reducción progresiva de la jornada laboral",
                "implementación y ajustes en la organización del trabajo",
                "tipos de feriados laborales y cálculos", "obligaciones y prohibiciones laborales",
                "permisos legales y convencionales", "teletrabajo y trabajo a distancia",
            ]),
            ("4", "Liquidación de sueldo e indemnizaciones", [
                "aspectos legales de las remuneraciones", "protección a las remuneraciones",
                "componentes de la remuneración y cálculo de sueldos",
                "formalidades de desvinculación", "causales legales de desvinculación",
                "análisis de despidos indirectos y formalidades", "detalles de las indemnizaciones",
                "tipos de indemnización y topes", "aspectos legales y cálculos",
            ]),
        ],
    },

    1238054590: {  # Prevención del delito
        "sobre": ("Un curso que permite comprender a fondo los modelos de prevención del delito, "
            "cumpliendo con el marco legal vigente en Chile. Aborda la importancia de un gobierno "
            "corporativo sólido, las normativas de cumplimiento, las sanciones, la responsabilidad "
            "corporativa y las conductas anticompetitivas, brindando las herramientas necesarias para "
            "asegurar un entorno corporativo ético y legal."),
        "aprenderas": ("Aprenderás a aplicar procedimientos de gestión de modelos de prevención del delito "
            "según la normativa legal chilena, la relevancia de un sólido gobierno corporativo y cómo "
            "implementar un modelo de prevención eficaz. Explorarás las leyes relacionadas con el "
            "cumplimiento y las sanciones, y a distinguir conductas anticompetitivas y cómo detectar "
            "incumplimientos en tu entorno corporativo."),
        "modulos": [
            ("1", "Conociendo la legislación vigente", [
                "relevancia de la prevención del delito y leyes asociadas",
                "compliance",
                "responsabilidad corporativa, sanciones, multas y responsables",
            ]),
            ("2", "Delitos y conductas anticompetitivas", [
                "cambios legislativos introducidos por la ley n° 21.595",
                "lavado de activos, financiamiento del terrorismo, cohecho, receptación",
                "negociación incompatible, corrupción, apropiación indebida",
                "contaminación de las aguas, procesamiento de productos marinos vedados, sobreexplotación de recursos hídricos",
                "nuevos delitos medioambientales: depósito o liberación de sustancias, contaminantes y extracción no autorizada de recursos hídricos en zonas de sequía",
            ]),
            ("3", "Modelos de prevención del delito", [
                "gobierno corporativo, políticas y procedimientos",
                "responsabilidad, encargados y protocolos de prevención",
                "gestión de riesgo y estrategia de compliance corporativo",
            ]),
        ],
    },

    1238054583: {  # Inclusión laboral de personas con discapacidad
        "sobre": ("Esta ruta de aprendizaje dota de herramientas esenciales para liderar el cambio hacia "
            "la inclusión laboral. Desde los fundamentos legales hasta estrategias de adaptación en el "
            "lugar de trabajo, permite descubrir cómo derribar barreras y promover un entorno donde todas "
            "las personas, independientemente de sus capacidades, puedan prosperar."),
        "aprenderas": ("Conocerás los fundamentos de la inclusión laboral, desde conceptos básicos y "
            "marcos legales hasta estrategias para crear un entorno laboral verdaderamente inclusivo: "
            "adaptación, comunicación inclusiva y gestión inclusiva, junto con el diseño de políticas de "
            "inclusión."),
        "modulos": [
            ("1", "Fundamentos de la inclusión laboral", [
                "inclusión laboral y marco legal",
                "conceptos básicos de inclusión laboral y diversidad",
                "sensibilización sobre diferentes discapacidades, mitos y realidades",
                "barreras y desafíos en el entorno laboral",
                "identificación de barreras físicas, comunicativas y sociales",
                "consecuencias de la exclusión en el lugar de trabajo",
            ]),
            ("2", "Adaptaciones y comunicación inclusiva", [
                "estrategias de adaptación en el lugar de trabajo y ajustes razonables",
                "comunicación inclusiva y lenguaje respetuoso y no discriminatorio",
                "accesibilidad digital y tecnológica",
                "prácticas para garantizar la accesibilidad",
                "creación de contenido digital inclusivo",
            ]),
            ("3", "Estrategias para una gestión inclusiva", [
                "estrategias para la inclusión laboral",
                "creación de equipos multidisciplinarios",
                "integración de personas con discapacidad en equipos de trabajo",
                "identificación de buenas prácticas y beneficios de la inclusión",
                "planificación, implementación y evaluación de acciones inclusivas",
            ]),
        ],
    },

    1238086452: {  # Ley Karin para colaboradores
        "sobre": ("Este curso ayuda a comprender de forma clara y práctica qué establece la Ley Karin y "
            "cómo aplicarla en tu entorno laboral. A través de testimonios reales, ejemplos cotidianos y "
            "recursos interactivos, enseña a reconocer cuándo una situación cruza el límite del respeto, "
            "cómo actuar frente al acoso o la violencia, y qué hacer para prevenirlos. Más que conocer una "
            "ley, descubrirás cómo construir un ambiente laboral donde todas las personas se sientan "
            "seguras, escuchadas y tratadas con dignidad."),
        "aprenderas": ("Podrás reconocer los fundamentos de la Ley 21.643 y sus definiciones clave, "
            "distinguir situaciones de acoso laboral, sexual y violencia en el trabajo, y aplicar "
            "estrategias de actuación y denuncia según los procedimientos establecidos. Analizarás el "
            "funcionamiento de los protocolos internos y externos, y propondrás acciones preventivas que "
            "fortalezcan una cultura de convivencia laboral respetuosa y libre de acoso."),
        "modulos": [
            ("1", "Lo que dice la ley", [
                "fundamentos de la ley 21.643 (ley karin)",
                "definiciones de acoso laboral, acoso sexual y violencia laboral",
                "derechos de las personas trabajadoras y deberes del empleador",
            ]),
            ("2", "Distinguir lo que sí es y lo que no es", [
                "diferencias entre acoso, conflicto laboral y conductas incívicas",
                "señales de alerta tempranas y consecuencias del acoso",
                "casos prácticos de identificación",
            ]),
            ("3", "¿Qué hago si me pasa o lo presencio?", [
                "acciones inmediatas como afectado/a o testigo",
                "canales y mecanismos de denuncia internos y externos",
                "derechos de protección: confidencialidad y seguridad",
            ]),
            ("4", "El protocolo en acción", [
                "cómo funcionan los protocolos de prevención y denuncia",
                "rol del empleador y del trabajador en cada etapa",
                "ejemplos de investigaciones y medidas correctivas",
            ]),
            ("5", "Construyendo una cultura libre de acoso", [
                "rol individual y colectivo en la prevención",
                "estrategias de convivencia laboral respetuosa",
                "compromisos personales y plan de acción para el equipo",
            ]),
        ],
    },
}
