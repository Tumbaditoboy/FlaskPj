class Character:
    def __init__(self, name, country, serie):
        self.name = name
        self.country = country
        self.serie = serie

    @classmethod
    def get_list(cls):
        characters = [
            cls("Ahn Su-ho", "Corea", "Weak Hero Class 1"),
            cls("Hannibal Lecter", "USA", "Hannibal"),
            cls("Wilhelm", "Suecia", "Young Royals"),
            cls("James Wilson", "USA", "Dr House"),
            cls("Wednesday Addams", "USA", "Wednesday"),
            cls("Craig Tucker", "USA", "South Park"),
            cls("Nam Do-san", "Corea", "Start up")

        ]
        return characters