from django.shortcuts import render

def lista_platos(request):
    platos = [
        {"nombre": "Ceviche Clásico", "categoria": "Entrada", "precio": 28.00},
        {"nombre": "Papa a la Huancaína", "categoria": "Entrada", "precio": 14.50},
        {"nombre": "Lomo Saltado", "categoria": "Plato de Fondo", "precio": 35.00},
        {"nombre": "Arroz Chaufa de Pollo", "categoria": "Plato de Fondo", "precio": 18.00},
        {"nombre": "Causa Rellena", "categoria": "Entrada", "precio": 16.00},
        {"nombre": "Ají de Gallina", "categoria": "Plato de Fondo", "precio": 24.50},
    ]
    return render(request, "restaurante/lista_platos.html", {
        "titulo": "Carta del Restaurante",
        "platos": platos,
    })