import pygame
import random
import time
import json
import os

# --- Inicialização do Pygame ---
pygame.init()

# --- Fullscreen ---
WIDTH, HEIGHT = 800, 600  # Tamanho fixo da janela
TELA = pygame.display.set_mode((WIDTH, HEIGHT))  # Janela normal, não full screen
pygame.display.set_caption("Jogo da Forca")

# --- Cores ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# --- Fontes ---
FONT = pygame.font.SysFont("comicsans", 30)
BIG_FONT = pygame.font.SysFont("comicsans", 50)

# --- Banco de palavras com novos temas e mais palavras ---
palavras = {
    "Animais": [
        "cachorro","gato","elefante","girafa","leao","tigre","macaco","papagaio",
        "rinoceronte","hipopotamo","lobo","raposa","cervo","urso","coelho","cavalo",
        "zebra","camelo","jacare","pinguim","aguia","coruja","tubarão","golfinho",
        "baleia","crocodilo","arara","lagarto","formiga","borboleta","abelha"
    ],
    "Frutas": [
        "banana","maçã","laranja","uva","abacaxi","manga","morango","kiwi","cereja",
        "mamão","pêssego","melancia","melão","abacate","ameixa","figo","nectarina",
        "tangerina","coco","caqui","jabuticaba","acerola","pitanga","graviola","framboesa",
        "amora","maracuja","limão","carambola","limao","jaca"
    ],
    "Países": [
        "brasil","argentina","frança","alemanha","canadá","japão","austrália","mexico",
        "italia","espanha","portugal","china","india","egito","marrocos","turquia",
        "inglaterra","grécia","noruega","suecia","dinamarca","irlanda","belgica","holanda",
        "russia","polonia","tailandia","vietnam","coreia","argelia","iraque","ira"
    ],
    "Objetos": [
        "carro","televisão","computador","celular","cadeira","mesa","caneta","livro",
        "geladeira","caderno","sofá","lâmpada","fogão","bicicleta","celular","microfone",
        "cadeado","chave","mochila","copo","prato","faca","garfo","panela","ventilador",
        "quadro","telefone","relógio","camisa","tenis","óculos"
    ],
    "Profissões": [
        "professor","médico","enfermeiro","engenheiro","advogado","arquiteto","cozinheiro",
        "motorista","programador","dentista","piloto","jornalista","bombeiro","atleta",
        "pintor","cantor","ator","diretor","farmacêutico","cientista","eletricista",
        "marceneiro","veterinário","fotógrafo","psicólogo","policial","soldado","garçom",
        "maquiador","designer"
    ],
    "Esportes": [
        "futebol","basquete","volei","tenis","natação","corrida","ciclismo","handebol",
        "beisebol","golfe","boxe","mma","surfe","skate","judô","karatê","esgrima",
        "hóquei","remo","vela","esqui","snowboard","badminton","pingpong","rugby",
        "cricket","luta","halterofilismo","maratona","atletismo"
    ]
}

# --- Arquivo de histórico ---
HISTORICO_FILE = "historico_jogadores.json"

def carregar_historico():
    if os.path.exists(HISTORICO_FILE):
        with open(HISTORICO_FILE, "r") as f:
            return json.load(f)
    return {}

def salvar_historico(historico):
    with open(HISTORICO_FILE, "w") as f:
        json.dump(historico, f, indent=4)

# --- Funções utilitárias ---
def draw_text(text, font, color, x, y, center=True):
    render = font.render(text, True, color)
    rect = render.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(render, rect)

