# Contenido de la web oficial de Clínica Antü (clinicaantu.com).
# Reglas: nunca la cifra de un tratamiento; solo el valor de la evaluación.
# Dental: solo evaluación presencial. Online solo lipopapada, rino, lifting e hilos.

SITIO = "https://www.clinicaantu.com"
RESERVA = "https://panel-antu.hooku.pro/reserva"
WHATSAPP = "56920957570"
TELEFONO = "+56 9 2095 7570"
CORREO = "info@clinicaantu.com"
DIRECCION = "Los Conquistadores 2251, oficina 21, Providencia, Santiago"
COMO_LLEGAR = "Cerca del metro Los Leones. No tenemos estacionamiento propio: se estaciona en la calle, a menos de una cuadra."
HORARIO = [("Lunes a viernes", "9:30 a 19:30"), ("Sábado", "9:30 a 14:00"), ("Domingo", "Cerrado")]
SEREMI = "Resolución Sanitaria SEREMI RM N.º 005014 del 21-04-2021"
INSTAGRAM = "https://www.instagram.com/clinicaantu/"

EVAL_ESTETICA = "Evaluación presencial $30.000, o $20.000 si la pagas al agendar con el link. Evaluación online por videollamada: $10.000."
EVAL_PRESENCIAL = "Evaluación presencial $30.000, o $20.000 si la pagas al agendar con el link."

CATEGORIAS = [
    {
        "slug": "armonizacion-orofacial",
        "nombre": "Estética facial",
        "nombre_largo": "Armonización orofacial y estética facial",
        "titulo_seo": "Estética facial en Providencia | Clínica Antü",
        "descripcion": "Lipopapada, rinomodelación definitiva, lifting con hilos, botox y bioestimuladores con la Dra. Carla Labbé en Providencia. Agenda tu evaluación.",
        "h1": "Estética facial con la Dra. Carla Labbé",
        "intro": "Tratamientos para el rostro hechos por la misma doctora que te evalúa. En tu evaluación revisa tu caso, te dice qué haría y qué no, y te da el valor exacto antes de decidir.",
        "foto": "doctora-3",
    },
    {
        "slug": "odontologia",
        "nombre": "Odontología",
        "nombre_largo": "Odontología estética y general",
        "titulo_seo": "Dentista en Providencia: implantes y diseño de sonrisa | Clínica Antü",
        "descripcion": "Implantes dentales, diseño de sonrisa, ortodoncia invisible, limpiezas y urgencias dentales en Providencia. Agenda tu evaluación presencial.",
        "h1": "Odontología en Providencia, sin apuro",
        "intro": "Evaluaciones de 30 minutos y tratamientos desde una hora. Nos tomamos el tiempo de explicarte tu caso y tus opciones antes de empezar.",
        "foto": "trat-implantes-dentales",
    },
    {
        "slug": "bienestar-corporal",
        "nombre": "Bienestar corporal",
        "nombre_largo": "Bienestar corporal y facial",
        "titulo_seo": "Depilación láser y tratamientos corporales en Providencia | Clínica Antü",
        "descripcion": "Depilación láser, reducción corporal, drenaje linfático y limpieza facial profunda con kinesióloga en Providencia.",
        "h1": "Bienestar corporal con kinesióloga",
        "intro": "Tratamientos de mantención para el cuerpo y la piel, hechos por kinesióloga en las mismas salas certificadas de la clínica.",
        "foto": "doctora-1",
    },
]

