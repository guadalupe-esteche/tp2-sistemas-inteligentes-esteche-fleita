# ================================================================
# SISTEMA EXPERTO: DIAGNÓSTICO PRELIMINAR DE DENGUE
# Trabajo Práctico N°2 — Sistemas Inteligentes 
# Esteche Guadalupe y Fleita Dana
# Paradigma: IA Simbólica — Motor de Inferencia Basado en Reglas
# ================================================================

class BaseConocimiento:
    """Encapsula hechos y reglas del dominio médico."""

    SINTOMAS = [
        ("fiebre_alta",          "¿Tiene fiebre superior a 38.5°C de inicio agudo?"),
        ("cefalea",              "¿Tiene cefalea (dolor de cabeza) intensa?"),
        ("dolor_retroocular",    "¿Tiene dolor detrás de los ojos?"),
        ("mialgia",              "¿Presenta dolor muscular o articular severo?"),
        ("rash",                 "¿Presenta erupción cutánea (manchas en la piel)?"),
        ("nauseas",              "¿Tiene náuseas o vómitos moderados?"),
        ("sangrado",             "¿Presenta sangrado (encías, nariz, petequias)?"),
        ("dolor_abdominal",      "¿Tiene dolor abdominal intenso y continuo?"),
        ("vomitos_persistentes", "¿Los vómitos son frecuentes (>3/hora)?"),
        ("acumulacion_liquidos", "¿Hay signos de líquidos acumulados (ascitis)?"),
        ("letargo",              "¿Presenta confusión, letargo o irritabilidad extrema?"),
        ("shock",                "¿Presenta hipotensión o signos de shock?"),
    ]

    REGLAS = [
        { "id": "R1",
          "condicion": lambda h: h.get("fiebre_alta") and h.get("cefalea")
                              and h.get("dolor_retroocular") and h.get("mialgia"),
          "conclusion": "DENGUE_BASE",
          "descripcion": "Síndrome febril compatible con Dengue (fiebre + tríada)"},
        { "id": "R2",
          "condicion": lambda h: h.get("DENGUE_BASE") and h.get("rash"),
          "conclusion": "DENGUE_CLASICO",
          "descripcion": "Dengue Clásico confirmado (tríada + rash)"},
        { "id": "R3",
          "condicion": lambda h: h.get("DENGUE_BASE") and not h.get("rash")
                              and h.get("nauseas"),
          "conclusion": "POSIBLE_DENGUE",
          "descripcion": "Posible Dengue sin rash: requiere laboratorio"},
        { "id": "R4",
          "condicion": lambda h: h.get("DENGUE_CLASICO") and h.get("dolor_abdominal"),
          "conclusion": "DENGUE_CON_ALARMA",
          "descripcion": "Señal de alarma: dolor abdominal intenso"},
        { "id": "R5",
          "condicion": lambda h: h.get("DENGUE_CLASICO") and h.get("vomitos_persistentes"),
          "conclusion": "DENGUE_CON_ALARMA",
          "descripcion": "Señal de alarma: vómitos persistentes"},
        { "id": "R6",
          "condicion": lambda h: h.get("DENGUE_CLASICO") and h.get("sangrado"),
          "conclusion": "DENGUE_CON_ALARMA",
          "descripcion": "Señal de alarma: manifestación hemorrágica"},
        { "id": "R7",
          "condicion": lambda h: h.get("DENGUE_CLASICO") and h.get("letargo"),
          "conclusion": "DENGUE_CON_ALARMA",
          "descripcion": "Señal de alarma: alteración neurológica"},
        { "id": "R8",
          "condicion": lambda h: h.get("DENGUE_CON_ALARMA") and h.get("shock"),
          "conclusion": "DENGUE_GRAVE",
          "descripcion": "Dengue Grave: alarma + shock circulatorio"},
        { "id": "R9",
          "condicion": lambda h: h.get("DENGUE_CON_ALARMA") and h.get("acumulacion_liquidos"),
          "conclusion": "DENGUE_GRAVE",
          "descripcion": "Dengue Grave: alarma + acumulación de líquidos"},
        { "id": "R10",
          "condicion": lambda h: not h.get("fiebre_alta") or (
              h.get("fiebre_alta") and not h.get("DENGUE_BASE")
          ),
          "conclusion": "NO_DENGUE",
          "descripcion": "Sin fiebre o síntomas insuficientes: patrón no compatible con Dengue"},
    ]


