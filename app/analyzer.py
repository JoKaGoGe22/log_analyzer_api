from collections import Counter

def analyze_logs(log_text: str) -> dict:
    """
    Analiza un texto de logs y devuelve estadísticas de INFO, WARNING, ERROR
    y los errores más frecuentes.
    """
    lines = log_text.splitlines()
    
    # Contadores para cada tipo
    info_count = 0
    warning_count = 0
    error_count = 0
    error_lines = []

    for line in lines:
        if "INFO" in line:
            info_count += 1
        elif "WARNING" in line:
            warning_count += 1
        elif "ERROR" in line:
            error_count += 1
            error_lines.append(line)

    # Contar errores más frecuentes
    top_errors = Counter(error_lines).most_common(5)  # top 5 errores
    top_errors_dict = {err: count for err, count in top_errors}

    return {
        "total_lines": len(lines),
        "info_count": info_count,
        "warning_count": warning_count,
        "error_count": error_count,
        "top_errors": top_errors_dict
    }
