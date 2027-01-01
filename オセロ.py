import sys
class ShortReversi:

    #ボードの初期化
    def __init__(self):
        self.bord=[[' 'for _ in range(8)] for _ in range(8)]
        self.bord[3][3]='B'
        self.bord[4][4]='B'
        self.bord[3][4]='W'
        self.bord[4][3]='W'

        #a=1
        #b=0
        #for i in range(60):
        #    self.bord[6][6]='W'
        #    self.bord[a][b]='B'
        #    a+=1
        #    if a==8:
        #        b+=1
        #        a=0
        #    if b==8:
        #        b=0

      


        
#置けるかの判定
    def check_can_flip(self,x,y,color):
        flip=[]
        if x<0 or x>=8 or y<0 or y>=8:
            return flip
        elif self.bord[y][x]=='B':
           return   flip
        elif self.bord[y][x]=='W':
           return flip
               
        directions = [(0, -1), (-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1)]
        for (dr, dc) in directions:
            (r,c)=(x+dr,y+dc)
            if (0 <= r and r <8 and 0 <= c  and c< 8 and self.bord[c][r] != ' ' and self.bord[c][r] != color):
                for i in range(2,8):
                    if x+dr*i>=0 and x+dr*i<8 and y+dc*i>=0 and y+dc*i<8 :
                        if self.bord[y+dc*i][x+dr*i] == ' ':
                            break
                        if self.bord[y+dc*i][x+dr*i] == color:
                            flip.append((dr,dc))
        return flip


#裏返す処理
    def flip_stones(self,x,y,color,flip):
        print(flip)
        for (dx,dy) in flip:
            nx,ny=x+dx,y+dy
            while 0<=nx<8 and 0<=ny<8:
                if self.bord[ny][nx]==' ':
                    break
                if self.bord[ny][nx]==color:
                    while True:
                        nx-=dx
                        ny-=dy
                        if nx==x and ny==y:
                            break
                        self.bord[ny][nx]=color
                    break
                nx+=dx
                ny+=dy

#終了判定(マスがいっぱいか)
    def is_board_full(self):
        for row in self.bord:
            if ' ' in row:
                return False
        return True


#終了判定（次の一手があるか）
    def has_valid_move(self):
        color='B'
        for x in range (8):
            for y in range(8):
            #print(n)
                flip=othello.check_can_flip(x,y,color)
                if len(flip)>=1:
                    return True
        return False
        


#終了判定(勝敗)
    def game_end(self):
        black_count = sum(row.count('B') for row in self.bord)
        white_count = sum(row.count('W') for row in self.bord)
        if black_count > white_count:
            print("Winner black")
        elif white_count > black_count:
            print("Winner white") 
        else:
            print("Draw")

#ボードの表示・ゲーム進行
    def printOthello(self):

        n=1
        for i in range(64):
            for t in self.bord:
                print(t)
                
            while True:
                try:
                    Xnumber=int(input('X='))
                    Ynumber=int(input('Y=')) 
                except:
                    print("もう一度入力してください")
                    continue
                break

            if n%2==1:
                color='B'
            else:
                color='W'
            print(color)
            flip=othello.check_can_flip(Xnumber,Ynumber,color)

            if len(flip)>=1:
                self.bord[Ynumber][Xnumber]=color
                othello.flip_stones(Xnumber,Ynumber,color,flip)
                n+=1
            else:
                print('error')
            if self.is_board_full():
                for i in self.bord:
                    print(i)
                othello.game_end()
                sys.exit()
            if self.has_valid_move()==False:
                for i in self.bord:
                    print(i)
                othello.game_end()
                sys.exit()

othello=ShortReversi()
othello.printOthello()