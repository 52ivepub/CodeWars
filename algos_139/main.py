
url = ''


fight = "z"
# ), "Let's fight again!"


def alphabet_war(fight):
    left_side = dict(enumerate("sbpw", start=1))
    right_side = dict(enumerate("zdqm", start=1))
    right_side = {x: y for y, x in right_side.items()}
    left_side = {x: y for y, x in left_side.items()}
    right_score, left_score = 0, 0
    for i in fight:
        if i in right_side:
            right_score += right_side[i]
        elif i in left_side:
            left_score += left_side[i]
        else:
            continue
    if right_score > left_score:
        return "Right side wins!"
    elif left_score > right_score:
        return "Left side wins!"
    else:
        return "Let's fight again!"


print(alphabet_war(fight))

print("zdqm".find("q"))