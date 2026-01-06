import random
import MyConfig
from collections import deque
import uno_engine

def init_deck(suits, ranks, u_card, n_deck):
    deck = []
    for i in range(0, n_deck):
        for s in suits:
            for r in ranks:
                deck.append([s, r])
        for u in u_card:
            deck.append(u)
    return deck

def init_game_deck():
    MyConfig.SUITS = ['R', 'G', 'B', 'Y']
    MyConfig.RANKS = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'R', 'S', '+2', '+4']
    MyConfig.U_CARD = [['U', 'N'], ['U', '+2'], ['U', '+4']]
    MyConfig.qty_deck_used = 4
    MyConfig.qty_p_deck = 7
    MyConfig.INIT_DECK = init_deck(MyConfig.SUITS, MyConfig.RANKS, MyConfig.U_CARD, MyConfig.qty_deck_used)

def init_game_state():
    MyConfig.stop_count = 0
    MyConfig.reverse_count = 0
    MyConfig.plus_count = 0
    MyConfig.win_list = []

def draw_one_card(player, table_deck):
    card = table_deck.popleft()
    print(f"{player} draw card : {card}")
    MyConfig.p_prop[player].append(card)
    
init_game_deck()

print("==================== UNO ====================")
# print("1. Start Game")
# print("2. Option")
# menu = 0
# while True:
#     menu = input("choose menu : ")
#     if menu.isdigit():
#         menu = int(menu)
#         break

while True:
    jlm_player = input("input jlm player : ")
    if jlm_player.isdigit():
        break
init_p_name = "Player-"
p_list = []
for i in range(0, int(jlm_player)):
    p_list.append(f"{init_p_name}{(i + 1)}")
print("List PLayer : ", p_list)

# ==================== shuffle DECK CARD ====================
MyConfig.TABLE_DECK = deque(MyConfig.INIT_DECK.copy())
random.shuffle(MyConfig.TABLE_DECK)

print(f"Prev table deck : {len(MyConfig.TABLE_DECK)}")
print(MyConfig.TABLE_DECK)
# ==================== INIT PROPERTIES PLAYER ====================
for p in p_list:
    MyConfig.p_prop[p] = []

for i in range(0, MyConfig.qty_p_deck):
    for p in p_list:
        MyConfig.p_prop[p].append(MyConfig.TABLE_DECK.popleft())

for p in p_list:
    print(f"List Card {p}:")
    print(MyConfig.p_prop[p])

# ==================== SHOW DECK AFTER CARD DEALING ====================
print(f"current table deck : {len(MyConfig.TABLE_DECK)}")
print(MyConfig.TABLE_DECK)

# ==================== SHUFFLE PLAYER TURN ====================
MyConfig.p_turn_list = p_list.copy()
random.shuffle(MyConfig.p_turn_list)
print("List Turn")
print(MyConfig.p_turn_list)

# ==================== Re-shuffle if first CARD ON TABLE is special ====================
while MyConfig.TABLE_DECK[0][0] == "U" or MyConfig.TABLE_DECK[0][1] == "R" or MyConfig.TABLE_DECK[0][1] == "S" or MyConfig.TABLE_DECK[0][1] == "+2" or MyConfig.TABLE_DECK[0][1] == "+4":
    random.shuffle(MyConfig.TABLE_DECK)

# ==================== INIT CARD ON TABLE ====================
MyConfig.CARD_ON_TABLE = [MyConfig.TABLE_DECK.popleft()]
print("CURRENT CARD ON TABLE : ", MyConfig.CARD_ON_TABLE)

print("==================== Game Start ====================")
init_game_state()

while len(MyConfig.p_turn_list) > 1:
    if MyConfig.is_reverse:
        uno_engine.reverse_turn()
    else:
        uno_engine.normal_turn()

print("==================== Game ENDED ====================\n")
print("==================== Game Result ====================")
print("winner list:")
for i in range (0,len(MyConfig.win_list)):
    print(f"{i+1}. {MyConfig.win_list[i]}")
print(f"{MyConfig.p_turn_list} Cooked to crisp")
print("==================== Game Result ====================")