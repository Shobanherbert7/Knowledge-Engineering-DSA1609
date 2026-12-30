knowledge = {
    "Dog": {
        "is_a": "Animal",
        "has": "Four legs"
    },
    "Animal": {
        "is_a": "Living Thing"
    }
}

print(knowledge["Dog"]["is_a"])
print(knowledge["Dog"]["has"])
