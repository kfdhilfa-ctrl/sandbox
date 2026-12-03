def create_character(name, strength, intelligence, charisma):
    if not isinstance(name, str):
        return 'The character name should be a string'
    if name=='': #making sure name is provided
        return 'The character should have a name' 
    if len(name)>10:
        return 'The character name is too long'
    if ' ' in name:
        return 'The character name should not contain spaces'
    if not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int): #making sure that all character stat are integers
        return 'All stats should be integers'
    if strength<1 or intelligence<1 or charisma<1:
        return 'All stats should be no less than 1'
    if strength>4 or intelligence>4 or charisma>4:
        return 'All stats should be no more than 4'
    if intelligence+strength+charisma!=7:
        return 'The character should start with 7 points'
    #Using 10 minus the stat-value to ensure each stat bar contains exactly 10 circles
    return f"""{name}\nSTR {'●' * strength}{'○' * (10-strength)}\nINT {'●' * intelligence}{'○' * (10-intelligence)}\nCHA {'●' * charisma}{'○' * (10-charisma)}"""


print(create_character("ren", 3,3,1))
