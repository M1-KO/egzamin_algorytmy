# 1. Napisać operację dodawania elementu na końcu listy jednokierunkowej (bez referencji na koniec listy)

class LinkedList:
    def __init__(this):
        this.first = None
    
    def AddFirst(this, data):
        this.first = {
            'data': data,
            'next': this.first
        }
    
    def RemoveFirst(this):
        oldNode = this.first
        if oldNode is None:
            return None
        this.first = oldNode['next']
        return oldNode['data']
    
    def AddLast(this, data):
        newNode = {
            'data': data,
            'next': None
        }

        if this.first is None:
            this.first = newNode
            return

        current = this.first
        while current['next'] is not None:
            current = current['next']

        current['next'] = newNode


# 2. Napisać operację dodawania klucza do binarnego drzewa poszukiwań

class BST:
    def __init__(this):
        this.root = None

    def add(this, key):
        if this.root is None:
            this.root = this.Node(key, None)
            return True

        current = this.root

        while True:
            if key == current.key:
                return False

            if key < current.key:
                if current.left is None:
                    current.left = this.Node(key, current)
                    return True
                current = current.left

            else:
                if current.right is None:
                    current.right = this.Node(key, current)
                    return True
                current = current.right

    def contains(this, key):
        node = this.root
        while node != None:
            if key == node.key:
                return True
            elif key < node.key:
                node = node.left
            else:
                node = node.right
        return False
        
    class Node:
        def __init__(this, key, parent):
            this.key = key
            this.parent = parent
            this.left = None
            this.right = None


# 3. Napisać funkcję, która dla wprowadzonej tablicy liczb sprawdzi, czy istnieją dwie trójki kolejnych liczb, dających tę samą sumę, i zwróci ich pozycje (indeksy pierwszych liczb danej trójki) dla pierwszej takiej powtórki

def WskażPowtórki(liczby):
    if len(liczby) < 6:
        return (-1, -1)

    sums = {}

    for i in range(len(liczby) - 2):
        s = liczby[i] + liczby[i+1] + liczby[i+2]

        if s in sums:
            return (sums[s], i)

        sums[s] = i

    return (-1, -1)


# 4. Napisać funkcję sprawdzającą poprawność domknięcia bloków, otwieranych i zamykanych różnymi znakami:
    #     cytatu/cudzysłowu przecinkowego - znaki „ ”,
    #     cytatu/cudzysłowu szeryfowego - znaki » «,
    #     nawiasu okrągłego - znaki ( )
    # Po zakończeniu przeglądania napisu należy sprawdzić, czy wszystkie bloki zostały domknięte i jeśli nie, to stwierdzić błąd i poinformować o rodzaju niedomkniętych bloków.
    # Do realizacji zadania należy wykorzystać stos (wystarczy jeden), pomocniczo można też skorzystać ze słownika/słowników.

def SprawdźNawiasy(napis):
    stack = []

    close_to_open = {
        '”': '„',
        '»': '«',
        ')': '('
    }

    open_name = {
        '„': 'cudzysłów przecinkowy („ ”)',
        '«': 'cudzysłów szeryfowy (« »)',
        '(': 'nawias okrągły (( ))'
    }

    open_set = set(open_name.keys())
    close_set = set(close_to_open.keys())

    for i, ch in enumerate(napis):
        if ch in open_set:
            stack.append(ch)

        elif ch in close_set:
            if not stack:
                return (False, f"Błąd na pozycji {i}: '{ch}' bez otwarcia.")

            expected_open = close_to_open[ch]
            top = stack[-1]

            if top != expected_open:
                return (False, f"Błąd na pozycji {i}: '{ch}' domyka {open_name[expected_open]}, "
                               f"ale ostatnio otwarto {open_name[top]}.")

            stack.pop()

    if stack:
        counts = {}
        for op in stack:
            counts[op] = counts.get(op, 0) + 1

        details = ", ".join(f"{open_name[op]} x{counts[op]}" for op in counts)
        return (False, "Błąd: niedomknięte bloki: " + details)

    return (True, "OK: wszystkie bloki są poprawnie domknięte.")
