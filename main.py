from recipe import Recipe
from category import Category
nature = Category(102,"Nature")
asian = Category(101, "Asian")
pho = Recipe(0o01, "Pho", "Shohei Otani", "A soup dish consisting of broth, rice noodles, herbs, and meat", ["Rice Noodles", "Beef", "Beef Broth"],
              "Cook broth and add noodles along with cooked meat", 40, asian)
milk = Recipe(0o02, "Milk", "Larry Bird", "Liquid food produced by the mammary glands of lactating mammals.", ["Butterfat Globules", "Water-based Fluid"],
              "Dissolve Butterfat Globules into Water-based Fluid", "N/A", nature)

nature.addRecipe(milk)
asian.addRecipe(pho)

print(pho)
print(milk)

print(nature)
print(asian)

nature.printRecipes()
asian.printRecipes()