# landing: clave en paginas.json (landings estilo Start Lab ya escritas).
# t: id del tratamiento en la ficha de la clínica (no el slug del embudo) para panel-antu.hooku.pro/reserva?t=...
# online: si se ofrece evaluación online.
# canal: "reserva" (evaluación con la doctora) o "whatsapp" (corporal).
TRATAMIENTOS = [
    # ---------------- Estética facial ----------------
    {
        "slug": "lipopapada", "cat": "armonizacion-orofacial", "t": "lipopapada", "online": True,
        "nombre": "Lipopapada", "landing": "lipo-de-papada", "foto": "09", "frame": 3,
        "resumen": "Saca la grasa bajo el mentón y marca tu mandíbula, con anestesia local.",
        "casos": True,
    },
    {
        "slug": "rinomodelacion-definitiva", "cat": "armonizacion-orofacial", "t": "rinodefinitiva", "online": True,
        "nombre": "Rinomodelación definitiva con hilos", "landing": "rinomodelacion-definitiva", "foto": "10", "frame": 3,
        "resumen": "Dorso más recto y punta más fina con hilos quirúrgicos, sin quirófano.",
    },
    {
        "slug": "lifting-7-hilos", "cat": "armonizacion-orofacial", "t": "lifting", "online": True,
        "nombre": "Lifting fácil de 7 hilos", "landing": "lifting-facil-7-hilos", "foto": "07", "frame": 3,
        "resumen": "Levanta sien, pómulo y cuello con hilos quirúrgicos, sin cortar piel.",
    },
    {
        "slug": "rinomodelacion-acido-hialuronico", "cat": "armonizacion-orofacial", "t": "rinomodelacion", "online": True,
        "nombre": "Rinomodelación con ácido hialurónico", "foto": "10", "frame": 9,
        "resumen": "Corrige una joroba leve o una punta caída al instante, sin cirugía.",
        "h1": "Rinomodelación con ácido hialurónico: el cambio se ve al salir",
        "lead": "Un relleno de ácido hialurónico corrige la forma de tu nariz en una sesión. Es la opción para probar por primera vez o para una joroba leve.",
        "para": ["Es tu primera vez y quieres probar un cambio.", "Tienes una joroba leve o la punta caída.", "Buscas un resultado inmediato, sin reposo."],
        "no_para": ["Quieres achicar el tamaño de tu nariz.", "Buscas un resultado que dure varios años: ahí conviene la rinomodelación definitiva con hilos."],
        "datos": [("1 sesión", "el cambio se ve al salir"), ("1 a 1,5 años", "de duración aproximada"), ("Sin reposo", "vuelves a tus actividades")],
        "faq": [
            ("¿Duele?", "Se usa anestesia en crema y el ácido hialurónico trae anestesia. La mayoría siente solo presión."),
            ("¿Cuál es la diferencia con la rinomodelación definitiva?", "El ácido da volumen y dura alrededor de un año. Los hilos quirúrgicos además afinan la punta y duran de 3 a 5 años. En la evaluación la doctora te dice cuál te sirve."),
            ("¿Cuánto cuesta?", "El valor depende de tu nariz y de cuánto producto necesitas. Te lo damos exacto en la evaluación."),
        ],
    },
    {
        "slug": "hilos-tensores", "cat": "armonizacion-orofacial", "t": "hilos_traccion", "online": True,
        "nombre": "Hilos tensores reabsorbibles", "foto": "07", "frame": 9,
        "resumen": "Tensan la piel en flacidez leve, como paso intermedio antes del lifting.",
        "h1": "Hilos tensores: tensa la piel sin cirugía",
        "lead": "Hilos que se reabsorben solos y, mientras lo hacen, tensan la piel y estimulan colágeno. Sirven para una flacidez leve.",
        "para": ["Notas la piel algo suelta en mejillas o mandíbula.", "Quieres algo intermedio, sin cirugía.", "Buscas un efecto natural."],
        "no_para": ["Tienes flacidez marcada: ahí conviene el lifting de 7 hilos o la cirugía."],
        "datos": [("~10 meses", "de duración aproximada"), ("Mínima", "recuperación"), ("Local", "anestesia")],
        "faq": [
            ("¿En qué se diferencian del lifting de 7 hilos?", "Los hilos tensores se reabsorben. El lifting usa hilos quirúrgicos que no se reabsorben y levantan más."),
            ("¿Se notan?", "No. Van bajo la piel y el resultado es natural."),
            ("¿Cuánto cuesta?", "Depende de la zona y de cuántos hilos necesitas. Te damos el valor exacto en la evaluación."),
        ],
    },
    {
        "slug": "botox", "cat": "armonizacion-orofacial", "t": "botox", "online": False,
        "nombre": "Botox (toxina botulínica)", "foto": "08", "frame": 3,
        "resumen": "Suaviza las arrugas de frente, entrecejo y patas de gallo.",
        "h1": "Botox: suaviza las arrugas de expresión",
        "lead": "La toxina botulínica relaja los músculos que marcan las arrugas de la frente, el entrecejo y alrededor de los ojos. También trata el exceso de sudor en las axilas.",
        "para": ["Te molestan las arrugas de frente, entrecejo o patas de gallo.", "Quieres verte descansada sin perder expresión.", "Sudas en exceso en las axilas (hiperhidrosis)."],
        "no_para": ["Estás embarazada o dando lactancia."],
        "datos": [("~4 meses", "de duración aproximada"), ("Inmediata", "recuperación"), ("Retoque", "incluido en el control")],
        "faq": [
            ("¿Cuándo se ve el resultado?", "Empieza a notarse en 3 a 5 días y se completa a las dos semanas."),
            ("¿Voy a quedar sin expresión?", "No. La doctora dosifica para que te veas descansada y natural."),
            ("¿Cuánto cuesta?", "Depende de las zonas. Te damos el valor exacto en la evaluación."),
        ],
    },
    {
        "slug": "labios-y-armonizacion-facial", "cat": "armonizacion-orofacial", "t": "labios_armonizacion", "online": False,
        "nombre": "Labios y armonización con ácido hialurónico", "foto": "05", "frame": 3,
        "resumen": "Volumen y forma natural en labios, pómulos, mentón y mandíbula.",
        "h1": "Labios y armonización facial con ácido hialurónico",
        "lead": "El ácido hialurónico devuelve volumen y define labios, pómulos, mentón o mandíbula. La idea es que te veas tú, con mejor proporción.",
        "para": ["Quieres más volumen o mejor forma en tus labios.", "Buscas definir mandíbula, mentón o pómulos.", "Prefieres un cambio natural."],
        "no_para": ["Estás embarazada o dando lactancia."],
        "datos": [("1 a 1,5 años", "de duración aproximada"), ("Inmediata", "recuperación, con leve inflamación"), ("1 sesión", "para ver el cambio")],
        "faq": [
            ("¿Se ve natural?", "Sí. La doctora trabaja con las proporciones de tu cara, no con una talla única."),
            ("¿Duele?", "El producto trae anestesia y se aplica crema anestésica antes."),
            ("¿Cuánto cuesta?", "Depende de las zonas y la cantidad de producto. Te damos el valor exacto en la evaluación."),
        ],
    },
    {
        "slug": "bioestimuladores-de-colageno", "cat": "armonizacion-orofacial", "t": "bioestimulacion", "online": False,
        "nombre": "Bioestimuladores de colágeno", "foto": "06", "frame": 3,
        "resumen": "Mejoran la calidad de la piel y la flacidez inicial: Sculptra, Ultracol, skinbooster.",
        "h1": "Bioestimuladores: tu piel produce su propio colágeno",
        "lead": "Sculptra, Ultracol, skinbooster y exosomas estimulan colágeno y mejoran la firmeza, la luminosidad y las manchas de la piel.",
        "para": ["Tu piel se ve opaca o cansada.", "Notas una flacidez inicial.", "Quieres mejorar manchas o textura."],
        "no_para": ["Estás embarazada o dando lactancia."],
        "datos": [("Protocolo", "de sesiones según tu piel"), ("Mínima", "recuperación"), ("Gradual", "el resultado mejora con las semanas")],
        "faq": [
            ("¿Cuántas sesiones necesito?", "Depende de tu piel y del producto. La doctora arma el protocolo en tu evaluación."),
            ("¿Cuándo se ve el resultado?", "Es gradual: la piel mejora en las semanas siguientes, a medida que produce colágeno."),
            ("¿Cuánto cuesta?", "Depende del protocolo. Te damos el valor exacto en la evaluación."),
        ],
    },
    # ---------------- Odontología ----------------
    {
        "slug": "implantes-dentales", "cat": "odontologia", "t": "implantes", "online": False,
        "nombre": "Implantes dentales", "landing": "implantes-dentales", "foto": "11", "frame": 3,
        "resumen": "Una raíz de titanio que sostiene tu diente nuevo, planificada en digital.",
    },
    {
        "slug": "diseno-de-sonrisa", "cat": "odontologia", "t": "diseno_sonrisa", "online": False,
        "nombre": "Diseño de sonrisa y carillas", "foto": "02", "frame": 3,
        "resumen": "Carillas de resina que mejoran la forma y el color de tus dientes.",
        "h1": "Diseño de sonrisa con carillas de resina",
        "lead": "Láminas de resina que corrigen forma, tamaño, color y espacios de tus dientes. Se diseñan contigo para que la sonrisa se vea tuya.",
        "para": ["No te gusta el color o la forma de tus dientes.", "Tienes dientes pequeños, gastados o con espacios.", "Quieres un cambio sin desgastar de más."],
        "no_para": ["Tienes encías enfermas o caries activas: primero se tratan.", "Aprietas los dientes de noche y no usas placa."],
        "datos": [("15 a 20 años", "de duración con buen cuidado"), ("Sin reposo", "vuelves a tus actividades"), ("~1 hora", "por diente")],
        "faq": [
            ("¿Se desgastan mis dientes?", "La resina permite un desgaste mínimo o nulo. Lo vemos en tu evaluación."),
            ("¿Cuántas carillas necesito?", "Depende de cuántos dientes se ven al sonreír. La doctora lo define contigo."),
            ("¿Cuánto cuesta?", "Depende de la cantidad de dientes. Te damos el valor exacto en la evaluación."),
        ],
    },
    {
        "slug": "cierre-de-troneras-y-diastemas", "cat": "odontologia", "t": "troneras", "online": False,
        "nombre": "Cierre de troneras y diastemas", "foto": "01", "frame": 3,
        "resumen": "Cierra los espacios negros o separaciones entre dientes con resina.",
        "h1": "Cierre de troneras y diastemas",
        "lead": "Los triángulos negros entre dientes y las separaciones se cierran con resina, en pocas horas y sin reposo.",
        "para": ["Te molestan los espacios negros entre los dientes.", "Tienes separaciones pequeñas o medianas.", "Terminaste ortodoncia y quedaron espacios."],
        "no_para": ["Hay problemas complejos de encía: se evalúan primero."],
        "datos": [("Años", "de duración con buen cuidado"), ("Sin reposo", "vuelves a tus actividades"), ("1 sesión", "en la mayoría de los casos")],
        "faq": [
            ("¿Duele?", "No. La resina se adhiere al diente sin anestesia en la mayoría de los casos."),
            ("¿Se nota la resina?", "No. Se elige el color de tu diente."),
            ("¿Cuánto cuesta?", "Depende del tamaño y cantidad de espacios. Te damos el valor exacto en la evaluación."),
        ],
    },
    {
        "slug": "ortodoncia-invisible", "cat": "odontologia", "t": "alineadores", "online": False,
        "nombre": "Ortodoncia invisible", "foto": "04", "frame": 3,
        "resumen": "Alineadores transparentes que ordenan tus dientes sin brackets.",
        "h1": "Ortodoncia invisible con alineadores",
        "lead": "Alineadores transparentes que ordenan tus dientes de a poco. Te los sacas para comer y lavarte los dientes, y casi no se notan.",
        "para": ["Tus dientes están chuecos o apiñados.", "No quieres brackets a la vista.", "Prefieres algo cómodo para tu día a día."],
        "no_para": ["Se define en la evaluación de ortodoncia, según tu mordida."],
        "datos": [("Plan", "con duración clara desde el inicio"), ("Mensual", "control con ortodoncista"), ("Removible", "para comer y lavarte")],
        "faq": [
            ("¿Cuánto dura el tratamiento?", "Depende de tu caso y lo sabes desde el inicio, con tu plan digital."),
            ("¿Quién me atiende?", "Una ortodoncista de la clínica, con controles mensuales."),
            ("¿Cuánto cuesta?", "Depende de tu plan. Te damos el valor exacto y las formas de pago en la evaluación."),
        ],
    },
    {
        "slug": "rehabilitacion-oral", "cat": "odontologia", "t": "odontologia_general", "online": False,
        "nombre": "Coronas, prótesis y rehabilitación", "foto": "03", "frame": 9,
        "resumen": "Coronas, carillas de porcelana y prótesis para recuperar función y estética.",
        "h1": "Rehabilitación oral: coronas, carillas y prótesis",
        "lead": "Cuando un diente está muy dañado o falta, lo recuperamos con coronas, carillas de porcelana o prótesis, según lo que necesites.",
        "para": ["Tienes dientes muy desgastados, fracturados o con grandes tapaduras.", "Usas una prótesis que te incomoda.", "Quieres recuperar cómo masticas y cómo sonríes."],
        "no_para": ["Hay infecciones sin tratar: primero se resuelven."],
        "datos": [("Plan", "por etapas, claro desde el inicio"), ("Presencial", "con radiografías en la clínica"), ("Controles", "incluidos en tu plan")],
        "faq": [
            ("¿Corona o implante?", "Si el diente tiene raíz sana, suele bastar una corona. Si falta, se evalúa un implante."),
            ("¿Cuánto cuesta?", "Depende de tu plan. Te damos el valor exacto en la evaluación."),
        ],
    },
    {
        "slug": "limpieza-y-periodoncia", "cat": "odontologia", "t": "odontologia_general", "online": False,
        "nombre": "Limpieza dental y periodoncia", "foto": "02", "frame": 9,
        "resumen": "Limpieza, destartraje y cuidado de encías para no perder dientes.",
        "h1": "Limpieza dental y cuidado de encías",
        "lead": "La limpieza profesional y el control de encías evitan caries, mal aliento y la pérdida de dientes. Lo ideal es cada 6 meses.",
        "para": ["Hace más de 6 meses que no te haces una limpieza.", "Te sangran las encías al lavarte.", "Vas a empezar un tratamiento estético."],
        "no_para": ["—"],
        "datos": [("Cada 6 meses", "recomendado"), ("Sin reposo", "vuelves a tus actividades"), ("Presencial", "en box certificado")],
        "faq": [
            ("¿Duele la limpieza?", "Puede haber algo de sensibilidad si hay sarro acumulado. Se usa anestesia cuando hace falta."),
            ("¿Cuánto cuesta?", "Depende de lo que encontremos en la revisión. Te damos el valor exacto en la evaluación."),
        ],
    },
    {
        "slug": "extraccion-de-muelas-del-juicio", "cat": "odontologia", "t": "odontologia_general", "online": False,
        "nombre": "Extracción de muelas del juicio", "foto": "11", "frame": 9,
        "resumen": "Cirugía de terceros molares y extracción de dientes fracturados.",
        "h1": "Extracción de muelas del juicio",
        "lead": "Sacamos terceros molares y dientes fracturados con anestesia local, después de revisar la radiografía y planificar la cirugía.",
        "para": ["Te duele o se te inflama la zona de la muela del juicio.", "Tu dentista te recomendó sacarla.", "Tienes un diente fracturado que no se puede salvar."],
        "no_para": ["—"],
        "datos": [("Local", "anestesia"), ("Radiografía", "antes de operar"), ("Control", "incluido")],
        "faq": [
            ("¿Cuánto reposo necesito?", "Depende de la cirugía. Normalmente 2 a 3 días con cuidados en casa."),
            ("¿Cuánto cuesta?", "Depende de la posición de la muela. Te damos el valor exacto en la evaluación."),
        ],
    },
    {
        "slug": "urgencias-dentales", "cat": "odontologia", "t": "odontologia_general", "online": False,
        "nombre": "Urgencias dentales", "foto": "11", "frame": 6,
        "resumen": "Dolor, infecciones y dientes rotos: atención el mismo día según agenda.",
        "h1": "Urgencias dentales en Providencia",
        "lead": "Si tienes dolor, una infección o se te rompió un diente, agenda tu hora. Primero aliviamos el dolor y después vemos cómo resolverlo.",
        "para": ["Tienes dolor de muela o una infección.", "Se te rompió un diente o una tapadura.", "Se te inflamó la cara o la encía."],
        "no_para": ["Tienes fiebre alta o la hinchazón te impide respirar o tragar: ve a un servicio de urgencia."],
        "datos": [("Mismo día", "según disponibilidad"), ("Presencial", "con radiografía en la clínica"), ("Plan", "para resolver la causa")],
        "faq": [
            ("¿Me atienden hoy?", "Depende de la agenda del día. Reserva y elige la primera hora disponible."),
            ("¿Hacen tratamiento de conducto?", "Sí, tratamos infecciones con técnicas modernas para salvar el diente."),
        ],
    },
    # ---------------- Bienestar corporal ----------------
    {
        "slug": "depilacion-laser", "cat": "bienestar-corporal", "canal": "whatsapp",
        "nombre": "Depilación láser Trilaser", "foto": None,
        "resumen": "Depilación definitiva para hombres y mujeres, por zonas.",
        "h1": "Depilación láser definitiva",
        "lead": "Depilación con Trilaser por sesiones, para cualquier tipo de piel y sin distinción de género. La hace nuestra kinesióloga.",
        "para": ["Quieres dejar de depilarte con cera o máquina.", "Tienes vellos encarnados.", "Buscas un resultado duradero."],
        "no_para": ["Estás embarazada.", "Tienes la piel recién bronceada: se espera unas semanas."],
        "datos": [("Por sesiones", "según zona"), ("Sin reposo", "vuelves a tus actividades"), ("Kinesióloga", "a cargo")],
        "faq": [("¿Cuántas sesiones necesito?", "Depende de la zona y tu vello. Te lo decimos por WhatsApp o en tu primera sesión.")],
    },
    {
        "slug": "reduccion-corporal", "cat": "bienestar-corporal", "canal": "whatsapp",
        "nombre": "Reducción corporal HIFEM", "foto": None,
        "resumen": "Reducir talla o marcar músculo con HIFEM y láser 6D.",
        "h1": "Reducción corporal con HIFEM y láser 6D",
        "lead": "Para reducir talla o marcar músculo, combinamos HIFEM y láser rojo 6D en un plan de sesiones.",
        "para": ["Quieres reducir medidas en abdomen, piernas o brazos.", "Buscas marcar músculo.", "Ya haces ejercicio y quieres un empujón."],
        "no_para": ["Estás embarazada o tienes marcapasos."],
        "datos": [("Plan", "de sesiones"), ("Sin reposo", "vuelves a tus actividades"), ("Kinesióloga", "a cargo")],
        "faq": [("¿Cuántas sesiones son?", "Depende de tu objetivo. Lo vemos contigo antes de empezar.")],
    },
    {
        "slug": "drenaje-linfatico", "cat": "bienestar-corporal", "canal": "whatsapp",
        "nombre": "Drenaje linfático", "foto": None,
        "resumen": "Desinflama y acompaña la recuperación después de un procedimiento.",
        "h1": "Drenaje linfático manual",
        "lead": "Masaje que ayuda a desinflamar y a que la piel se adapte después de procedimientos como la lipopapada.",
        "para": ["Te hiciste un procedimiento y te indicaron drenajes.", "Sientes retención de líquido.", "Quieres desinflamar."],
        "no_para": ["Tienes una infección activa o trombosis."],
        "datos": [("1 hora", "por sesión"), ("Sin reposo", "vuelves a tus actividades"), ("Kinesióloga", "a cargo")],
        "faq": [("¿Cuántas sesiones necesito?", "Depende de para qué lo necesitas. Si viene de un procedimiento, la doctora te lo indica.")],
    },
    {
        "slug": "limpieza-facial-profunda", "cat": "bienestar-corporal", "canal": "whatsapp",
        "nombre": "Limpieza facial profunda", "foto": None,
        "resumen": "Saca impurezas y exceso de grasa para una piel limpia y luminosa.",
        "h1": "Limpieza facial profunda",
        "lead": "Elimina impurezas, células muertas y exceso de grasa. Tu piel queda limpia, suave y lista para otros tratamientos.",
        "para": ["Tienes puntos negros o poros tapados.", "Tu piel se ve opaca.", "Quieres preparar la piel para otro tratamiento."],
        "no_para": ["Tienes acné inflamado activo: primero se evalúa."],
        "datos": [("1 sesión", "con resultado visible"), ("Sin reposo", "vuelves a tus actividades"), ("Kinesióloga", "a cargo")],
        "faq": [("¿Cada cuánto conviene hacerla?", "Una vez al mes o cada dos meses, según tu piel.")],
    },
]

