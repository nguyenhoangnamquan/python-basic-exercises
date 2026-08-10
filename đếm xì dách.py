def blackjack_hand_greater_than(hand_1, hand_2):
    def dem_tong_so_la(hand):
        hand_new=[]
        for cards in hand:
            if cards in ["J", "Q", "K"]:
                cards=10
                hand_new.append(cards)
            elif cards=="A":
                if sum(hand_new)<=10 and len(hand)<=2:
                    cards=11
                    hand_new.append(cards)
                else:
                    cards=1
                    hand_new.append(cards)
            else:
                card=int(cards)
                hand_new.append(card)
        return sum(hand_new)
    if (dem_tong_so_la(hand_1)>dem_tong_so_la(hand_2) and dem_tong_so_la(hand_1)<=21) or (dem_tong_so_la(hand_1)<=21 and dem_tong_so_la(hand_2)>=21):
        return True
    else:
        return False
print(blackjack_hand_greater_than(['J', 'A', 'A', '2'], ['9', '6', 'K', 'A', '5', 'J']))