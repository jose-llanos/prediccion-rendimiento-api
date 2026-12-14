def promedio_ponderado(notas: list[float], pesos: list[float]) -> float:
    """Calcula el promedio ponderado de un estudiante (escala 0-5)"""

    if len(notas) != len(pesos):
        raise ValueError("notas y pesos deben tener la misma longitud")
    if abs(sum(pesos) - 1) > 1e-9:
        raise ValueError("La suma de los pesos debe ser igual a 1")
    return round(sum(n * p for n, p in zip(notas, pesos)), 2)

def clasificar_riesgo(promedio: float)-> str:
    """Clasifica el riesgo académico según el promedio (escala 0-5)"""
    if promedio < 3.0:
        return "Alto"
    if promedio < 3.5:
        return "Medio"
    return "Bajo"