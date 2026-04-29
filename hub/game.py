import pygame
import numpy as np 
import sys, os, csv, time
import datetime
from design_attributes import *


pygame.init()


# setup
fill_colour=Blue
rect=Green*0.5
rect_outline= Yellow
lines= Black
circle_outline= Yellow
p1_colour=Red
p2_colour=Blue
p0_colour=Black
windowsize=(1200,600) 
gamesize=windowsize[0]/3
cell_size=gamesize//7
radius = cell_size//2-5

# Board positioning
topleft=(windowsize[0]/4.5,windowsize[1]-25-gamesize) 
boardsize=(gamesize,gamesize)
Width, Height = windowsize

try:
    p1 = sys.argv[1] 
    p2 = sys.argv[2] 
except IndexError:
    p1 = "Player 1"
    p2 = "Player 2"

display = pygame.display.set_mode((Width, Height))

pygame.display.set_caption(f"Game Arena: {p1} vs {p2}")

# Load background if it's there
if os.path.exists('hub/backgroundgame.jpg'):
    bg_image = pygame.image.load('hub/backgroundgame.jpg')
    bg_image = pygame.transform.scale(bg_image, windowsize)
else:
    bg_image = pygame.Surface((Width, Height))
    bg_image.fill((20, 20, 40))

class BoardGame:
    # initialisation of BoardGame
    def __init__(self, p1, p2, rows, cols, name):
        self.p1=p1
        self.p2=p2 
        self.turn = 1 
        self.board = np.zeros((rows, cols), dtype=int) 
        self.game_name = name
        self.winner = None

    # switch 1 and 2, sum is always 3
    def switch_turn(self): 
        self.turn = 3 - self.turn 
    def won(self, display, *args):
        winner_name = self.p1 if self.turn == 1 else self.p2 
        loser_name = self.p2 if self.turn == 1 else self.p1
        font = pygame.font.SysFont('trebuchet ms', 75, bold=True)
        text = font.render(f"{winner_name} wins!", True, Neonblue)
        text_rect = text.get_rect(center=(windowsize[0]//2, windowsize[1]//2))
        display.blit(text, text_rect)
        pygame.display.update()
        
        # Log match results
        with open('hub/history.csv', 'a') as f:
            f.write(f"{winner_name},{loser_name},{self.game_name},{datetime.date.today()}\n")
        time.sleep(0.5)
        gameendmenu(display,winner_name) #open gameend menu
        return winner_name
    
    # draw game 
    def draw_game(self, display):
        font = pygame.font.SysFont('trebuchet ms', 75, bold=True)
        text = font.render("It's a Draw!", True, Neonblue)
        display.blit(text, text.get_rect(center=(windowsize[0]//2, windowsize[1]//2)))
        pygame.display.update()
        
        # Log draw
        with open('hub/history.csv', 'a') as f:
            f.write(f"Draw,Draw,{self.game_name},{datetime.date.today()}\n")
            
        time.sleep(0.5)
        gameendmenu(display, "Draw")
        return "Draw"
    

def main():
    display.blit(bg_image, (0, 0)) #bg image 
    title = h1.render("GAME ON",True, Yellow) #title
    title_rect = title.get_rect(center=(Width//2, Height//4)) 
    display.blit(title, title_rect)
    
    opts = ["Tic Tac Toe", "Connect Four", "Othello", "Exit"] 
    boxes = []
    spacing = Width // 5
    
    for i, text in enumerate(opts): #print out all the boxes for game options
        center_x = spacing * (i + 1)
        center_y = Height // 2
        box_rect = pygame.Rect(0, 0, 180, 180)
        box_rect.center = (center_x, center_y)
        pygame.draw.rect(display, DarkGray, box_rect, border_radius=20)
        pygame.draw.rect(display, Yellow, box_rect, width=3, border_radius=20)
        boxes.append(box_rect)
        
        # this will split the text into a list of words
        lines = text.split(' ') 
        
        # this will calc total height of all words combined
        total_height = len(lines) * h2.get_height()
        
        # Start drawing from a calculated top position so the block stays centered
        start_y = center_y - (total_height // 2)
        
        for i in range(len(lines)):
            # each word individually
            word_surf = h2.render(lines[i], True, White)
            
            # Position each word below the previous one
            word_y = start_y + (i * h2.get_height()) + (h2.get_height() // 2)
            
            # Center the word horizontally at center_x
            word_rect = word_surf.get_rect(center=(center_x, word_y))
            display.blit(word_surf, word_rect)

    box1_rect, box2_rect, box3_rect, box4_rect = boxes

    pygame.display.update()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if box1_rect.collidepoint(mouse_pos):
                    from games.tictactoe import TicTacToe
                    game = TicTacToe(p1, p2)
                    game.gameloop()
                elif box2_rect.collidepoint(mouse_pos):
                    from games.connect4 import Connect4
                    game = Connect4(p1, p2)
                    game.gameloop()
                elif box3_rect.collidepoint(mouse_pos):
                    from games.othello import Othello
                    game = Othello(p1, p2)
                    game.gameloop()
                elif box4_rect.collidepoint(mouse_pos):
                    running = False
                    pygame.quit()
                    sys.exit()

def gameendmenu(display, winner_name):
    display.blit(bg_image, (0, 0))
    font = pygame.font.SysFont('trebuchet ms', 75, bold=True)
    # Check if it was a draw or a win
    msg = "It's a Draw!" if winner_name == "Draw" else f"{winner_name} wins!"
    text = font.render(f"{winner_name} wins!", True, Neonblue)
    text_rect = text.get_rect(center=(windowsize[0]//2, windowsize[1]//3))
    display.blit(text, text_rect)
    
    opt_font = pygame.font.SysFont('trebuchet ms', 40, bold=True)
    
    lb_text = opt_font.render("Leaderboard", True, White)
    mm_text = opt_font.render("Main Menu", True, White)
    
    lb_rect = lb_text.get_rect(center=(windowsize[0]//2 - 150, windowsize[1]//2 + 50))
    mm_rect = mm_text.get_rect(center=(windowsize[0]//2 + 150, windowsize[1]//2 + 50))
    
    lb_box = lb_rect.inflate(40, 20)
    mm_box = mm_rect.inflate(40, 20)

    st_text = opt_font.render("Statistics", True, White)
    st_rect = st_text.get_rect(center=(windowsize[0]//2, windowsize[1]//2 + 150))
    st_box = st_rect.inflate(40, 20)
    
    pygame.draw.rect(display, DarkGray, lb_box, border_radius=15)
    pygame.draw.rect(display, Yellow, lb_box, width=3, border_radius=15)
    pygame.draw.rect(display, DarkGray, mm_box, border_radius=15)
    pygame.draw.rect(display, Yellow, mm_box, width=3, border_radius=15)
    pygame.draw.rect(display, DarkGray, st_box, border_radius=15)
    pygame.draw.rect(display, Yellow, st_box, width=3, border_radius=15)
    
    display.blit(lb_text, lb_rect)
    display.blit(mm_text, mm_rect)
    display.blit(st_text, st_rect)

    
    pygame.display.update()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if lb_box.collidepoint(mouse_pos):
                    display.blit(bg_image, (0, 0))
                    titletext = opt_font.render("Choose Game for leaderboard", True, White)
                    title_rect = titletext.get_rect(center=(windowsize[0]//2, windowsize[1]//3))
                    box1_rect = pygame.Rect(windowsize[0]//2 - 550, windowsize[1]//2 + 100, 250, 50)
                    box2_rect = pygame.Rect(windowsize[0]//2 - 100, windowsize[1]//2 + 100, 275, 50)
                    box3_rect = pygame.Rect(windowsize[0]//2 + 325, windowsize[1]//2 + 100, 250, 50)  
                    pygame.draw.rect(display,DarkGray, box1_rect, border_radius=10)
                    pygame.draw.rect(display,Yellow, box1_rect, width=2, border_radius=10)
                    pygame.draw.rect(display,DarkGray, box2_rect, border_radius=10)
                    pygame.draw.rect(display,Yellow, box2_rect, width=2, border_radius=10)
                    pygame.draw.rect(display,DarkGray, box3_rect, border_radius=10)
                    pygame.draw.rect(display,Yellow, box3_rect, width=2, border_radius=10)
                    lb1_text = opt_font.render("Tic Tac Toe", True, White)
                    lb2_text = opt_font.render("Connect Four", True, White)
                    lb3_text = opt_font.render("Othello", True, White)
                    lb1_rect = lb1_text.get_rect(center=box1_rect.center)
                    lb2_rect = lb2_text.get_rect(center=box2_rect.center)
                    lb3_rect = lb3_text.get_rect(center=box3_rect.center)
                    display.blit(lb1_text, lb1_rect)
                    display.blit(lb2_text, lb2_rect) 
                    display.blit(lb3_text, lb3_rect)                 
                    display.blit(titletext, title_rect)
                    pygame.display.update()
                    waiting2 = True
                    while waiting2:
                        for event in pygame.event.get():
                            if event.type == pygame.QUIT:
                                pygame.quit()
                                sys.exit()
                            elif event.type == pygame.MOUSEBUTTONDOWN:
                                mouse_pos = event.pos
                                if box1_rect.collidepoint(mouse_pos):
                                    sortlb("TicTacToe",display)
                                    waiting2 = False
                                elif box2_rect.collidepoint(mouse_pos):
                                    sortlb("ConnectFour",display)
                                    waiting2 = False
                                elif box3_rect.collidepoint(mouse_pos):
                                    sortlb("Othello",display)
                                    waiting2 = False
                elif st_box.collidepoint(mouse_pos):
                    if(os.path.exists("hub/plot.py")):
                        os.system("python3 hub/plot.py") #call statistics script with winner name as agruement
                    else:
                        pass
                elif mm_box.collidepoint(mouse_pos):
                    main()
                    return
                main()

def sortlb(name,display):
    display.blit(bg_image, (0, 0))
    title_font = pygame.font.SysFont("trebuchet ms",60,bold=True)
    title = title_font.render(f"{name} LeaderBoard",True, White)
    title_rect = title.get_rect(center=(windowsize[0]//2, windowsize[1]//4))
    display.blit(title, title_rect)
    display.blit(h4.render("Choose stat to sort by:",True,White),(windowsize[0]//2-150,windowsize[1]//2))
    box1_rect = pygame.Rect(windowsize[0]//2 - 250, windowsize[1]//2 + 50, 120, 40)
    box2_rect = pygame.Rect(windowsize[0]//2 - 50, windowsize[1]//2 + 50, 120, 40)      
    box3_rect = pygame.Rect(windowsize[0]//2 + 150, windowsize[1]//2 + 50, 120, 40)
    pygame.draw.rect(display,DarkGray, box1_rect, border_radius=10)
    pygame.draw.rect(display,Yellow, box1_rect, width=2, border_radius=10)
    pygame.draw.rect(display,DarkGray, box2_rect, border_radius=10)
    pygame.draw.rect(display,Yellow, box2_rect, width=2, border_radius=10)
    pygame.draw.rect(display,DarkGray, box3_rect, border_radius=10)
    pygame.draw.rect(display,Yellow, box3_rect, width=2, border_radius=10)
    box1_text = h4.render("Wins", True, White)
    box2_text = h4.render("Losses", True, White)
    box3_text = h4.render("W/L Ratio", True, White)
    box1_rect = box1_text.get_rect(center=box1_rect.center)
    box2_rect = box2_text.get_rect(center=box2_rect.center)
    box3_rect = box3_text.get_rect(center=box3_rect.center)
    display.blit(box1_text, box1_rect)
    display.blit(box2_text, box2_rect)
    display.blit(box3_text, box3_rect)
    while(True):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if box1_rect.collidepoint(mouse_pos):
                    os.system(f'bash hub/leaderboard.sh {name} 2')
                    main()
                    #call leaderboard script with required sorting agruement
                    break
                elif box2_rect.collidepoint(mouse_pos):
                    os.system(f'bash hub/leaderboard.sh {name} 3')
                    main()
                    #call leaderboard script with required sorting agruement
                    
                    break
                elif box3_rect.collidepoint(mouse_pos):

                    os.system(f'bash hub/leaderboard.sh {name} 4')#call leaderboard script with required sorting agruement
                    main()
                    break  
                    
        pygame.display.update()
if __name__ == "__main__":
    main()
