import matplotlib.pyplot as plt 

def generar_grafica(tabla,columnaX,columnaY,titulo):
    colores=[
        "#59352E",
        "#781400",
        "#00FF26",
        "#004A0E",
        "#924D0CEB"

    ]

    agrupacionDatos=tabla.groupby(columnaX).sum()[columnaY]
    plt.figure(figsize=(10,5))
    plt.bar(agrupacionDatos.index,agrupacionDatos.values,color=colores)
    plt.title(titulo)
    plt.show()