FAQ_GENERAL = [
    ("¿Cuánto cuesta la evaluación?", "La evaluación presencial cuesta $30.000, o $20.000 si la pagas al agendar con el link. La evaluación online por videollamada cuesta $10.000 y existe solo para lipopapada, rinomodelación, lifting e hilos."),
    ("¿Por qué no publican el precio de los tratamientos?", "Porque depende de tu caso. En la evaluación la doctora revisa qué necesitas y te da el valor exacto, sin sorpresas."),
    ("¿Qué incluye la evaluación?", "Diagnóstico con la doctora, tu plan a medida, el valor exacto de tu caso y las formas de pago. Si no eres candidata, te lo decimos."),
    ("¿Los tratamientos dentales tienen evaluación online?", "No. Lo dental se evalúa solo en la clínica, porque necesitamos revisar tu boca y, a veces, tomar radiografías."),
    ("¿Atienden FONASA e ISAPRE?", "Sí, recibimos pacientes FONASA e ISAPRE. No hay descuento por convenio."),
    ("¿Qué formas de pago aceptan?", "Débito, crédito y cuotas. Te explicamos las opciones en tu evaluación."),
    ("¿Hay estacionamiento?", "No tenemos estacionamiento propio. Se estaciona en la calle, a menos de una cuadra."),
    ("¿Puedo ir acompañada?", "Sí. Tenemos sala de espera para quien te acompañe."),
    ("¿Cuál es el horario?", "Lunes a viernes de 9:30 a 19:30 y sábado de 9:30 a 14:00."),
]

