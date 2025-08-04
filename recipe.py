class Recipe:
    def __init__(self, id, name, author, description, ingredientList, preperationInstructions, cooking_time, categories):
        self.id = id
        self.name = name
        self.author = author
        self.description = description
        self.ingredient_List = ingredientList
        self.preperationInstructions = preperationInstructions
        self.cooking_time = cooking_time
        self.categories = categories



    def __str__(self):
        return f"Recipe no.{self.id} {self.name} by {self.author} in the {self.categories} category."

    def __repr__(self):
        return self.__str__()