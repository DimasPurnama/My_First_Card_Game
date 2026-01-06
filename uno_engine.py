import MyConfig
from MyConfig import plus_count


def draw_one_card(player, table_deck):
    card = table_deck.popleft()
    print(f"{player} draw card : {card}")
    MyConfig.p_prop[player].append(card)

def check_throw(tc, p_turn, current_card_on_table):
    is_card_similar = False
    if tc >= len(MyConfig.p_prop[p_turn]) or tc < 0:
        print("you input index is not found")
        is_card_similar = False
    else:
        if MyConfig.plus_count > 0:
            if MyConfig.p_prop[p_turn][tc][1] == "+2" or MyConfig.p_prop[p_turn][tc][1] == "+4":
                is_card_similar = True
            else:
                print(f"You have to throw +2 or +4")
                is_card_similar = False
        elif MyConfig.plus_count == 0:
            if MyConfig.p_prop[p_turn][tc][0] == current_card_on_table[0] or \
                    MyConfig.p_prop[p_turn][tc][0] == "U":
                is_card_similar = True
            else:
                if MyConfig.p_prop[p_turn][tc][1] == current_card_on_table[1]:
                    is_card_similar = True
                else:
                    print(
                        f"Have not similarity between {tc} : {MyConfig.p_prop[p_turn][tc]} and {current_card_on_table}")
                    is_card_similar = False
    return is_card_similar

