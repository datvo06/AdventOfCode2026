# Each line of text represent a barcode.
barcodes = open("day4_input", "r").readlines()
# rgb can reproduce rgbrgbrgbr, lengths are cut off automatically.
# ? can be replaced with any code
# ?rv, minimum would probablly be vr, so 2
# o??v???y: 5, such as ovyvo

# Let's say that the optimal sequence length is l
# For l to be a good sequence length, at each char i, 
# barcode[i % l] has to match seq[i % l]
# If it doesnt match, then seq has to grow, until it can accomodates all
# During this grow, all the existing chars has to be repopulated...
# Maybe there's a better way to do this, but worse case would just be N^3, so should be fine.
def try_fit(l: int, all_pos: list[tuple[str, int]]):
    # O(N)
    seq = ['?'] * l
    for c, i in all_pos:
        if seq[i % len(seq)] == '?':
            seq[i % len(seq)] = c
        elif seq[i % len(seq)] == c:
            continue
        else:
            return seq, False
    return seq, True


ls = []
for barcode in barcodes:
    seq = ['?']
    all_pos = []
    for i, c in enumerate(barcode):
        if c == '?' or c == '\n':
            continue
        else:
            all_pos.append((c, i))
            if seq[i % len(seq)] == '?':
                seq[i % len(seq)] = c
            elif seq[i % len(seq)] == c:
                continue
            else:
                # Grow
                seq, fitted = try_fit(len(seq)+1, all_pos)
                while not fitted:
                    seq, fitted = try_fit(len(seq)+1, all_pos)
    ls.append(len(seq))
print(sum(ls))

bigbarcode = ''.join([bc[:-1] for bc in barcodes])
seq = ['?']
all_pos = []
for i, c in enumerate(bigbarcode):
    if c == '?' or c == '\n':
        continue
    else:
        all_pos.append((c, i))
        if seq[i % len(seq)] == '?':
            seq[i % len(seq)] = c
        elif seq[i % len(seq)] == c:
            continue
        else:
            # Grow
            seq, fitted = try_fit(len(seq)+1, all_pos)
            while not fitted:
                seq, fitted = try_fit(len(seq)+1, all_pos)
print(len(seq))
