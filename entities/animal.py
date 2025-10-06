class Animal:
    def __init__(self, name, color):
        self.name = name
        self.color = color
    
    @classmethod
    def get_list(cls):
        animals = [
            cls("Aguila", "blanca"),
            cls("Saltamontes", "amarillo"),
            cls("Zorro", "naranja"),
            cls("Tiburón", "gris"),
            cls("Panda Rojo", "Rojo"),
            cls("Gato", "Negro"),
            cls("Serpiente", "Blanco")
        ]
        return animals