def game_flow(idx):
    p_turn = MyConfig.p_turn_list[idx]
    is_have_similar = False

    if MyConfig.stop_count > 0:
        print(f"{p_turn} is Skipped")
        MyConfig.stop_count -= 1
        return "continue"

    current_card_on_table = MyConfig.CARD_ON_TABLE[-1]
    print("CURRENT CARD ON TABLE : ", current_card_on_table)

    print(f"{p_turn} turn !")
    print(f"{p_turn} deck list :")
    for i in range(0, len(MyConfig.p_prop[p_turn])):
        print(f"{i}:{MyConfig.p_prop[p_turn][i]}")

    for p_cards in MyConfig.p_prop[p_turn]:
        if MyConfig.plus_count > 0:
            if "+2" in p_cards[1] or "+4" in p_cards[1]:
                is_have_similar = True
                break
            else:
                is_have_similar = False
        elif current_card_on_table[0] == p_cards[0] or current_card_on_table[1] == p_cards[1] or p_cards[0] == "U":
            is_have_similar = True
            break
    if is_have_similar:
        while True:
            dot = input("Draw (d) or Throw (t) : ")
            if "d" in dot.lower() or "t" in dot.lower():
                break
            else:
                print("wrong input")

        if "d" in dot.lower():
            # ==================== Draw 1 Card ====================
            if MyConfig.plus_count > 0:
                for i in range(0, MyConfig.plus_count):
                    draw_one_card(p_turn, MyConfig.TABLE_DECK)
                print(f"{p_turn} draw +{MyConfig.plus_count} card from table deck")
            else:
                draw_one_card(p_turn, MyConfig.TABLE_DECK)
        elif "t" in dot.lower():
            # ==================== Throwing Card ====================
            while True:
                inp = input(f"{p_turn} choose to throw : ")
                if inp == "":
                    print("just try to throw some card you own")
                elif len(inp.split(",")) > len(MyConfig.p_prop[p_turn]):
                    print("you tried to throwing card more than you own")
                elif inp.replace(",", "").replace(" ", "").isdigit():
                    throw = [int(x.strip()) if x.strip() != "" else "" for x in inp.split(",")]
                    throw = [x for x in throw if x != ""]
                    is_all_card_similar = False

                    # ==================== Validate Throwing Card ====================
                    if len(throw) == 1:
                        tc = throw[0]
                        is_all_card_similar = check_throw(tc, p_turn, current_card_on_table)
                    else:
                        for tc in throw:
                            is_all_card_similar = check_throw(tc, p_turn, current_card_on_table)
                            if not is_all_card_similar:
                                break
                    if is_all_card_similar:
                        break
                else:
                    print("wrong input, only use card index and coma (,) to separate it")

            throw = [int(x.strip()) for x in inp.split(",")]
            list_tc = []
            for tc in throw:
                tc_card = MyConfig.p_prop[p_turn][tc].copy()
                list_tc.append(tc_card)
                if tc_card[1] == "R":
                    MyConfig.reverse_count += 1
                elif tc_card[1] == "S":
                    MyConfig.stop_count += 1
                elif tc_card[1] == "+2":
                    MyConfig.plus_count += 2
                elif tc_card[1] == "+4":
                    MyConfig.plus_count += 4

            print("Trowing card", list_tc)
            MyConfig.CARD_ON_TABLE.extend([x for x in list_tc])
            for tc in list_tc:
                MyConfig.p_prop[p_turn].remove(tc)
            if MyConfig.CARD_ON_TABLE[-1][0] == "U":
                while True:
                    change_color = input("Select Color Change (R/G/B/Y) : ")
                    change_color = change_color.upper()
                    if len(change_color) == 1 and (
                            change_color == "R" or change_color == "G" or change_color == "B" or change_color == "Y"):
                        break
                    else:
                        print("please pick available color between (R/G/B/Y)")
                MyConfig.CARD_ON_TABLE[-1][0] = change_color
            print("your current card is ", MyConfig.p_prop[p_turn])

            if MyConfig.reverse_count > 0:
                if len(MyConfig.p_turn_list) > 2:
                    if MyConfig.reverse_count % 2 == 0:
                        MyConfig.reverse_count = 0
                    else:
                        print("\n=== REVERSE ! ===")
                        print(f"player list : {MyConfig.p_turn_list}\n")
                        if MyConfig.is_reverse:
                            MyConfig.is_reverse = False
                            MyConfig.current_turn = MyConfig.p_turn_list[idx + 1]
                        else:
                            MyConfig.is_reverse = True
                            MyConfig.current_turn = MyConfig.p_turn_list[idx - 1]
                        MyConfig.reverse_count = 0
                        return "break"
                else:
                    if MyConfig.reverse_count % 2 == 1:
                        MyConfig.stop_count = 1
                    MyConfig.reverse_count = 0

            # ==================== Remove player from turn list ====================
            if len(MyConfig.p_prop[p_turn]) == 0:
                print(f"{p_turn} win")
                MyConfig.win_list.append(p_turn)
                MyConfig.p_turn_list.remove(p_turn)
                if len(MyConfig.p_turn_list) == 1:
                    return "break"
    else:
        print(f"{p_turn} didn't have similar card on deck")
        if MyConfig.plus_count > 0:
            for i in range(0, MyConfig.plus_count):
                draw_one_card(p_turn, MyConfig.TABLE_DECK)
            print(f"{p_turn} draw +{MyConfig.plus_count} card from table deck")
            print(f"{p_turn} you are cooked!")
            MyConfig.plus_count = 0
        else:
            draw_one_card(p_turn, MyConfig.TABLE_DECK)


def normal_turn():
    turn_idx = 0
    if MyConfig.current_turn is not None:
        turn_idx = MyConfig.p_turn_list.index(MyConfig.current_turn)
    # for p_turn in MyConfig.p_turn_list[:]:
    for idx in range(turn_idx, len(MyConfig.p_turn_list)):
        is_break = game_flow(idx)

        if is_break == "continue":
            continue
        elif is_break == "break":
            break
    if MyConfig.is_reverse:
        reverse_turn()

def reverse_turn():
    turn_idx = 0
    if MyConfig.current_turn is not None:
        turn_idx = MyConfig.p_turn_list.index(MyConfig.current_turn)
    # for p_turn in MyConfig.p_turn_list[:]:
    for idx in range(turn_idx, -1, -1):
        is_break = game_flow(idx)

        if is_break == "continue":
            continue
        elif is_break == "break":
            break
    if not MyConfig.is_reverse:
        normal_turn()