class MotorInferencia:
    """Implementa forward chaining sobre la Base de Conocimiento.

    A diferencia de un motor que detiene la evaluación tras la primera regla
    que deriva una conclusión, este motor dispara *todas* las reglas cuya
    condición se satisface.  Esto permite registrar cada señal de alarma
    individual (R4-R7) y cada criterio de gravedad (R8-R9) en la cadena de
    razonamiento, mejorando la explicabilidad del diagnóstico.

    El control de ciclo se realiza por ID de regla: cada regla se dispara
    como máximo una vez.  El bucle solo se repite cuando se deriva un hecho
    genuinamente nuevo (nueva conclusión), garantizando la terminación.
    """

    def __init__(self, bc):
        self.bc = bc
        self.reglas_disparadas = []

    def inferir(self, hechos):
        self.reglas_disparadas = []
        agenda = dict(hechos)
        ids_disparadas = set()             # Control por ID de regla
        cambio = True
        while cambio:                      # Iterar hasta punto fijo
            cambio = False
            for regla in self.bc.REGLAS:
                if regla["id"] not in ids_disparadas:
                    if regla["condicion"](agenda):
                        hecho_nuevo = not agenda.get(regla["conclusion"])
                        agenda[regla["conclusion"]] = True
                        ids_disparadas.add(regla["id"])
                        self.reglas_disparadas.append(regla)
                        if hecho_nuevo:    # Solo re-iterar si se derivó hecho nuevo
                            cambio = True
        return agenda

    def obtener_diagnostico(self, agenda):
        if agenda.get("DENGUE_GRAVE"):
            return "DENGUE_GRAVE"
        elif agenda.get("DENGUE_CON_ALARMA"):
            return "DENGUE_CON_ALARMA"
        elif agenda.get("DENGUE_CLASICO"):
            return "DENGUE_CLASICO"
        elif agenda.get("POSIBLE_DENGUE") or agenda.get("DENGUE_BASE"):
            return "POSIBLE_DENGUE"
        else:
            return "NO_DENGUE"


class InterfazCLI:
    """Módulo de Transferencia: gestiona E/S con el usuario."""

    RESULTADOS = {
        "DENGUE_GRAVE":      ("🔴 DENGUE GRAVE",         "DERIVACIÓN INMEDIATA A HOSPITAL. Riesgo vital."),
        "DENGUE_CON_ALARMA": ("🟠 DENGUE CON ALARMA",    "Internación urgente. Monitoreo estricto."),
        "DENGUE_CLASICO":    ("🟡 DENGUE CLÁSICO",       "Manejo ambulatorio. Hidratación y reposo."),
        "POSIBLE_DENGUE":    ("🟡 POSIBLE DENGUE",       "Consulta médica. Laboratorio recomendado."),
        "NO_DENGUE":         ("🟢 SIN PATRÓN DE DENGUE", "Consultar otras causas del cuadro febril."),
    }

    def recolectar_hechos(self, sintomas):
        print("\nResponda cada pregunta con 's' (sí) o 'n' (no)\n")
        hechos = {}
        for variable, pregunta in sintomas:
            while True:
                try:
                    resp = input(f"  {pregunta} (s/n): ").strip().lower()
                except (KeyboardInterrupt, EOFError):
                    print("\n\nSesión cancelada por el usuario.")
                    exit(0)
                if resp in ("s", "n"):
                    hechos[variable] = (resp == "s")
                    break
                print("  Entrada inválida. Ingrese 's' o 'n'.")
        return hechos

    def mostrar_resultado(self, diagnostico, reglas_disparadas):
        etiqueta, recomendacion = self.RESULTADOS[diagnostico]
        print("\n" + "="*50)
        print(f"  DIAGNÓSTICO: {etiqueta}")
        print(f"  ACCIÓN:      {recomendacion}")
        print("="*50)
        print("\nCadena de razonamiento (reglas disparadas):")
        for r in reglas_disparadas:
            print(f"  [{r['id']}] {r['descripcion']}")
        print("\n⚠️  Herramienta de apoyo. No reemplaza diagnóstico médico.")


def main():
    print("="*50)
    print("  SISTEMA EXPERTO — DIAGNÓSTICO PRELIMINAR DENGUE")
    print("  Trabajo Práctico N°2 | Sistemas Inteligentes")
    print("  UCP Posadas — Ingeniería en Sistemas")
    print("="*50)

    bc = BaseConocimiento()
    mi = MotorInferencia(bc)
    mt = InterfazCLI()

    while True:
        hechos      = mt.recolectar_hechos(bc.SINTOMAS)
        agenda      = mi.inferir(hechos)
        diagnostico = mi.obtener_diagnostico(agenda)
        mt.mostrar_resultado(diagnostico, mi.reglas_disparadas)

        print()
        try:
            otra = input("¿Evaluar otro paciente? (s/n): ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            otra = "n"
        if otra != "s":
            print("\nSistema cerrado. Hasta luego.\n")
            break


if __name__ == "__main__":
    main()