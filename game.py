import random
def creat_cards():
    cards = []
    kind = ["H","D","T","S"]
    for i in range(1,14):
        for k in kind:
            if i == 11:
                cards.append(["j",k])
            elif i == 12:
                cards.append(["q",k])
            elif i == 13:
                cards.append(["k",k])
            elif i == 1:
                cards.append(["s",k])
            else:
                cards.append([i,k])
        random.shuffle(cards)
    return cards

def cards():
    cards = creat_cards()
    card = cards.pop(0)
    return card


def cal(cards):
    numbers = [i[0] for i in cards]
    total = 0
    if "s" not in numbers:
        for i in numbers:
            if i == "j" or i == "q" or i =="k":
                total += 10
            else:
                total += i
    elif "s" in numbers:
        for i in numbers:
            if i == "j" or i == "q" or i =="k":
                total += 10
            elif i == "s":
                total += 11
            else:
                total += i
        if total > 21:
            total -= 10
    return total
        
            
def show(cards , total):
    print(f"""
          === Blackjack ===
        Your hand: {[i for i in cards]}   Total: {total}
        Draw or stand? [d/s]:  """)

def player_turn():
    player_cards = []
    card = cards()
    player_cards.append(card)
    card = cards()
    player_cards.append(card)
    
    total = cal(player_cards)
    show(player_cards,total)
    user = None
    while user != "s":
        user = input("?\n").lower() 
        if user == "d":
            card = cards()
            player_cards.append(card)
            total = cal(player_cards)
            show(player_cards , total)
            if total == 21:
                break
            elif total > 21:
                break
    return total
            
            
def computer_turn():
    computer_cards = []
    card = cards()
    computer_cards.append(card)
    card = cards()
    computer_cards.append(card)
    total = cal(computer_cards)
    print(f"{total} ------ {[i for i in computer_cards]}")
    
    while total < 18:
        card = cards()
        computer_cards.append(card)
        total = cal(computer_cards) 
        print(f"{total} ------ {[i for i in computer_cards]}")
        if total > 21:
            break
    return total


def game():
    total_pl = player_turn()
    if total_pl > 21:
        print(f"{total_pl} ------ you loss")
        return "losser"
    total_co = computer_turn()
    if total_co > 21:
        print(f"{total_co} ------- the computer loss")
    
    print(f"computer: {total_co} you: {total_pl} ")
    
    
    if total_co > total_pl and total_co <= 21:
        print("the computer win")
    elif total_co < total_pl and total_pl <= 21:
        print("you wine !!")
    elif total_co == total_pl and total_pl <= 21: 
        print("draw !!")
    
game()




    
    
    
                
            
        

        
    
    
    


    