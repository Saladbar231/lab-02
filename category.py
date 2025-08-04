class Category:
    def __init__(self, category_id, name):
        self.category_id = category_id
        self.name = name
        self.recipes = []

    def __str__(self):
        return f"Category no. {self.category_id} {self.name}"

    def addRecipe(self, recipe):
        self.recipes.append(recipe)

    def printRecipes(self):
        print(f"Category no. {self.category_id} {self.name} has the following recipes: {self.recipes}")