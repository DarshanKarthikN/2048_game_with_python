import pygame as pyg
import numpy as np
pyg.init()

window_width = 600
window_length = 600
screen = pyg.display.set_mode((window_width, window_length))
pyg.display.set_caption("2048")
clock = pyg.time.Clock()
font_values = pyg.font.SysFont(None, 50)
font_score = pyg.font.SysFont(None, 32)
time_pressed = pyg.time.get_ticks()
wait_time = 500


score = 0
game_over = False

# block_value = [['2', '4', '8', '16'], ['32', '64', '128', '256'], ['512', '1024', '2048', '4096'], ['4096', '16384', '32768', '65536']]
block_value = [[0, 0, 0, 0],
              [0, 0, 0, 0],
              [0, '4', 0, 0],
              [0, 0, 0, 0]]
contains_value = [[0, 0, 0, 0],
                  [0, 0, 0, 0],
                  [0, 0, 0, 0],
                  [0, 0, 0, 0]]

def check_pressed_key():
    key_pressed = None
    global wait_time, time_pressed
    x = pyg.key.get_pressed()
    if pyg.time.get_ticks() - time_pressed >= wait_time:
        if x[pyg.K_DOWN]:
            key_pressed = 3
            time_pressed = pyg.time.get_ticks()
        elif x[pyg.K_UP]:
            key_pressed = 1
            time_pressed = pyg.time.get_ticks()
        elif x[pyg.K_LEFT]:
            key_pressed = 4
            time_pressed = pyg.time.get_ticks()
        elif x[pyg.K_RIGHT]:
            key_pressed = 2
            time_pressed = pyg.time.get_ticks()
    return key_pressed

def down_shift_blocks(count):
    global block_value, contains_value, modified_value, score
    for colm in range(4):
        for row in range(3, -1, -1):
            if contains_value[row][colm] == 0:
                continue
            elif contains_value[row][colm] == 1:
                final_row = row
                value = block_value[row][colm]
                block_value[row][colm] = 0
                contains_value[row][colm] = 0
                for i in range(row, 4):
                    if contains_value[i][colm] == 0:
                        final_row = i
                        if final_row != row:
                            count +=1
                    elif contains_value[i][colm] == 1:
                        if block_value[i][colm] == value and modified_value[i][colm] != 1:
                            final_row = i
                            value = str(int(value)*2)
                            score += int(value)
                            modified_value[final_row][colm] = 1
                            count += 1
                            break
                        else:
                            final_row = i-1
                            break
                block_value[final_row][colm] = value
                contains_value[final_row][colm] = 1
    return count

def up_shift_blocks(count):
    global block_value, contains_value, modified_value, score
    for colm in range(4):
        for row in range(4):
            if contains_value[row][colm] == 0:
                continue
            elif contains_value[row][colm] == 1:
                final_row = row
                value = block_value[row][colm]
                block_value[row][colm] = 0
                contains_value[row][colm] = 0
                for i in range(row-1, -1, -1):
                    if contains_value[i][colm] == 0:
                        final_row = i
                        if final_row != row:
                            count += 1
                    elif contains_value[i][colm] == 1:
                        if block_value[i][colm] == value and modified_value[i][colm] != 1:
                            final_row = i
                            value = str(int(value)*2)
                            score += int(value)
                            modified_value[final_row][colm] = 1
                            count += 1
                            break
                        else:
                            final_row = i+1
                            break
                block_value[final_row][colm] = value
                contains_value[final_row][colm] = 1          
    return count


def right_shift_blocks(count):
    global block_value, contains_value, modified_value, score
    for row in range(4):
        for colm in range(3, -1, -1):
            if contains_value[row][colm] == 0:
                continue
            elif contains_value[row][colm] == 1:
                final_colm = colm
                value = block_value[row][colm]
                block_value[row][colm] = 0
                contains_value[row][colm] = 0
                for i in range(colm, 4):
                    if contains_value[row][i] == 0:
                        final_colm = i
                        if final_colm != colm:
                            count += 1
                    elif contains_value[row][i] == 1:
                        if block_value[row][i] == value and modified_value[row][i] != 1:
                            final_colm = i
                            value = str(int(value)*2)
                            score += int(value)
                            modified_value[row][final_colm] = 1
                            count += 1
                            break
                        else:
                            final_colm = i-1
                            break
                block_value[row][final_colm] = value
                contains_value[row][final_colm] = 1
    return count

def left_shift_blocks(count):
    global block_value, contains_value, modified_value, score
    for row in range(4):
        for colm in range(4):
            if contains_value[row][colm] == 0:
                continue
            elif contains_value[row][colm] == 1:
                final_colm = colm
                value = block_value[row][colm]
                block_value[row][colm] = 0
                contains_value[row][colm] = 0
                for i in range(colm-1, -1, -1):
                    if contains_value[row][i] == 0:
                        final_colm = i
                        if final_colm != colm:
                            count += 1
                    elif contains_value[row][i] == 1:
                        if block_value[row][i] == value and modified_value[row][i] != 1:
                            final_colm = i
                            value = str(int(value)*2)
                            score += int(value)
                            modified_value[row][final_colm] = 1
                            count += 1 
                            break
                        else:
                            final_colm = i+1
                            break
                block_value[row][final_colm] = value
                contains_value[row][final_colm] = 1
    return count

