from django.core.exceptions import ValidationError

def validar_minimo_palavras(value):
    return value

def validar_tamanho_arquivo(value):
    if value.size > 10 * 1024 * 1024:
        raise ValidationError("O tamanho do arquivo não deve ser maior que 10Mb.")
    return value