DOCTORA = {
    "nombre": "Dra. Carla Labbé",
    "rol": "Cirujana dentista y directora técnica de Clínica Antü",
    "texto": [
        "Cirujana dentista de la Universidad del Desarrollo, titulada con distinción en 2014.",
        "Diplomados en ortodoncia preventiva e interceptiva (U. Mayor), oclusión clínica (UNAB) y laminados cerámicos, con formación en biomecánica en la Universidad de Chile.",
        "Formada en armonización orofacial y rejuvenecimiento facial. Evalúa, trata y controla a cada paciente ella misma.",
    ],
}

# Testimonios ya publicados en la web actual de la clínica (clinicaantu.com, Wix).
TESTIMONIOS = [
    ("Caroline L.", "Excelente clínica, destaca la calidad de sus profesionales, las instalaciones y los servicios de primera. La mejor experiencia en la atención, seguiré atendiéndome con ellos."),
    ("Jorge Amaya", "Excelente atención, con calidad asistencial de primera, acorde con las instalaciones de primera como ninguna clínica del país. Muchas gracias, pronto volveré a mis controles."),
]

EQUIPO = [
    ("Dra. Carla Labbé", "Directora técnica · Estética facial y odontología", "Te evalúa, te trata y te controla. Cirujana dentista UDP, titulada con distinción, con diplomados en ortodoncia, oclusión y laminados, y formación en armonización orofacial."),
    ("Ortodoncista", "Ortodoncia invisible", "Lleva tu plan de alineadores con controles mensuales."),
    ("Kinesióloga", "Bienestar corporal", "Depilación láser, drenajes, reducción corporal y limpiezas faciales."),
]

# ---------------------------------------------------------------- cookies
# Lista real de lo que guarda o carga la web. Quien agregue un script de terceros debe sumarlo aquí
# (y cargarlo con data-consentimiento, ver sitio.js) para que la Política de cookies diga la verdad.
# (nombre, quién, tipo, para qué, cuánto dura)
COOKIES = [
    ("antu_consentimiento", "Clínica Antü", "Necesaria (almacenamiento local del navegador)",
     "Recuerda si aceptaste o rechazaste las cookies de analítica y de publicidad.", "Hasta que la borres o cambies tu elección."),
    ("antu_utm", "Clínica Antü", "Necesaria (almacenamiento de la pestaña)",
     "Si llegaste desde un anuncio, guarda de qué anuncio vienes para pasarlo a la página de reserva.", "Se borra al cerrar la pestaña."),
]
# Servicios de terceros que se cargan sin dejar cookies.
TERCEROS_SIN_COOKIES = [
    ("Google Fonts", "Google", "Carga la letra de la web. Google recibe la dirección IP de tu conexión para enviarla. No deja cookies."),
]