def fill(n):
    block_colors = {2:(238, 228, 218),4:(237, 224, 200),8:(242, 177, 121),16:(245, 149, 99),32:(246, 124, 95),64:(246, 94, 59),128:(237, 207, 114),256:(237, 204, 97),512:(237, 200, 80),1024:(237, 197, 63),2048:(237, 194, 46)}
    white = np.array((255, 255, 255))
    base_colour = np.array((170, 141, 111))
    elevated_colour = np.array((40, 100, 200))
    if n == 0:
        return (55, 55, 55)
    if n <= 2048:
        x = block_colors[n]
    else:
        x = tuple((elevated_colour + ((white - elevated_colour)*n)//131072).tolist())
    return x

def lay_blocks():
    global block_value
    x_start = 70
    y_start = 95
    for colm in range(4):
        for row in range(4):
            pyg.draw.rect(screen, fill(int(block_value[row][colm])), (x_start, y_start, 110, 110), border_radius = 10)
            y_start += 120
        x_start += 120
        y_start = 95
    return

def add_blocks(key_id):
    global contains_value, block_value
    occupied = contains_value
    value = np.random.choice([2, 4], p = [0.75, 0.25])
    list_free_space = []
    for row in range(4):
        for colm in range(4):
            if occupied[row][colm] == 0:
                list_free_space.append([row, colm])
    no_of_free_space = len(list_free_space)
    if no_of_free_space == 0:
        #check if game can continue or not
        return 
    else:
        place_value = np.random.randint(0, no_of_free_space)
        coordinates = (list_free_space[place_value][0], list_free_space[place_value][1])
    contains_value[coordinates[0]][coordinates[1]] = 1
    block_value[coordinates[0]][coordinates[1]] = str(value)
    return

def move_the_blocks(key_id):
    count = 0
    if key_id != None:
        if key_id == 1:
            count = up_shift_blocks(count)
        elif key_id == 2:
            count = right_shift_blocks(count)
        elif key_id == 3:
            count = down_shift_blocks(count)
        elif key_id == 4:
            count = left_shift_blocks(count)
        if count != 0:
            add_blocks(key_id)
    return

def put_value_to_screen():
    global block_value, contains_value
    x_start = 115
    y_start = 135
    for colm in range(4):
        for row in range(4):
            if block_value[row][colm] != 0:
                contains_value[row][colm] = 1
                value = font_values.render(block_value[row][colm], True, (0, 0, 0))
                screen.blit(value, (x_start - (len(block_value[row][colm])-1)*10, y_start))
            y_start += 120
        x_start += 120
        y_start = 135
    return

def check_game_status():
    global block_value, contains_value
    for row in range(4):
        for colm in range(4):
            if contains_value[row][colm] == 0:
                return False
            value = block_value[row][colm]
            if row-1 >= 0 and block_value[row-1][colm] == value:
                return False
            elif row+1 <= 3 and block_value[row+1][colm] == value:
                return False
            elif  colm-1 >= 0 and block_value[row][colm-1] == value:
                return False
            elif colm+1 <= 3 and block_value[row][colm+1] == value:
                return False
    return True

running = True
while running:
    screen.fill((0, 0, 0))
    pyg.draw.rect(screen, (255, 255, 255), (5,5,200,40))
    pyg.draw.rect(screen, (255, 105, 180), (50,75,510,510), width = 10, border_radius = 36)
    score_text = f"Score : {score}"
    scorecard = font_score.render(score_text, True, (0, 0, 0))
    screen.blit(scorecard, (7,15))
    modified_value = [[0, 0, 0, 0], [0 ,0 ,0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    lay_blocks()
    put_value_to_screen()
    game_over = check_game_status()
    if not game_over:
        key_id = check_pressed_key()
        move_the_blocks(key_id)
    else:
        status_text = "GAME OVER - R to restart"
        statuscard = font_score.render(status_text, True, (255, 255, 255))
        screen.blit(statuscard, (270, 15))
    pyg.display.flip()
    clock.tick(60)
    for event in pyg.event.get():
        if event.type == pyg.QUIT:
            running = False
        if event.type == pyg.KEYDOWN and event.key == pyg.K_r:
            block_value = [[0, 0, 0, 0],
                          [0, 0, 0, 0],
                          [0, '4', 0, 0],
                          [0, 0, 0, 0]]
            contains_value = [[0, 0, 0, 0],
                             [0, 0, 0, 0],
                             [0, 0, 0, 0],
                             [0, 0, 0, 0]]
            score = 0

pyg.quit()