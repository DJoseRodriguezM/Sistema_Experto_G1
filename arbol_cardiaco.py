def obtener_estructura_arbol():
    """
    Define la estructura completa del árbol de decisión para diagnóstico cardíaco.
    Retorna un diccionario con la jerarquía de conocimiento.
    """
    return {
        "raiz": "Diagnóstico de Enfermedades Cardíacas",
        "niveles": [
            {
                "id": "definicion",
                "nombre": "Definición de Enfermedades Cardíacas",
                "preguntas": [
                    {
                        "pregunta": "¿Qué son las enfermedades cardíacas?",
                        "respuesta": "Son un conjunto de trastornos que afectan al corazón y los vasos sanguíneos, incluidos problemas estructurales, arritmias, y enfermedades de las arterias coronarias."
                    }
                ]
            },
            {
                "id": "tipos",
                "nombre": "Tipos de Enfermedades Cardíacas",
                "preguntas": [
                    {
                        "pregunta": "¿Cuáles son los principales tipos de enfermedades cardíacas?",
                        "respuesta": "Enfermedad coronaria, insuficiencia cardíaca, arritmias, cardiopatías congénitas, miocardiopatías, enfermedades valvulares y enfermedad pericárdica."
                    },
                    {
                        "pregunta": "¿En qué se diferencia la angina del infarto?",
                        "respuesta": "La angina es dolor torácico por falta temporal de oxígeno en el corazón, mientras que el infarto es daño permanente al músculo cardíaco por bloqueo completo de flujo sanguíneo."
                    }
                ]
            },
            {
                "id": "factores_riesgo",
                "nombre": "Factores de Riesgo",
                "preguntas": [
                    {
                        "pregunta": "¿Cuáles son los factores de riesgo para enfermedades cardíacas?",
                        "respuesta": "Hipertensión arterial, colesterol elevado, diabetes, obesidad, tabaquismo, sedentarismo, edad avanzada, antecedentes familiares, estrés crónico y mala alimentación."
                    },
                    {
                        "pregunta": "¿Cómo afecta el colesterol al corazón?",
                        "respuesta": "El colesterol LDL elevado forma placas en las arterias coronarias, estrechándolas y reduciendo el flujo sanguíneo al corazón, aumentando el riesgo de angina e infarto."
                    }
                ]
            },
            {
                "id": "sintomas",
                "nombre": "Síntomas de Enfermedades Cardíacas",
                "preguntas": [
                    {
                        "pregunta": "¿Cuáles son los síntomas comunes de problemas cardíacos?",
                        "respuesta": "Dolor o presión en el pecho, dificultad para respirar, fatiga inusual, mareos, palpitaciones, hinchazón en piernas/tobillos y síncope (desmayo)."
                    },
                    {
                        "pregunta": "¿Los síntomas de un ataque cardíaco son diferentes en mujeres?",
                        "respuesta": "Sí, las mujeres pueden experimentar fatiga inusual, indigestión, ansiedad, dolor en la mandíbula/espalda y no siempre el típico dolor en el pecho que es más común en hombres."
                    }
                ]
            },
            {
                "id": "pruebas_diagnosticas",
                "nombre": "Pruebas Diagnósticas",
                "preguntas": [
                    {
                        "pregunta": "¿Qué pruebas se utilizan para diagnosticar enfermedades cardíacas?",
                        "respuesta": "ECG, ecocardiograma, prueba de esfuerzo, monitoreo Holter, angiografía coronaria, análisis de sangre (troponina, BNP), TAC cardíaco y resonancia magnética."
                    },
                    {
                        "pregunta": "¿Qué información proporciona un electrocardiograma?",
                        "respuesta": "Registra la actividad eléctrica del corazón, detectando arritmias, daño por infartos previos, hipertrofia ventricular, isquemia y otros problemas de conducción eléctrica."
                    },
                    {
                        "pregunta": "¿Qué valores indican un posible problema cardíaco?",
                        "respuesta": "Troponina elevada (>0.04 ng/mL), BNP elevado (>100 pg/mL), colesterol LDL alto (>130 mg/dL), presión arterial elevada (>140/90 mmHg) y frecuencia cardíaca anormal (<60 o >100 lpm en reposo)."
                    }
                ]
            },
            {
                "id": "diagnostico_temprano",
                "nombre": "Importancia del Diagnóstico Temprano",
                "preguntas": [
                    {
                        "pregunta": "¿Por qué es importante un diagnóstico temprano de problemas cardíacos?",
                        "respuesta": "Previene daño permanente al corazón, reduce el riesgo de complicaciones graves como insuficiencia cardíaca, mejora la eficacia del tratamiento y aumenta la supervivencia."
                    },
                    {
                        "pregunta": "¿Qué complicaciones pueden surgir si las enfermedades cardíacas no se diagnostican y tratan a tiempo?",
                        "respuesta": "Insuficiencia cardíaca, arritmias graves, infarto de miocardio, accidente cerebrovascular, muerte súbita cardíaca y deterioro de la calidad de vida."
                    }
                ]
            },
            {
                "id": "prevencion_control",
                "nombre": "Prevención y Control",
                "preguntas": [
                    {
                        "pregunta": "¿Cómo se pueden prevenir las enfermedades cardíacas?",
                        "respuesta": "Dieta equilibrada baja en grasas saturadas y sodio, ejercicio regular, no fumar, limitar el alcohol, controlar el estrés, mantener peso saludable y chequeos médicos regulares."
                    },
                    {
                        "pregunta": "¿Qué medidas pueden ayudar a controlar una enfermedad cardíaca ya diagnosticada?",
                        "respuesta": "Adherencia a la medicación prescrita, modificaciones del estilo de vida, rehabilitación cardíaca, monitoreo regular de presión arterial y lípidos, y seguimiento médico constante."
                    }
                ]
            },
            {
                "id": "tratamientos",
                "nombre": "Tratamientos",
                "preguntas": [
                    {
                        "pregunta": "¿Qué tratamientos existen para las enfermedades cardíacas?",
                        "respuesta": "Medicamentos (antihipertensivos, anticoagulantes, estatinas), procedimientos (angioplastia, stents), cirugías (bypass coronario, reemplazo valvular), dispositivos (marcapasos) y cambios en el estilo de vida."
                    },
                    {
                        "pregunta": "¿Cuándo es necesaria una intervención quirúrgica para problemas cardíacos?",
                        "respuesta": "Cuando hay bloqueos severos en arterias coronarias que no responden a medicamentos, válvulas cardíacas gravemente dañadas, aneurismas que amenazan con romperse o defectos cardíacos congénitos significativos."
                    },
                    {
                        "pregunta": "¿Es necesario que todos los pacientes con enfermedades cardíacas usen medicamentos de por vida?",
                        "respuesta": "No en todos los casos. Depende del tipo y gravedad de la enfermedad. Algunas condiciones pueden ser controladas con cambios en el estilo de vida, mientras que otras requieren medicación continua."
                    }
                ]
            }
        ]
    }