def draw_forca(erros):
    pygame.draw.line(screen, BLACK, (150, 500), (450, 500), 5)
    pygame.draw.line(screen, BLACK, (200, 500), (200, 100), 5)
    pygame.draw.line(screen, BLACK, (200, 100), (350, 100), 5)
    pygame.draw.line(screen, BLACK, (350, 100), (350, 150), 5)
    
    if erros > 0:
        pygame.draw.circle(screen, BLACK, (350, 180), 30, 5)
    if erros > 1:
        pygame.draw.line(screen, BLACK, (350, 210), (350, 350), 5)
    if erros > 2:
        pygame.draw.line(screen, BLACK, (350, 240), (300, 300), 5)
    if erros > 3:
        pygame.draw.line(screen, BLACK, (350, 240), (400, 300), 5)
    if erros > 4:
        pygame.draw.line(screen, BLACK, (350, 350), (300, 420), 5)
    if erros > 5:
        pygame.draw.line(screen, BLACK, (350, 350), (400, 420), 5)

# --- Função principal do jogo com chute completo ---
def jogar_forca(nome, tema, tentativas):
    palavra = random.choice(palavras[tema]).lower()
    letras_descobertas = ["_" for _ in palavra]
    letras_erradas = []
    inicio = time.time()
    
    input_text = ""
    run = True
    
    while run:
        screen.fill(WHITE)
        draw_text(f"Jogador: {nome}", FONT, BLACK, WIDTH-200, 30)
        draw_text(f"Tema: {tema}", FONT, BLACK, WIDTH-200, 70)
        draw_text(f"Erros: {len(letras_erradas)}/{tentativas}", FONT, RED, WIDTH-200, 110)
        
        display_palavra = " ".join(letras_descobertas)
        draw_text(display_palavra, BIG_FONT, BLUE, WIDTH//2, HEIGHT-150)
        
        draw_forca(len(letras_erradas))
        draw_text("Digite letra ou chute a palavra inteira:", FONT, BLACK, WIDTH//2, HEIGHT-100)
        draw_text(input_text, BIG_FONT, BLACK, WIDTH//2, HEIGHT-60)
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    chute = input_text.lower().strip()
                    input_text = ""
                    if chute == palavra:
                        tempo_total = round(time.time()-inicio,2)
                        return {"nome": nome, "tema": tema, "palavra": palavra,
                                "erros": len(letras_erradas), "tempo": tempo_total, "resultado":"Vitória"}
                    elif len(chute) == 1 and chute.isalpha():
                        if chute not in letras_descobertas and chute not in letras_erradas:
                            if chute in palavra:
                                for i, l in enumerate(palavra):
                                    if l == chute:
                                        letras_descobertas[i] = l
                            else:
                                letras_erradas.append(chute)
                    else:
                        letras_erradas.append("X")  # erro se chute errado
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    input_text += event.unicode
        
        if "_" not in letras_descobertas:
            tempo_total = round(time.time()-inicio,2)
            return {"nome": nome, "tema": tema, "palavra": palavra,
                    "erros": len(letras_erradas), "tempo": tempo_total, "resultado":"Vitória"}
        if len(letras_erradas) >= tentativas:
            tempo_total = round(time.time()-inicio,2)
            return {"nome": nome, "tema": tema, "palavra": palavra,
                    "erros": len(letras_erradas), "tempo": tempo_total, "resultado":"Derrota"}

# --- Função menu inicial ---
def menu():
    nome = input("Digite seu nome: ")
    idade = input("Digite sua idade: ")
    print("Temas disponíveis:", ", ".join(palavras.keys()))
    tema = input("Escolha o tema: ")
    while tema not in palavras:
        tema = input("Tema inválido. Escolha novamente: ")
    tentativas = int(input("Número máximo de erros permitidos: "))
    
    resultado = jogar_forca(nome, tema, tentativas)
    
    historico = carregar_historico()
    historico[nome] = historico.get(nome, []) + [resultado]
    salvar_historico(historico)
    
    print(f"Resultado: {resultado['resultado']}!")
    print(f"Palavra correta: {resultado['palavra']}")
    print(f"Erros: {resultado['erros']}")
    print(f"Tempo: {resultado['tempo']}s")

# --- Rodar menu ---
if __name__ == "__main__":
    menu()
