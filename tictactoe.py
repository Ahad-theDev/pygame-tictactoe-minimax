import copy
import random
import sys
import time
import pygame
import numpy as np

from constant import *
#pyGame setup
pygame.init()
screen=pygame.display.set_mode( (WIDTH,HEIGHT) )
pygame.display.set_caption('TIC TAC TOE AI')
screen.fill(BG_COLOR) 

class Board:
    def __init__(self,print_board=True):
        self.squares=np.zeros((ROWS,COLS))
        self.empty_sqrs=self.squares;
        self.mark_sqrs=0
        if print_board:
            print(self.squares)
        
    def final_state(self,show=False):
        '''
        return 0 if there is no win yet !
        return 1 if player 1 wins
        return 2 if player 2 wins
        '''
        # check vertical Win
        for col in range(COLS):
            if self.squares[0][col]==self.squares[1][col]==self.squares[2][col]!=0:
                if show:
                    color=CIRC_COLOR if self.squares[0][col]==2 else CROSS_COLOR
                    iPos=(col*SQSIZE+SQSIZE//2,20)
                    fPos=(col*SQSIZE+SQSIZE//2,HEIGHT-20)
                    pygame.draw.line(screen,color,iPos,fPos,LINE_WIDTH)
                return self.squares[0][col]
        # check horizontal Win
        for row in range(ROWS):
            if self.squares[row][0]==self.squares[row][1]==self.squares[row][2]!=0:
                if show:
                    color=CIRC_COLOR if self.squares[row][0]==2 else CROSS_COLOR
                    iPos=(20,row*SQSIZE+SQSIZE//2)
                    fPos=(WIDTH-20,row*SQSIZE+SQSIZE//2)
                    pygame.draw.line(screen,color,iPos,fPos,LINE_WIDTH)
                return self.squares[row][0]
        # desc Diagnol
        if self.squares[0][0]==self.squares[1][1]==self.squares[2][2]!=0:
            if show:
                color=CIRC_COLOR if self.squares[1][1]==2 else CROSS_COLOR
                iPos=(20,20)
                fPos=(WIDTH-20,HEIGHT-20)
                pygame.draw.line(screen,color,iPos,fPos,CROSS_WIDTH)
            return self.squares[1][1]
        if self.squares[2][0]==self.squares[1][1]==self.squares[0][2]!=0:
            if show:
                color=CIRC_COLOR if self.squares[1][1]==2 else CROSS_COLOR
                iPos=(20,HEIGHT-20)
                fPos=(WIDTH-20,20)
                pygame.draw.line(screen,color,iPos,fPos,CROSS_WIDTH)
            return self.squares[1][1]
        return 0
            
            
    def mark_square(self,row,col,player):
        self.squares[row][col]=player
        self.mark_sqrs+=1
        
    def empty_sqr(self,row,col):
        return self.squares[row][col]==0  
      
    def isfull(self):
        return self.mark_sqrs==9
    
    def isempty(self):
        return self.mark_sqrs==0
    
    def get_empty_sqrs(self):
        empty_sqrs=[]
        for row in range(ROWS):
            for col in range(COLS):
                if self.empty_sqr(row,col):
                    empty_sqrs.append((row,col))
        
        return empty_sqrs
  
class AI:
    
    def __init__(self,level=1,player=2):
        self.level=level
        self.player=player
        self.sim_boards=[]# List to Collect all the board made during the minmax recusrion calls
        self.max_vis=200 #prevent too much simulation in case where tree depth increase
    
    def rnd(self,board):
        empty_sqrs=board.get_empty_sqrs()
        idx=random.randrange(0,len(empty_sqrs))
        return empty_sqrs[idx]
        
    def minmax(self,board,maximizing,depth=0):
        case=board.final_state()
        # Player 1 Wins
        if case==1:
            return 1,None
        #player 2 the ai wins
        if case==2:
            return -1,None
        # if draw happend
        elif board.isfull():
            return 0,None
        if len(self.sim_boards)<self.max_vis:
            self.sim_boards.append((board.squares.copy(),maximizing,depth))
        # print("Ai Chosing Window:")
        # print(board.squares)
        if maximizing:
            
            max_eval=-100
            best_move=None
            empty_sqrs=board.get_empty_sqrs()
            
            for (row,col) in empty_sqrs:
                temp_board=copy.deepcopy(board)
                temp_board.mark_square(row,col,1)
                eval=self.minmax(temp_board,False,depth+1)[0]
                if eval>max_eval:
                    max_eval=eval
                    best_move=(row,col)
            
            return max_eval,best_move
        elif not maximizing:
            min_eval=100
            best_move=None
            empty_sqrs=board.get_empty_sqrs()
            
            for (row,col) in empty_sqrs:
                temp_board=copy.deepcopy(board)
                temp_board.mark_square(row,col,self.player)
                eval=self.minmax(temp_board,True,depth+1)[0]
                if eval<min_eval:
                    min_eval=eval
                    best_move=(row,col)
            
            return min_eval,best_move
    
    def eval(self,main_board):
        self.sim_boards=[]
        if self.level==0:
            #random
            eval='random'
            move=self.rnd(main_board)
            
        else:
            #minmaxAlgorithm
            eval,move=self.minmax(main_board,False,0)
            print(f"Ai has chosen to mark the square in position {move} with an eval of: {eval}")
        return move #row ,col
class Game:
    
    def __init__(self):
        self.board=Board(print_board=True)
        self.ai=AI()
        self.player=1
        self.gamemode='ai' # pvp or ai
        self.running=True
        self.show_lines()
        
    def show_lines(self):
        # vertical Lines
        screen.fill(BG_COLOR)
        pygame.draw.line(screen,LINE_COLOR,(SQSIZE,0),(SQSIZE,HEIGHT),LINE_WIDTH)
        pygame.draw.line(screen,LINE_COLOR,(WIDTH-SQSIZE,0),(WIDTH-SQSIZE,HEIGHT),LINE_WIDTH)
        #horizontal Line
        pygame.draw.line(screen,LINE_COLOR,(0,SQSIZE),(WIDTH,SQSIZE),LINE_WIDTH)
        pygame.draw.line(screen,LINE_COLOR,(0,HEIGHT-SQSIZE),(WIDTH,HEIGHT-SQSIZE),LINE_WIDTH)
        
    def draw_fig(self,row,col):
        # if self.player==1:
        #     # draw cross
        #     start_desc=(col*SQSIZE+OFFSET,row*SQSIZE+OFFSET)
        #     end_desc=(col*SQSIZE+SQSIZE-OFFSET,row*SQSIZE+SQSIZE-OFFSET)
        #     pygame.draw.line(screen,CROSS_COLOR,start_desc,end_desc,CROSS_WIDTH)
        #     #draw asc
        #     start_asc=(col*SQSIZE+OFFSET,row*SQSIZE+SQSIZE-OFFSET)
            
        #     end_asc=(col*SQSIZE+SQSIZE-OFFSET,row*SQSIZE+OFFSET)
        #     pygame.draw.line(screen,CROSS_COLOR,start_asc,end_asc,CROSS_WIDTH)
        
        # elif self.player==2:
        #     # draw circle
        #     center=(col*SQSIZE+SQSIZE//2,row*SQSIZE+SQSIZE//2)
        #     pygame.draw.circle(screen,CIRC_COLOR,center,RADIUS,CIRC_WIDTH)
        self.draw_fig_general(row,col,self.player)
    def redraw(self):
        self.show_lines()
        for row in range(ROWS):
            for col in range(COLS):
                if self.board.squares[row][col] != 0:
                    self.draw_fig_general(row, col, int(self.board.squares[row][col]))
        
    def visualize_minmax(self,sim_board):
        # reSizeing Window to display minmax_algo working
        orignal_width,orignal_height=WIDTH,HEIGHT
        vis_width,vis_height=900,700
        pygame.display.set_mode((vis_width,vis_height))
        pygame.display.set_caption("MinMax Simulation")
        mini_size=300
        font=pygame.font.SysFont('arial',24)
        
        for board_tuple in sim_board:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    pygame.quit()
                    sys.exit
            screen.fill(BG_COLOR)
            board_arr,is_max,depth=board_tuple
            
            x=vis_width//2-mini_size//2
            y=vis_height//2-mini_size//2
            self.draw_mini_board(screen,board_arr,x,y,mini_size)
            
            label = f"{'Maximizing (Player 1)' if is_max else 'Minimizing (AI)'} at depth {depth}"
            text=font.render(label,True,(255,255,255))
            screen.blit(text,(x,y-40))
            
            # to check at the terminal Case
            temp_board=Board(print_board=False)
            temp_board.squares=np.array(board_arr)
            case =temp_board.final_state()
            if case !=0 or temp_board.isfull():
                eval_val=1 if case==1 else -1 if case==2 else 0
                eval_text=font.render(f"Terminal Case hit (Eval): {eval_val} (Ai View)",True,(255,255,255))
                screen.blit(eval_text,(x,y+mini_size+10))
            pygame.display.update()
            time.sleep(0.3)
        
        screen.fill(BG_COLOR)
        final_text=font.render("Simulation done. Ai chose move.",True,(255,255,255))
        screen.blit(final_text,(vis_width//2-200,vis_height//2))
        pygame.display.update()
        time.sleep(2) # for little delay befor going again to main board
        
        # Restore the Main Board 
        pygame.display.set_mode((orignal_width,orignal_height))
        pygame.display.set_caption("Tic Tac Toe Minmax")
        self.redraw()
        pygame.display.update()
    
    # drawing the min_board
    def draw_mini_board(self,surface,board_arr,x,y,size):
        sq=size//3
        rad=sq//4
        off =15
        lw=5
        
        pygame.draw.line(surface,LINE_COLOR,(x+sq,y),(x+sq,y+size),lw)
        pygame.draw.line(surface,LINE_COLOR,(x+2*sq,y),(x+2*sq,y+size),lw)
        pygame.draw.line(surface,LINE_COLOR,(x,y+sq),(x+size,y+sq),lw)
        pygame.draw.line(surface,LINE_COLOR,(x,y+2*sq),(x+size,y+2*sq),lw)
        
        for r in range(3):
            for c in range(3):
                p = board_arr[r][c]
                if p == 0:
                    continue
                cx = x + c * sq + sq // 2
                cy = y + r * sq + sq // 2
                if p == 1:  # X
                    s_desc = (x +c*sq+off, y+r*sq+off)
                    e_desc = (x+c*sq + sq-off, y + r*sq+sq-off)
                    pygame.draw.line(surface, CROSS_COLOR, s_desc, e_desc, lw)
                    s_asc = (x +c*sq +off, y + r * sq + sq - off)
                    e_asc = (x +c*sq+sq -off, y+ r*sq +off)
                    pygame.draw.line(surface, CROSS_COLOR,s_asc,e_asc, lw)
                else:  # O
                    pygame.draw.circle(surface,CIRC_COLOR,(cx, cy),rad,lw)
                    
                
            
    def next_turn(self):
        self.player=self.player % 2 + 1
    
    def make_move(self,row,col):
        self.board.mark_square(row,col,self.player)
        self.draw_fig(row,col)
        self.next_turn()
        
    def change_gamemode(self):
        self.gamemode='ai' if self.gamemode=='pvp' else 'pvp'
    def reset(self):
        self.__init__()
        
    def isOver(self):
        return self.board.final_state(True) !=0 or self.board.isfull()
    def draw_fig_general(self,row,col,player):
        if player==1:
            start_desc=(col*SQSIZE+OFFSET,row*SQSIZE+OFFSET)
            end_desc=(col*SQSIZE+SQSIZE-OFFSET,row*SQSIZE+SQSIZE-OFFSET)
            pygame.draw.line(screen,CROSS_COLOR,start_desc,end_desc,CROSS_WIDTH)
            start_asc=(col*SQSIZE+OFFSET,row*SQSIZE+SQSIZE-OFFSET)
            end_asc=(col*SQSIZE+SQSIZE-OFFSET,row*SQSIZE+OFFSET)
            pygame.draw.line(screen, CROSS_COLOR, start_asc, end_asc, CROSS_WIDTH)
        elif player==2:
            center=(col*SQSIZE+SQSIZE//2,row*SQSIZE+SQSIZE//2)
            pygame.draw.circle(screen,CIRC_COLOR,center,RADIUS,CIRC_WIDTH)
            
        
def main():
    
    # Creating Game Object
    game=Game()
    board=game.board
    ai=game.ai
    # main Loop
    while True:
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type==pygame.KEYDOWN:
                
                if event.key==pygame.K_g:
                    game.change_gamemode()
                if event.key==pygame.K_0:
                    ai.level=0
                if event.key==pygame.K_1:
                    ai.level=1
                if event.key==pygame.K_r:
                    game.reset()
                    board=game.board
                    ai=game.ai
                    
            if event.type==pygame.MOUSEBUTTONDOWN:
                pos=event.pos
                row=pos[1]//SQSIZE
                col=pos[0]//SQSIZE
                if board.empty_sqr(row,col) and game.running:
                    game.make_move(row,col)
                    if game.isOver():
                        game.running=False
                    
            
        if game.gamemode=='ai'and game.player==ai.player and game.running:
            # update the screen
            pygame.display.update()
            #ai meathod
            row,col=ai.eval(board)
            game.visualize_minmax(ai.sim_boards)
            game.make_move(row,col)
            if game.isOver():
                game.running=False
            # print(board.squares)
            
        pygame.display.update()
main()


