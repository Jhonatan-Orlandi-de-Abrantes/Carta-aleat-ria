import os, random as r, keyboard as k, time as t

baralho = ['| A ♤| 🂡', '| 2 ♤| 🂢', '| 3 ♤| 🂣', '| 4 ♤| 🂤', '| 5 ♤| 🂥', '| 6 ♤|🂦', '| 7 ♤| 🂧', '| 8 ♤| 🂨', '| 9 ♤| 🂩', '| 10 ♤| 🂪', '| J ♤| 🂫', '| Q ♤| 🂭', '| K ♤| 🂮', '| A ♡| 🂱', '| 2 ♡| 🂲', '| 3 ♡| 🂳', '| 4 ♡| 🂴', '| 5 ♡| 🂵', '| 6 ♡|🂶', '| 7 ♡| 🂷', '| 8 ♡| 🂸', '| 9 ♡| 🂹', '| 10 ♡| 🂺', '| J ♡| 🂻', '| Q ♡| 🂽', '| K ♡| 🂾', '| A ♢| 🃁', '| 2 ♢| 🃂', '| 3 ♢| 🃃', '| 4 ♢| 🃄', '| 5 ♢| 🃅', '| 6 ♢|🃆', '| 7 ♢| 🃇', '| 8 ♢| 🃈', '| 9 ♢| 🃉', '| 10 ♢| 🃊', '| J ♢| 🃋', '| Q ♢| 🃍', '| K ♢| 🃎', '| A ♧| 🃑', '| 2 ♧| 🃒', '| 3 ♧| 🃓', '| 4 ♧| 🃔', '| 5 ♧| 🃕', '| 6 ♧|🃖', '| 7 ♧| 🃗', '| 8 ♧| 🃘', '| 9 ♧| 🃙', '| 10 ♧| 🃚', '| J ♧| 🃛', '| Q ♧| 🃝', '| K ♧| 🃞', '| Joker | 🃟']

print('Bem-vindo!')

def jogar():
    print('Pressione ENTER para jogar uma carta aleatória de baralho!')

    k.wait('enter')
    os.system('cls')

    escolher_carta = r.choice(baralho)

    print(f'''A sua carta é:
{escolher_carta}''')
    print('')

    jogar()

jogar()