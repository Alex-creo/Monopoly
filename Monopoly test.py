import pygame
import sys
import random
import time

# ====================================================================
# PART 1/9 — imports і константи
# ====================================================================
CELL = 95
FPS = 30
STEP_DELAY_MS = 90  
START_MONEY = 2000
PLAYER_BANKRUPT_LIMIT = -2000
BOT_BANKRUPT_LIMIT = -2000      
BOT2_BANKRUPT_LIMIT = -2000
BOT3_BANKRUPT_LIMIT = -2000     # третій бот (жовтий)
WIN_MONEY = 15000
CASINO_BET = 150
START_BONUS = 250 
RENT_MULTIPLIER_WITH_BRANCH = 2.0 
CASINO_MAX_MULTIPLIER = 10 
CASINO_LOSE_MULTIPLIER = 6 
GHOST_PROPERTY_LAPS = 4 

# +++ НОВІ КОНСТАНТИ ДЛЯ АНІМАЦІЙ +++
FLASH_DURATION_FRAMES = 15 # Тривалість спалаху (0.5 сек)
MONEY_FLOAT_SPEED = 1.5    # Пікселів за кадр для спливаючого тексту

# Кольори
WHITE = (255,255,255)
BLACK = (0,0,0)
GRAY = (180,180,180)
DARKGRAY = (120,120,120)
BLUE = (50, 120, 230)
RED = (200, 30, 30) # Колір для БОТА 2
GREEN = (50, 200, 50) # Колір для БОТА 1
ORANGE = (255,140,0) 
PURPLE = (160, 32, 240)
YELLOW = (255,255,0)
LIGHTGREEN = (144,238,144)
LIGHTBLUE = (135,206,250)
PINK = (255,105,180) 
BROWN = (139,69,19)
GOLD = (255,215,0)
TURQUOISE = (0, 200, 200)
BURGUNDY = (120, 0, 40)

pygame.init()
font = pygame.font.Font(None, 24)
bigfont = pygame.font.Font(None, 32)
game_over_font = pygame.font.Font(None, 120) 
clock = pygame.time.Clock()

dice_anim_font = pygame.font.Font(None, 120) 

# ====================================================================
# PART 2/9 — поле гри, кольори, вікно
# ====================================================================
board = [
    ("Старт", 0),
    ("Балдіні", 60, "Фіолетовий"),
    ("Бюджет",0),
    ("Діаманті",60, "Фіолетовий"),
    ("Податкова",0),
    ("Юекспресс",100,"Салатовий"),
    ("Швидкопоїзд",100,"Салатовий"),
    ("Сашіпер",120,"Салатовий"),
    ("В'язниця",0),
    ("Гудавто",140,"Сірий"),
    ("Санджет",140,"Сірий"),
    ("Любобуд",160,"Сірий"),
    ("Сталевар",180,"Червоний"),
    ("Бюджет",0),
    ("Айенерджи",180,"Червоний"),
    ("Газонафт",200,"Червоний"),
    ("Казино",0),
    ("Смаколик",220,"Жовтий"),
    ("Шанс",0),
    ("Оселя",220,"Жовтий"),
    ("Монофарм",240,"Жовтий"),
    ("Кріптокоін",260,"Зелений"),
    ("Грошофін",260,"Зелений"),
    ("Гурукард",280,"Зелений"),
    ("Податкова",0),
    ("АБ-маркет",300,"Синій"),
    ("Бутікофф",300,"Синій"),
    ("Бюджет",0),
    ("Ейр-шоп",320,"Синій"),
    ("Шанс",0),
    ("Соцнет",350,"Голубий"),
    ("Піплсофт",380,"Голубий"),
    ("Космобай",420,"Голубий"),
    ("Махінація", 0), 
    ("Нейробай", 440, "Рожевий"), 
    ("Технолоджі", 480, "Рожевий"),
    ("Шанс",0),
    ("Глобаліс", 520, "Рожевий"),
    ("Сінкінс", 540, "Коричневий"),
    ("Планетаріус", 580, "Коричневий"),
    ("ГрандПорт", 620, "Коричневий"),
    ("Податкова",0),
    ("ТехноАрена", 640, "Бірюзовий"),
    ("АйТі-Сіті", 680, "Бірюзовий"),
    ("КвантоПарк", 720, "Бірюзовий"),
    ("ГлобалХаб", 760, "Бордовий"),
    ("Астрокорп", 800, "Бордовий"),
    
]
BOARD_SIZE = len(board) # 36

sector_colors = {
    "Фіолетовий": PURPLE,
    "Салатовий": LIGHTGREEN,
    "Сірий": GRAY,
    "Червоний": RED,
    "Жовтий": YELLOW,
    "Зелений": GREEN,
    "Синій": BLUE,
    "Голубий": LIGHTBLUE,
    "Рожевий": PINK,
    "Коричневий": BROWN,
    "Бірюзовий": TURQUOISE,
    "Бордовий": BURGUNDY,
}

ROWS_LAYOUT = [8, 8, 8, 8, 8, 8] 
MAX_COLS = max(ROWS_LAYOUT) 
BOARD_OFFSET_X = 10 
BOARD_OFFSET_Y = 10 
CELL_MARGIN = 5 

GAME_BOARD_WIDTH = MAX_COLS * (CELL + CELL_MARGIN) + BOARD_OFFSET_X + 10
GAME_BOARD_HEIGHT = len(ROWS_LAYOUT) * (CELL + CELL_MARGIN) + BOARD_OFFSET_Y + 10

HUD_BLOCK_HEIGHT = 200       
INFO_AREA_HEIGHT = 100 
WIDTH = GAME_BOARD_WIDTH 
HEIGHT = GAME_BOARD_HEIGHT + HUD_BLOCK_HEIGHT + INFO_AREA_HEIGHT 

HUD_Y_START = GAME_BOARD_HEIGHT 
HUD_CONTENT_START = HUD_Y_START + 5 

LEFT_COLUMN_WIDTH = 300  
BOT2_COLUMN_WIDTH = 250  
BOT2_COLUMN_START = LEFT_COLUMN_WIDTH + 5 
TIPS_BLOCK_START_X = BOT2_COLUMN_START + BOT2_COLUMN_WIDTH + 5 
TIPS_BLOCK_WIDTH = WIDTH - TIPS_BLOCK_START_X

LEFT_COLUMN_X = 10 

OWNERSHIP_GRID_COLS = 5         
OWNERSHIP_GRID_CELL_SIZE = 75   
OWNERSHIP_GRID_ROW_HEIGHT = 25  
OWNERSHIP_GRID_START_X = 10     
BOT2_GRID_START_X = BOT2_COLUMN_START + 10      

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Капіталіст-Бізнес 5.0 (4 гравці)")


def get_cell_rect(i):
    """
    Обчислює координати (x, y) для клітинки з індексом i 
    на основі нового багаторядкового макета (8-8-8-8-8-8).
    """
    current_index = 0
    row_num = 0
    
    for row_len in ROWS_LAYOUT:
        if i < current_index + row_len:
            col_num = i - current_index
            
            x = BOARD_OFFSET_X + col_num * (CELL + CELL_MARGIN)
            y = BOARD_OFFSET_Y + row_num * (CELL + CELL_MARGIN)
            
            if row_len < MAX_COLS:
                row_width = row_len * (CELL + CELL_MARGIN) - CELL_MARGIN
                max_width = MAX_COLS * (CELL + CELL_MARGIN) - CELL_MARGIN
                x += (max_width - row_width) // 2 
                
            return pygame.Rect(x, y, CELL, CELL)

        current_index += row_len
        row_num += 1
        
    return pygame.Rect(0, 0, 0, 0)

def get_cell_index_by_name(name):
    """Повертає індекс клітинки по її назві."""
    for i, cell in enumerate(board):
        if cell[0] == name:
            return i
    return -1
# ====================================================================
# PART 3/9 — стан гри, власність, події
# ====================================================================
player_pos = 0
player_money = START_MONEY
bot_pos = 0
bot_money = START_MONEY
bot2_pos = 0            
bot2_money = START_MONEY
bot3_pos = 0
bot3_money = START_MONEY

owned_properties = {}
branch_properties = {} 
bot_active = True
bot2_active = True
bot3_active = True
ghost_timers = {} 

info_text = ""
dice_roll = 0
bot_dice_roll = 0
bot2_dice_roll = 0
bot3_dice_roll = 0

current_mover = None
last_landed_who = None
current_turn_owner = "player"  

awaiting_choice = False
current_cell = None
casino_selecting = False
buying_branch_selecting = False
machination_selecting = False 

waiting_for_bot_turn = False 
game_over = False 

player_laps = 0 
bot_laps = 0 
bot2_laps = 0
bot3_laps = 0

player_machination_lap = 0 
bot_machination_lap = 0 
bot2_machination_lap = 0
bot3_machination_lap = 0

dice_anim_active = False
dice_anim_end_time = 0
dice_anim_display_value = 1

# +++ НОВІ ЗМІННІ ДЛЯ АНІМАЦІЙ +++
flash_cell_index = -1
flash_timer = 0
player_event_y_offset = 0 
bot_event_y_offset = 0 
bot2_event_y_offset = 0
bot3_event_y_offset = 0

budget_events = [
    ("Заплатіть за страховку", -25, None),
    ("Прибуток від продаж акцій", +50, None),
    ("Банк помилився на вашу користь", +200, None),
    ("Вас було затримано у п'яному стані", -20, None),
    ("Прийшов час отримання щорічної ренти", +100, None),
    ("Ви отримали спадок", +200, None),
    ("Перейдіть на полі клітинку 'Старт'", None, "goto_start"),
    ("Ви посіли друге місце у конкурсу краси", +50, None),
    ("Банк виплачує вам дивіденти", +50, None),
    ("Заплатіть за лікування", -100, None),
    ("Відправляйтесь до в'язниці", -100, "goto_jail"), 
    ("Заплатіть лікарю", -50, None),
    ("Отримайте проценти по акціям", +50, None),
    ("Сьогодні ваш день народження", +50, None),
    ("Повернення частини податку на прибуток", +100, None),
    ("Провели маркетингову кампанію", -80, None),
    ("Ваша компанія виграла державний тендер", +250, None),
    ("Податковий аудит виявив помилку на вашу користь", +120, None),
    ("Ви пожертвували гроші на благодійність", -60, None),
    ("Партнер погодився розділити витрати", +100, None),
    ("Повернення коштів від постачальника", +70, None),
    ("Підвищили зарплати співробітникам", -90, None),
    ("Успішне IPO", +300, None),
    ("Сплатіть корпоративний податок", -150, None),
    ("Ви отримали міжнародний грант", +200, None),
]

chance_events = [
    ("Перейдіть на полі клатинку 'Старт'", None, "goto_start"),
    ("Банк виплачує вам дивіденти", +50, None),
    ("Ви перемогли у конкурсі інвесторів", +100, None),
    ("Відправляйтесь у Бутікофф", None, "goto_buticoff"),
    ("Відремонтуйте всі ваші філії", None, "repair_all_branches"),
    ("Відправляйтесь до в'язниці", None, "goto_jail_no_fee"),
    ("Оплата за ремонт", None, "repair_all_firms"),
    ("Відправляйтесь у любобуд", None, "goto_lubobud"),
    ("Відправляйтесь у Космобай", None, "goto_cosmobay"),
    ("Ви затримані у п'яному стані", -30, None),
    ("Настав строк погашення кредиту", -150, None),
    ("Заплатіть за навчання у школі 'Ukrainian MBA'", -150, None),
    ("Штраф за підвищення швидкості", -25, None),
    ("Відправляйтесь у монофарм", None, "goto_monofarm"),
    ("Відправляйтесь у юекспрес", None, "goto_uexpress"),
    ("Конкуренти втратили клієнтів – ви отримуєте бонус", +120, None),
    ("Інвестор видає бонус на розвиток", +180, None),
    ("Потрібно оновити техніку", -110, None),
    ("Ваш технологічний продукт став хітом", +250, None),
    ("Кібербезпека провалилася – штраф", -120, None),
    ("Ви виграли міжнародний тендер", +300, None),
    ("Конкуренти втратили позиції", +150, None),
    ("ІТ-команда здійснила проривну оптимізацію", +200, None),
    ("Невдала рекламна компанія", -90, None),
    ("Скоротіть персонал – отримайте разовий бонус", +130, None),
    ("Переділ ринку – втратили клієнтів", -180, None),
    ("Краудфандинг перевершив план", +250, None),
    ("Вас нагородили премією 'Підприємець року'", +300, None),
    ("Здійсніть виплату співробітникам", -140, None),
]

machination_events = [
    ("Рейдерське захоплення", "steal_property"),
    ("Крадіжка грошей", "steal_money"),
    ("Незаконне будівництво", "build_branch"),
    ("Незаконний демонтаж", "destroy_branch"),
    ("Пограбування банку", "steal_from_bank"),
]

bot_event_text = ""
bot_event_timer = 0
bot2_event_text = ""    
bot2_event_timer = 0
bot3_event_text = ""
bot3_event_timer = 0
player_event_text = ""
player_event_timer = 0

def get_next_active_player(current):
    """Визначає, хто наступний має ходити, пропускаючи неактивних гравців."""
    players = ["player", "bot", "bot2", "bot3"]
    current_index = players.index(current)

    for _ in range(len(players)):
        current_index = (current_index + 1) % len(players)
        next_player = players[current_index]

        if next_player == "player":
            if player_money > PLAYER_BANKRUPT_LIMIT:
                return next_player
        elif next_player == "bot" and bot_active:
            return next_player
        elif next_player == "bot2" and bot2_active:
            return next_player
        elif next_player == "bot3" and bot3_active:
            return next_player

    # якщо залишився один
    if player_money > PLAYER_BANKRUPT_LIMIT and not (bot_active or bot2_active or bot3_active):
        return "player"
    if bot_active and not (player_money > PLAYER_BANKRUPT_LIMIT or bot2_active or bot3_active):
        return "bot"
    if bot2_active and not (player_money > PLAYER_BANKRUPT_LIMIT or bot_active or bot3_active):
        return "bot2"
    if bot3_active and not (player_money > PLAYER_BANKRUPT_LIMIT or bot_active or bot2_active):
        return "bot3"
    return None
 


class GameController:
    """Керує анімацією руху та логікою проходження клітинок"""
    def __init__(self):
        self.move_queue = []
        self.move_timer = 0
        self.last_move_time = 0

    def process_move_step(self):
        global player_pos, bot_pos, bot2_pos, bot3_pos, current_mover, last_landed_who, info_text, awaiting_choice, bot_active, bot2_active, bot3_active, bot_money, bot2_money, bot3_money, ghost_timers, player_money, waiting_for_bot_turn, player_event_text, player_event_timer, bot_event_text, bot_event_timer, bot2_event_text, bot2_event_timer, bot3_event_text, bot3_event_timer, game_over, player_laps, bot_laps, bot2_laps, bot3_laps, current_turn_owner, player_event_y_offset, bot_event_y_offset, bot2_event_y_offset, bot3_event_y_offset 

        if game_over or not self.move_queue: 
            current_mover = None
            return

        current_time = pygame.time.get_ticks()
        if current_time - self.last_move_time < STEP_DELAY_MS:
            return 

        self.last_move_time = current_time
        
        step_who = self.move_queue.pop(0)
        current_mover = step_who
        
        if step_who == "player":
            old_pos = player_pos
        elif step_who == "bot":
            old_pos = bot_pos
        elif step_who == "bot2": 
            old_pos = bot2_pos
        elif step_who == "bot3": 
            old_pos = bot3_pos    
        
        new_pos = (old_pos + 1) % BOARD_SIZE

        if new_pos == 0 and old_pos != 0:
            # Спрацювання бонусу за коло
            if step_who == "player":
                player_money += START_BONUS
                player_laps += 1 
                info_text = f"Проходження Старт! +${START_BONUS}"
                player_event_text = f"+{START_BONUS}$ (Старт)" 
                player_event_timer = FPS * 2                     
                player_event_y_offset = 0 # Скидання зміщення
                
                to_del = []
                for prop in list(ghost_timers.keys()):
                    ghost_timers[prop] -= 1
                    if ghost_timers[prop] <= 0:
                        if prop in owned_properties:
                            del owned_properties[prop]
                        if prop in branch_properties:
                            del branch_properties[prop]
                        to_del.append(prop)
                for prop in to_del:
                    del ghost_timers[prop]
                    
            elif step_who == "bot" and bot_active: 
                bot_money += START_BONUS
                bot_laps += 1 
                info_text = f"Бот 1 пройшов Старт! +${START_BONUS}"
                bot_event_text = f"+{START_BONUS}$ (Старт)"      
                bot_event_timer = FPS * 2                        
                bot_event_y_offset = 0 
            
            elif step_who == "bot2" and bot2_active: 
                bot2_money += START_BONUS
                bot2_laps += 1 
                info_text = f"Бот 2 пройшов Старт! +${START_BONUS}"
                bot2_event_text = f"+{START_BONUS}$ (Старт)"      
                bot2_event_timer = FPS * 2     
                bot2_event_y_offset = 0

            elif step_who == "bot3" and bot3_active: 
                bot3_money += START_BONUS
                bot3_laps += 1 
                info_text = f"Бот 3 пройшов Старт! +${START_BONUS}"
                bot3_event_text = f"+{START_BONUS}$ (Старт)"      
                bot3_event_timer = FPS * 2     
                bot3_event_y_offset = 0    
                
            check_immediate_end_conditions()

        if step_who == "player":
            player_pos = new_pos
        elif step_who == "bot":
            bot_pos = new_pos
        elif step_who == "bot2": 
            bot2_pos = new_pos
        elif step_who == "bot3": 
            bot3_pos = new_pos    

        if not self.move_queue:
            last_landed_who = step_who
            on_landed(step_who)
            
            if not awaiting_choice and not game_over:
                check_for_machinations(step_who) 
                if not awaiting_choice and not game_over:
                    current_turn_owner = get_next_active_player(step_who)
                    if current_turn_owner and current_turn_owner != "player":
                        pygame.time.set_timer(pygame.USEREVENT+1, 600)  
                        waiting_for_bot_turn = True 
                    else:
                        waiting_for_bot_turn = False
            
    def enqueue_move(self, steps, who):
        for _ in range(steps):
            self.move_queue.append(who)
        self.last_move_time = pygame.time.get_ticks()
                    
game_controller = GameController()

# ====================================================================
# PART 4/9 — візуалізація: board, players, hud 
# ====================================================================

def draw_branch_icon(rect):
    """Малює іконку 'будиночка' у кутку клітинки."""
    base_w = 14
    base_h = 10
    roof_h = 8
    
    base_rect = pygame.Rect(rect.right - base_w - 4, 
                              rect.bottom - base_h - 4, 
                              base_w, 
                              base_h)
    
    roof_points = [
        (base_rect.left, base_rect.top),
        (base_rect.centerx, base_rect.top - roof_h),
        (base_rect.right, base_rect.top)
    ]
    
    pygame.draw.rect(screen, ORANGE, base_rect)
    pygame.draw.polygon(screen, RED, roof_points)
    pygame.draw.rect(screen, BLACK, base_rect, 1)


def draw_dice_animation(value):
    """Малює великий кубик в центрі екрану під час анімації."""
    dice_size = 100
    dice_rect = pygame.Rect(0, 0, dice_size, dice_size)
    dice_rect.center = (WIDTH // 2, HEIGHT // 2 - 50)
    
    s = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    s.fill((0, 0, 0, 120)) 
    screen.blit(s, (0, 0))

    pygame.draw.rect(screen, WHITE, dice_rect, 0, 10) 
    pygame.draw.rect(screen, BLACK, dice_rect, 3, 10)
    
    num_text = dice_anim_font.render(str(value), True, BLACK)
    num_rect = num_text.get_rect(center=dice_rect.center)
    screen.blit(num_text, num_rect)
    

def draw_board():
    global player_pos, bot_pos, bot2_pos, bot3_pos, flash_cell_index, flash_timer 
    for i, cell_data in enumerate(board):
        name = cell_data[0]
        color_key = cell_data[2] if len(cell_data) > 2 else None
        
        if name == "Махінація":
            color = GOLD
        else:
            color = sector_colors.get(color_key, BLACK) if color_key else BLACK
        
        rect = get_cell_rect(i) 
        
        # GHOST-ФІРМА: Світло-сірий фон
        if name in ghost_timers and owned_properties.get(name) == "player": 
            pygame.draw.rect(screen, (230,230,230), rect)
        else:
            pygame.draw.rect(screen, WHITE, rect)
            
        pygame.draw.rect(screen, GRAY, rect, 2)
        
        # Текст
        words = name.split()
        max_line_width = CELL - 5
        lines = []
        current_line = ""
        
        for word in words:
            test_line = current_line + " " + word if current_line else word
            if font.render(test_line, True, color).get_width() < max_line_width:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word
        lines.append(current_line)
        
        text_start_y = rect.top + 3 
        for line in lines:
            text = font.render(line, True, color)
            screen.blit(text, (rect.left + 2, text_start_y)) 
            text_start_y += 18 
        
        # Ціна
        if len(cell_data) > 1 and cell_data[1] > 0:
            price_text = font.render(f"${cell_data[1]}", True, BLACK)
            screen.blit(price_text, (rect.left + 2, rect.bottom - 20)) 
            
        # Маркер власності
        owner = owned_properties.get(name, None)
        if owner:
            if name in ghost_timers and owned_properties.get(name) == "player":
                mark_color = DARKGRAY
            else:
                mark_color = BLUE if owner == "player" else GREEN if owner == "bot" else RED if owner == "bot2" else YELLOW 
            pygame.draw.circle(screen, mark_color, (rect.right - 10, rect.top + 10), 8) 
            
            if name in branch_properties:
                draw_branch_icon(rect)
                
        # +++ НОВЕ: Анімація Спалаху (Flash) при Купівлі/Крадіжці +++
        if i == flash_cell_index and flash_timer > 0:
            owner = owned_properties.get(name, None)
            
            if flash_timer % 4 < 2: # Миготіння
                 flash_color_to_use = GOLD # Золото для привернення уваги
            else:
                 flash_color_to_use = BLUE if owner == "player" else GREEN if owner == "bot" else RED if owner == "bot2" else YELLOW
                 
            flash_surface = pygame.Surface((CELL, CELL), pygame.SRCALPHA)
            # 100 opacity
            flash_surface.fill(flash_color_to_use + (100,)) 
            screen.blit(flash_surface, (rect.x, rect.y))


def draw_players():
    global player_event_timer, player_event_text, bot_event_timer, bot_event_text, bot2_event_timer, bot2_event_text, bot3_event_timer, bot3_event_text, player_pos, bot_pos, bot2_pos, bot3_pos, current_turn_owner, player_event_y_offset, bot_event_y_offset, bot2_event_y_offset, bot3_event_y_offset 
    
    p_rect = get_cell_rect(player_pos)
    b_rect = get_cell_rect(bot_pos)
    b2_rect = get_cell_rect(bot2_pos)
    b3_rect = get_cell_rect(bot3_pos)
    
    # 1. Гравець (Ліворуч)
    p_center = (p_rect.left + p_rect.width//4, p_rect.top + p_rect.height//2) 
    if current_turn_owner == "player": 
        pygame.draw.circle(screen, BLACK, p_center, CELL//7 - 1, 2)
    pygame.draw.circle(screen, BLUE, p_center, CELL//7 - 3)
    
    if player_event_timer > 0 and player_event_text:
        t_color = GREEN if player_event_text.startswith('+') else (RED if player_event_text.startswith('-') else BLACK)
        t = font.render(player_event_text, True, t_color)
        # +++ АНІМАЦІЯ: Зміщення тексту вгору +++
        screen.blit(t, (p_center[0] - t.get_width()//2, p_center[1] - CELL//2 - 10 + player_event_y_offset)) 

    # 2. Бот 1 (Центр)
    b_color = GREEN if bot_active else DARKGRAY
    b_center = (b_rect.left + b_rect.width//2, b_rect.top + b_rect.height//2) 
    if current_turn_owner == "bot": 
        pygame.draw.circle(screen, BLACK, b_center, CELL//7 - 1, 2)
    pygame.draw.circle(screen, b_color, b_center, CELL//7 - 3)
    
    if bot_event_timer > 0 and bot_event_text:
        t_color = GREEN if bot_event_text.startswith('+') else (RED if bot_event_text.startswith('-') else BLACK)
        t = font.render(bot_event_text, True, t_color)
        # +++ АНІМАЦІЯ: Зміщення тексту вгору +++
        screen.blit(t, (b_center[0] - t.get_width()//2, b_center[1] - CELL//2 - 10 + bot_event_y_offset)) 

    # 3. Бот 2 (Праворуч) 
    b2_color = RED if bot2_active else DARKGRAY
    b2_center = (b2_rect.left + 3*b2_rect.width//4, b2_rect.top + b2_rect.height//2) 
    if current_turn_owner == "bot2": 
        pygame.draw.circle(screen, BLACK, b2_center, CELL//7 - 1, 2)
    pygame.draw.circle(screen, b2_color, b2_center, CELL//7 - 3)
    
    if bot2_event_timer > 0 and bot2_event_text:
        t_color = GREEN if bot2_event_text.startswith('+') else (RED if bot2_event_text.startswith('-') else BLACK)
        t = font.render(bot2_event_text, True, t_color)
        # +++ АНІМАЦІЯ: Зміщення тексту вгору +++
        screen.blit(t, (b2_center[0] - t.get_width()//2, b2_center[1] - CELL//2 - 10 + bot2_event_y_offset))
        
    # 4. Бот 3 (Праворуч)
    b3_color = YELLOW if bot3_active else DARKGRAY
    b3_center = (b3_rect.left + b3_rect.width//2, b3_rect.top + b3_rect.height - 15)
    if current_turn_owner == "bot3":
        pygame.draw.circle(screen, BLACK, b3_center, CELL//7 - 1, 2)
    pygame.draw.circle(screen, b3_color, b3_center, CELL//7 - 3)

    if bot3_event_timer > 0 and bot3_event_text:
        t_color = GREEN if bot3_event_text.startswith('+') else (RED if bot3_event_text.startswith('-') else BLACK)
        t = font.render(bot3_event_text, True, t_color)
        screen.blit(t, (b3_center[0] - t.get_width()//2, b3_center[1] - CELL//2 - 10 + bot3_event_y_offset))
    

def get_property_color_by_name(name):
    """Повертає колір сектору фірми по її назві."""
    for cell_data in board:
        if cell_data[0] == name and len(cell_data) > 2:
            return sector_colors.get(cell_data[2])
    return None

def draw_ownership_grid_block(start_x, start_y, title, prop_list, owner_id): 
    # ... existing draw_ownership_grid_block function ... (omitted for brevity)
    if owner_id == "player":
        owner_color = BLUE
    elif owner_id == "bot":
        owner_color = GREEN
    elif owner_id == "bot2": 
        owner_color = RED
    elif owner_id == "bot3":
        owner_color = YELLOW
    else:
        owner_color = BLACK

    text_y = start_y
    
    title_text = bigfont.render(title, True, owner_color)
    screen.blit(title_text, (start_x, text_y))
    text_y += 30 
    
    current_x = start_x
    
    cell_w = OWNERSHIP_GRID_CELL_SIZE
    cell_h = OWNERSHIP_GRID_ROW_HEIGHT
    
    for i, item in enumerate(prop_list):
        
        if i > 0 and i % OWNERSHIP_GRID_COLS == 0:
            current_x = start_x
            text_y += cell_h + 5 
        
        display_item = item.replace(" (ghost)", "")
        is_branch = display_item in branch_properties and branch_properties[display_item] == owner_id
        is_ghost = display_item in ghost_timers and owned_properties.get(display_item) == owner_id
        
        rect = pygame.Rect(current_x, text_y, cell_w - 5, cell_h)
        prop_color = get_property_color_by_name(display_item)
        
        if is_ghost:
            bg_color = DARKGRAY 
            text_color = WHITE
            pygame.draw.rect(screen, bg_color, rect, 0, 3) 
            pygame.draw.rect(screen, BLACK, rect, 1, 3) 
        elif prop_color:
            bg_color = prop_color 
            text_color = BLACK
            pygame.draw.rect(screen, bg_color, rect, 0, 3) 
            pygame.draw.rect(screen, BLACK, rect, 1, 3) 
        else:
             text_color = owner_color
             
        if item.startswith("Немає"):
            item_text = font.render(item, True, owner_color)
        else:
            text_to_render = display_item
            if is_ghost:
                 text_to_render += f" ({ghost_timers[display_item]})" 
            item_text = font.render(text_to_render, True, text_color)
            
        screen.blit(item_text, (current_x + 3, text_y + 3))

        if is_branch:
            branch_size = 6
            branch_rect = pygame.Rect(current_x + cell_w - 5 - branch_size - 2, 
                                      text_y + 2, 
                                      branch_size, 
                                      branch_size)
            pygame.draw.rect(screen, GOLD, branch_rect)

        current_x += cell_w
        
    return text_y + cell_h + 10


def draw_hud():
    # ... existing draw_hud function ... (omitted for brevity)
    global game_over, player_money, bot_money, bot2_money, bot3_money, WIDTH, HEIGHT, HUD_Y_START, HUD_BLOCK_HEIGHT, INFO_AREA_HEIGHT, info_text, dice_roll, bot_dice_roll, bot2_dice_roll, bot3_dice_roll, bot_active, bot2_active, bot3_active, player_laps, bot_laps, bot2_laps, bot3_laps, machination_selecting

    # 1. ФОН
    hud_area_rect = pygame.Rect(0, HUD_Y_START, WIDTH, HUD_BLOCK_HEIGHT + INFO_AREA_HEIGHT)
    pygame.draw.rect(screen, (240, 240, 240), hud_area_rect)

    # 2. РОЗМЕЖУВАННЯ КОЛОНОК
    left_block_rect = pygame.Rect(0, HUD_Y_START, LEFT_COLUMN_WIDTH, HUD_BLOCK_HEIGHT)
    pygame.draw.rect(screen, WHITE, left_block_rect)
    pygame.draw.rect(screen, DARKGRAY, left_block_rect, 1)

    bot2_block_rect = pygame.Rect(BOT2_COLUMN_START, HUD_Y_START, BOT2_COLUMN_WIDTH, HUD_BLOCK_HEIGHT)
    pygame.draw.rect(screen, WHITE, bot2_block_rect)
    pygame.draw.rect(screen, DARKGRAY, bot2_block_rect, 1)

    tips_block_rect = pygame.Rect(TIPS_BLOCK_START_X, HUD_Y_START, TIPS_BLOCK_WIDTH, HUD_BLOCK_HEIGHT + INFO_AREA_HEIGHT)
    pygame.draw.rect(screen, WHITE, tips_block_rect)
    pygame.draw.rect(screen, DARKGRAY, tips_block_rect, 1)
    
    info_block_rect = pygame.Rect(0, HUD_Y_START + HUD_BLOCK_HEIGHT, LEFT_COLUMN_WIDTH + BOT2_COLUMN_WIDTH + 5, INFO_AREA_HEIGHT)
    pygame.draw.rect(screen, WHITE, info_block_rect)
    pygame.draw.rect(screen, DARKGRAY, info_block_rect, 1)


    # === ЛІВИЙ БЛОК: Гроші та Власність Гравця/Бота 1 ===
    current_y = HUD_CONTENT_START 
    
    player_money_text = bigfont.render(f"Ваш бюджет: ${player_money}", True, BLUE)
    screen.blit(player_money_text, (LEFT_COLUMN_X, current_y)) 
    current_y += 25 
    
    bot_money_text = bigfont.render(f"Бот 1: ${bot_money}", True, GREEN if bot_active else DARKGRAY)
    screen.blit(bot_money_text, (LEFT_COLUMN_X, current_y)) 
    current_y += 25 
    
    bot2_money_text = bigfont.render(f"Бот 2: ${bot2_money}", True, RED if bot2_active else DARKGRAY) 
    screen.blit(bot2_money_text, (LEFT_COLUMN_X, current_y)) 
    current_y += 25

    bot3_money_text = bigfont.render(f"Бот 3: ${bot3_money}", True, YELLOW if bot3_active else DARKGRAY)
    screen.blit(bot3_money_text, (LEFT_COLUMN_X, current_y))
    current_y += 25

    
    player_props = [k for k,v in owned_properties.items() if v=="player"]
    bot_props = [k for k,v in owned_properties.items() if v=="bot"] 
    bot2_props = [k for k,v in owned_properties.items() if v=="bot2"]
    bot3_props = [k for k,v in owned_properties.items() if v=="bot3"]
    
    owned_str_player_list = player_props if player_props else ["Немає"]
    owned_str_bot_list = bot_props if bot_props else ["Немає"]
    owned_str_bot2_list = bot2_props if bot2_props else ["Немає"]
    owned_str_bot3_list = bot3_props if bot3_props else ["Немає"]

    current_y = draw_ownership_grid_block(OWNERSHIP_GRID_START_X, 
                                     current_y, 
                                     "Власність:", 
                                     owned_str_player_list, 
                                     "player")
    
    current_y = draw_ownership_grid_block(OWNERSHIP_GRID_START_X, 
                                     current_y, 
                                     "Власність Бота 1:", 
                                     owned_str_bot_list, 
                                     "bot")


    # === ЦЕНТРАЛЬНИЙ БЛОК: Власність Бота 2 === 
    bot2_y = HUD_CONTENT_START + 5 
    
    bot2_y = draw_ownership_grid_block(BOT2_GRID_START_X, 
                                     bot2_y, 
                                     "Власність Бота 2:", 
                                     owned_str_bot2_list, 
                                     "bot2")

    bot3_y = bot2_y  # або bot2_y + 5
    bot3_y = draw_ownership_grid_block(BOT2_GRID_START_X, 
                                    bot3_y, 
                                    "Власність Бота 3:", 
                                    owned_str_bot3_list, 
                                    "bot3")

    
    # === НИЖНІЙ ІНФОРМАЦІЙНИЙ БЛОК (СПІЛЬНИЙ) ===
    INFO_BLOCK_START_Y = HUD_Y_START + HUD_BLOCK_HEIGHT + 5
    
    info_render = bigfont.render(info_text, True, RED if info_text.startswith("!") else (GOLD if info_text.startswith("Махінація") else BLACK))
    screen.blit(info_render, (LEFT_COLUMN_X, INFO_BLOCK_START_Y)) 
    
    dice_render = font.render(f"Випало: {dice_roll}", True, BLUE)
    bot_dice_render = font.render(f"Випало Боту 1: {bot_dice_roll}", True, GREEN)
    bot2_dice_render = font.render(f"Випало Боту 2: {bot2_dice_roll}", True, RED)
    bot3_dice_render = font.render(f"Випало Боту 3: {bot3_dice_roll}", True, YELLOW)

    
    screen.blit(dice_render, (LEFT_COLUMN_X, INFO_BLOCK_START_Y + 30)) 
    screen.blit(bot_dice_render, (LEFT_COLUMN_X + 150, INFO_BLOCK_START_Y + 30)) 
    screen.blit(bot2_dice_render, (BOT2_COLUMN_START + 10, INFO_BLOCK_START_Y + 30))
    screen.blit(bot3_dice_render, (BOT2_COLUMN_START + 10, INFO_BLOCK_START_Y + 50))
    
    laps_render = font.render(f"Лічильник кіл: Ви {player_laps} | Бот 1 {bot_laps} | Бот 2 {bot2_laps} | Бот 3 {bot3_laps}", True, DARKGRAY) 
    screen.blit(laps_render, (LEFT_COLUMN_X, INFO_BLOCK_START_Y + 75)) 


    # === ПРАВИЙ БЛОК: Підказки та Події ===
    TIPS_LEFT = TIPS_BLOCK_START_X + 5 
    TIPS_Y_START = HUD_CONTENT_START
    LINE_HEIGHT = 25 
    
    tips_events_list = [
        "ПІДКАЗКИ:",
        "------------------",
        f"1. SPACE — кинути кубик", 
        f"2. Y/N — купити/пропустити", 
        f"3. ENTER/N — ставка/філія",
        "",
        "ОСТАННІ ПОДІЇ:", 
        "------------------", 
        f"Ваш: {player_event_text}", 
        f"Бота 1: {bot_event_text}", 
        f"Бота 2: {bot2_event_text}",
        f"Бота 3: {bot3_event_text}"
    ] 
    
    if machination_selecting:
        tips_events_list[2] = "1. Вкрасти Фірму (33% / -100$)"
        tips_events_list[3] = "2. Вкрасти з Банку (33% / -200$)"
        tips_events_list[4] = "3. Вкрасти у Гравця (33% / -200$)"
    
    for i, t in enumerate(tips_events_list):
        f = bigfont if i == 0 or i == 6 else font 
        screen.blit(f.render(t, True, BLACK), (TIPS_LEFT, TIPS_Y_START + LINE_HEIGHT * i)) 

    # --- ФІНАЛЬНИЙ ТЕКСТ (Центрований) ---
    if game_over:
        final_message = ""
        color = BLACK
        
        active_players = sum([1 for p in ["player", "bot", "bot2", "bot3"] if (p=="player" and player_money > PLAYER_BANKRUPT_LIMIT) or (p=="bot" and bot_active) or (p=="bot2" and bot2_active) or (p=="bot3" and bot3_active)])

        if player_money >= WIN_MONEY or (active_players == 1 and player_money > PLAYER_BANKRUPT_LIMIT):
             final_message = "ВИ ПЕРЕМОГЛИ!"
             color = GREEN
        elif bot_money >= WIN_MONEY or (active_players == 1 and bot_active):
             final_message = "БОТ 1 ПЕРЕМІГ!"
             color = RED
        elif bot2_money >= WIN_MONEY or (active_players == 1 and bot2_active): 
             final_message = "БОТ 2 ПЕРЕМІГ!"
             color = RED
        elif bot3_money >= WIN_MONEY or (active_players == 1 and bot3_active): 
             final_message = "БОТ 3 ПЕРЕМІГ!"
             color = RED     
        elif player_money <= PLAYER_BANKRUPT_LIMIT:
             final_message = "ВИ ПРОГРАЛИ!"
             color = RED
             
        if final_message:
            final_text = game_over_font.render(final_message, True, color)
            text_rect = final_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            
            s = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            s.fill((0, 0, 0, 100)) 
            screen.blit(s, (0, 0))
            
            screen.blit(final_text, text_rect)

# ====================================================================
# PART 5/9 — економічна логіка
# ====================================================================
# ... (Functions from PART 5 are unchanged: find_cell_by_name, count_color_total, count_color_owned, is_monopoly, rent_multiplier_for, liquidate_assets) ...

def find_cell_by_name(name):
    """Пошук клітинки по імені."""
    for cell in board:
        if cell[0] == name:
            return cell
    return None

def count_color_total(color):
    """Рахує, скільки фірм певного кольору є на дошці."""
    return sum(1 for cell in board if len(cell) > 2 and cell[2] == color)

def count_color_owned(owner, color):
    """Рахує, скільки фірм певного кольору належить гравцю/боту/боту2."""
    return sum(1 for cell in board if len(cell) > 2 and cell[2] == color and owned_properties.get(cell[0]) == owner)

def is_monopoly(owner, color):
    """Перевіряє, чи має гравець/бот/бот2 монополію (всі фірми групи)."""
    if color is None: return False
    return count_color_owned(owner, color) == count_color_total(color)

def rent_multiplier_for(owner, color, cell_name):
    """Визначає множник ренти: 1.0 - монополія, 0.5 - інше, 2.0 - з філією."""
    
    if cell_name in branch_properties and branch_properties[cell_name] == owner:
        return RENT_MULTIPLIER_WITH_BRANCH
        
    if is_monopoly(owner, color):
        return 1.0  
    
    if count_color_owned(owner, color) > 0:
        return 0.5 
        
    return 0.25 

def liquidate_assets(bankrupt_player, target):
    """
    Ліквідує або передає всі активи гравця-банкрута.
    """
    global owned_properties, branch_properties, ghost_timers

    props_to_clear = [k for k, v in list(owned_properties.items()) if v == bankrupt_player]

    for prop_name in props_to_clear:
        if prop_name in branch_properties:
            del branch_properties[prop_name]
        
        if prop_name in ghost_timers:
            del ghost_timers[prop_name]

        if target == "bank":
            if prop_name in owned_properties:
                del owned_properties[prop_name] 
        elif target in ["player", "bot", "bot2", "bot3"]:
            owned_properties[prop_name] = target


def sell_property(owner, prop_name):
    """Продає фірму банку за половину її вартості (використовується для покриття боргу)."""
    global owned_properties, branch_properties, ghost_timers, player_money, bot_money, bot2_money, bot3_money, info_text, player_event_text, player_event_timer, bot_event_text, bot_event_timer, bot2_event_text, bot2_event_timer, bot3_event_text, bot3_event_timer, FPS, player_event_y_offset, bot_event_y_offset, bot2_event_y_offset, bot3_y_offset

    cell = find_cell_by_name(prop_name)
    if not cell or len(cell) < 2 or cell[1] == 0:
        return 0 
    
    price = cell[1] // 2 
    
    if prop_name in branch_properties:
        del branch_properties[prop_name]

    if prop_name in ghost_timers:
        del ghost_timers[prop_name]
        
    if prop_name in owned_properties:
        del owned_properties[prop_name]
        
    if owner == "player":
        player_money += price
    elif owner == "bot":
        bot_money += price
    elif owner == "bot2":
        bot2_money += price
    elif owner == "bot3":
        bot3_money += price   

    payer_str = "Ви" if owner == "player" else "Бот 1" if owner == "bot" else "Бот 2" if owner == "bot2" else "Бот 3"
    info_text = f"{payer_str} продав {prop_name} за {price}$ для покриття боргу."
    
    if owner == "player": 
        player_event_text = f"+{price}$ (Продаж)"
        player_event_timer = FPS * 2
        player_event_y_offset = 0
    if owner == "bot": 
        bot_event_text = f"+{price}$ (Продаж)"
        bot_event_timer = FPS * 2
        bot_event_y_offset = 0
    if owner == "bot2": 
        bot2_event_text = f"+{price}$ (Продаж)"
        bot2_event_timer = FPS * 2
        bot2_event_y_offset = 0
    if owner == "bot3": 
        bot3_event_text = f"+{price}$ (Продаж)"
        bot3_event_timer = FPS * 2
        bot3_event_y_offset = 0    
        
    return price

def pay(payer, payee, amount):
    global player_money, bot_money, bot2_money, bot3_money, info_text, player_event_text, player_event_timer, bot_event_text, bot_event_timer, bot2_event_text, bot2_event_timer, bot3_event_text, bot3_event_timer, game_over, bot_active, bot2_active, bot3_active, player_event_y_offset, bot_event_y_offset, bot2_event_y_offset, bot3_event_y_offset
    
    payee_is_bank = payee == "bank" or (payee == "bot" and not bot_active) or (payee == "bot2" and not bot2_active) or (payee == "bot3" and not bot3_active)

    if payer == payee: 
        return

    amount_to_pay = amount 

    if payer in ["player", "bot", "bot2", "bot3"]:
        
        if payer == "player":
            payer_limit = PLAYER_BANKRUPT_LIMIT
            payer_money_ref = player_money
        elif payer == "bot":
            payer_limit = BOT_BANKRUPT_LIMIT
            payer_money_ref = bot_money
        elif payer == "bot2":
            payer_limit = BOT2_BANKRUPT_LIMIT
            payer_money_ref = bot2_money
        elif payer == "bot3":
            payer_limit = BOT3_BANKRUPT_LIMIT
            payer_money_ref = bot3_money
    

        # --- ЛОГІКА ПРИМУСОВОГО ПРОДАЖУ МАЙНА ---
        if payer_money_ref - amount < payer_limit:
            
            while payer_money_ref - amount < payer_limit:
                
                props_to_sell = [k for k, v in list(owned_properties.items()) if v == payer]

                if not props_to_sell:
                    amount_to_pay = payer_money_ref - payer_limit
                    if amount_to_pay < 0: amount_to_pay = 0

                    if payer == "player":
                        player_money = payer_limit
                    elif payer == "bot":
                        bot_money = payer_limit
                        bot_active = False
                    elif payer == "bot2":
                        bot2_money = payer_limit
                        bot2_active = False
                    elif payer == "bot3":
                        bot3_money = payer_limit
                        bot3_active = False    
                        
                    if payee_is_bank:
                        liquidate_assets(payer, "bank")
                    elif payee in ["player", "bot", "bot2", "bot3"]:
                        liquidate_assets(payer, payee)
                    
                    check_immediate_end_conditions()

                    payer_str = "Ви" if payer == "player" else "Бот 1" if payer == "bot" else "Бот 2" if payer == "bot2" else "Бот 3"
                    info_text = f"!Повний платіж неможливий! {payer_str} заплатили лише {amount_to_pay}$ і програли/вибули!"
                    
                    if payer == "player": player_event_text = f"Поразка: -{amount_to_pay}$"; player_event_timer = FPS * 2; player_event_y_offset = 0
                    if payer == "bot": bot_event_text = f"Вибуття: -{amount_to_pay}$"; bot_event_timer = FPS * 2; bot_event_y_offset = 0
                    if payer == "bot2": bot2_event_text = f"Вибуття: -{amount_to_pay}$"; bot2_event_timer = FPS * 2; bot2_event_y_offset = 0
                    if payer == "bot3": bot3_event_text = f"Вибуття: -{amount_to_pay}$"; bot3_event_timer = FPS * 2; bot3_event_y_offset = 0

                    if payee == "player":
                        player_money += amount_to_pay
                    elif payee == "bot" and bot_active:
                        bot_money += amount_to_pay
                    elif payee == "bot2" and bot2_active:
                        bot2_money += amount_to_pay
                    elif payee == "bot3" and bot3_active:
                        bot3_money += amount_to_pay    

                    return 

                prop_to_sell = random.choice(props_to_sell)
                sell_property(payer, prop_to_sell)

                if payer == "player": payer_money_ref = player_money
                elif payer == "bot": payer_money_ref = bot_money
                elif payer == "bot2": payer_money_ref = bot2_money
                elif payer == "bot3": payer_money_ref = bot3_money

        # Здійснення повного платежу
        if payer == "player":
            player_money -= amount_to_pay
        elif payer == "bot":
            bot_money -= amount_to_pay
        elif payer == "bot2":
            bot2_money -= amount_to_pay
        elif payer == "bot3":
            bot3_money -= amount_to_pay    
            
    # --- Додавання грошей одержувачу ---
    if payee == "player":
        player_money += amount_to_pay
    elif payee == "bot" and bot_active:
        bot_money += amount_to_pay
    elif payee == "bot2" and bot2_active:
        bot2_money += amount_to_pay
    elif payee == "bot3" and bot3_active:
        bot3_money += amount_to_pay    

    payer_str = "Ви" if payer == "player" else "Бот 1" if payer == "bot" else "Бот 2" if payer == "bot2" else "Бот 3" if payer == "bot3" else "банк"
    payee_str = "вас" if payee == "player" else "бота 1" if payee == "bot" else "бота 2" if payee == "bot2" else "бота 3" if payee == "bot3" else "банк"
    
    if payer != "bank" and payee != "bank":
        info_text = f"{payer_str} заплатили {amount_to_pay}$ → {payee_str}"
    elif payer == "bank": 
        info_text = f"{payee_str} отримали {amount_to_pay}$ ← банк"
    
    # Оновлення анімації спливаючого тексту
    if payer == "player": 
        player_event_text = f"-{amount_to_pay}$ → {payee_str}"
        player_event_timer = FPS * 2
        player_event_y_offset = 0
    if payee == "player": 
        player_event_text = f"+{amount_to_pay}$ ← {payer_str}"
        player_event_timer = FPS * 2
        player_event_y_offset = 0
        
    if payer == "bot": 
        bot_event_text = f"-{amount_to_pay}$ → {payee_str}"
        bot_event_timer = FPS * 2
        bot_event_y_offset = 0
    if payee == "bot": 
        bot_event_text = f"+{amount_to_pay}$ ← {payer_str}"
        bot_event_timer = FPS * 2
        bot_event_y_offset = 0
        
    if payer == "bot2": 
        bot2_event_text = f"-{amount_to_pay}$ → {payee_str}"
        bot2_event_timer = FPS * 2
        bot2_event_y_offset = 0
    if payee == "bot2": 
        bot2_event_text = f"+{amount_to_pay}$ ← {payer_str}"
        bot2_event_timer = FPS * 2
        bot2_event_y_offset = 0

    if payer == "bot3": 
        bot3_event_text = f"-{amount_to_pay}$ → {payee_str}"
        bot3_event_timer = FPS * 2
        bot3_event_y_offset = 0
    if payee == "bot3": 
        bot3_event_text = f"+{amount_to_pay}$ ← {payer_str}"
        bot3_event_timer = FPS * 2
        bot3_event_y_offset = 0    
    
    check_immediate_end_conditions()

def apply_tax(owner):
    """Обробляє податок. Використовує pay() для безпечного списання."""
    global info_text, player_event_text, player_event_timer, bot_event_text, bot_event_timer, bot2_event_text, bot2_event_timer, bot3_event_text, bot3_event_timer, player_event_y_offset, bot_event_y_offset, bot2_event_y_offset, bot3_event_y_offset
    
    count = sum(1 for o in owned_properties.values() if o == owner)
    total_tax = 50 * count
    
    owner_str = "Ви" if owner == "player" else "Бот 1" if owner == "bot" else "Бот 2" if owner == "bot2" else "Бот 3"

    if total_tax > 0:
       info_text = f"{owner_str}: Податкова. Сплата {total_tax}$ (за {count} фірм)"
       pay(owner, "bank", total_tax)
    else:
       info_text = f"{owner_str}: Податкова. Нічого сплачувати (0 фірм)."
       if owner == "player":
          player_event_text = "Податкова: +0$"; player_event_timer = FPS * 2; player_event_y_offset = 0
       elif owner == "bot":
          bot_event_text = "Податкова: +0$"; bot_event_timer = FPS * 2; bot_event_y_offset = 0
       elif owner == "bot2":
          bot2_event_text = "Податкова: +0$"; bot2_event_timer = FPS * 2; bot2_event_y_offset = 0
       else:  # bot3
          bot3_event_text = "Податкова: +0$"; bot3_event_timer = FPS * 2; bot3_event_y_offset = 0

    return -total_tax

def process_event_for(owner, event):
    global info_text, bot_event_text, bot_event_timer, bot2_event_text, bot2_event_timer, bot3_event_text, bot3_event_timer, player_money, bot_money, bot2_money, bot3_money, owned_properties, player_event_text, player_event_timer, game_over, player_pos, bot_pos, bot2_pos, bot3_pos, bot_active, bot2_active, bot3_active, player_event_y_offset, bot_event_y_offset, bot2_event_y_offset, bot3_event_y_offset 
    
    text, amount, special = event
    owner_str = "Ви" if owner == "player" else "Бот 1" if owner == "bot" else "Бот 2" if owner == "bot2" else "Бот 3"
    
    if special is None:
        if amount is not None:
            info_text = f"{owner_str}: {text}: {'+' if amount>=0 else ''}{amount}$"
            if amount > 0:
                pay("bank", owner, amount)
            else:
                pay(owner, "bank", abs(amount))

    elif special in ["goto_start", "goto_jail", "goto_jail_no_fee", "goto_buticoff", "goto_lubobud", "goto_cosmobay", "goto_monofarm", "goto_uexpress"]:
        target_name = "Старт"
        if special == "goto_jail" or special == "goto_jail_no_fee": target_name = "В'язниця"
        elif special == "goto_buticoff": target_name = "Бутікофф"
        elif special == "goto_lubobud": target_name = "Любобуд"
        elif special == "goto_cosmobay": target_name = "Космобай"
        elif special == "goto_monofarm": target_name = "Монофарм"
        elif special == "goto_uexpress": target_name = "Юекспресс"
        
        target_pos = next(i for i, c in enumerate(board) if c[0] == target_name)
        
        current_pos_ref = player_pos if owner == "player" else bot_pos if owner == "bot" else bot2_pos if owner == "bot2" else bot3_pos
        steps = (target_pos - current_pos_ref) % BOARD_SIZE
        if steps == 0: steps = BOARD_SIZE 
        
        if owner == "player":
             game_controller.enqueue_move(steps, "player")
        elif owner == "bot":
             game_controller.enqueue_move(steps, "bot")
        elif owner == "bot2": 
             game_controller.enqueue_move(steps, "bot2")
        elif owner == "bot3": 
             game_controller.enqueue_move(steps, "bot3")     
             
        info_text = f"{owner_str}: {text}. Рух до {target_name}."
        if special == "goto_jail" and amount is not None:
             info_text = f"{owner_str}: {text}. Рух до В'язниці. Штраф {amount}$"
             pay(owner, "bank", abs(amount))

        global awaiting_choice, current_cell, casino_selecting
        global buying_branch_selecting, machination_selecting
        awaiting_choice = False
        current_cell = None
        casino_selecting = False
        buying_branch_selecting = False
        machination_selecting = False
        return 

    elif special == "repair_all_branches":
        count = sum(1 for owner_ in branch_properties.values() if owner_ == owner)
        cost = 100 * count
        info_text = f"{owner_str}: {text}: {cost}$ ({count} філій)"
        if cost > 0:
            pay(owner, "bank", cost)
        
    elif special == "repair_all_firms":
        count = sum(1 for owner_ in owned_properties.values() if owner_ == owner)
        cost = 75 * count
        info_text = f"{owner_str}: {text}: {cost}$ ({count} фірм)"
        if cost > 0:
            pay(owner, "bank", cost)


    if owner == "player":
        player_event_text = info_text; player_event_timer = FPS * 2; player_event_y_offset = 0
    elif owner == "bot":
        bot_event_text = info_text; bot_event_timer = FPS * 2; bot_event_y_offset = 0
    elif owner == "bot2": 
        bot2_event_text = info_text; bot2_event_timer = FPS * 2; bot2_event_y_offset = 0
    elif owner == "bot3": 
        bot3_event_text = info_text; bot3_event_timer = FPS * 2; bot3_event_y_offset = 0    
        
    check_immediate_end_conditions()


# ====================================================================
# PART 6/9 — рух, обробка клітинок 
# ====================================================================
def on_landed(owner):
    global info_text, awaiting_choice, current_cell, casino_selecting, bot_event_text, bot2_event_text, bot3_event_text, bot_event_timer, bot2_event_timer, bot3_event_timer, player_money, bot_money, bot2_money, bot3_money, player_event_text, player_event_timer, game_over, buying_branch_selecting, player_pos, bot_pos, bot2_pos, bot3_pos, machination_selecting, player_event_y_offset, bot_event_y_offset, bot2_event_y_offset, bot3_event_y_offset

    if game_over: return 
    
    pos = player_pos if owner == "player" else (bot_pos if owner == "bot" else (bot2_pos if owner == "bot2" else bot3_pos))
    cell = board[pos]
    name = cell[0]
    price = cell[1]
    color = cell[2] if len(cell)>2 else None
    
    owner_str = "Ви" if owner == "player" else ("Бот 1" if owner == "bot" else ("Бот 2" if owner == "bot2" else "Бот 3"))
    
    # 1. Рента
    if price > 0 and name in owned_properties and owned_properties[name] != owner:
        owner_of_prop = owned_properties[name]
        
        mult = rent_multiplier_for(owner_of_prop, color, name)
        rent = max(1, int(price * mult)) 
        
        if name in ghost_timers and owned_properties.get(name) == "player": 
            rent_ghost = max(1, int(rent * 0.25))
            info_text_ghost = " (Ghost: рента зменшена)"
            rent = rent_ghost
        else:
            info_text_ghost = ""
        
        if name in branch_properties:
            info_text = f"{owner_str}: Оплатіть ренту {rent}$ (Філія!){info_text_ghost}"
        elif mult == 1.0:
            info_text = f"{owner_str}: Оплатіть повну ренту {rent}$ (Монополія {color}!){info_text_ghost}"
        else:
            info_text = f"{owner_str}: Оплатіть ренту {rent}$ (група {color}!){info_text_ghost}"

        # pay() оновлює event_text та y_offset
        pay(owner, owner_of_prop, rent) 
        return

    # 2. Власність (Купівля філії)
    if price > 0 and name in owned_properties and owned_properties[name] == owner:
        
        branch_price = price * 2
        
        if is_monopoly(owner, color) and name not in branch_properties and name not in ghost_timers:
            if owner == "player":
                awaiting_choice = True
                buying_branch_selecting = True
                current_cell = cell
                info_text = f"Ви на своїй фірмі ({name}) з Монополією. Купити Філію за {branch_price}$? (Enter/N)"
                player_event_text = f"Філія? ({branch_price}$)"
                player_event_y_offset = 0
                return
            else:
            # --- Підтримка bot / bot2 / bot3 ---
                current_bot_money  = (bot_money  if owner == "bot"  else
                                  bot2_money if owner == "bot2" else
                                  bot3_money)
                current_bot_active = (bot_active  if owner == "bot"  else
                                  bot2_active if owner == "bot2" else
                                  bot3_active)
                current_bot_limit  = (BOT_BANKRUPT_LIMIT  if owner == "bot"  else
                                  BOT2_BANKRUPT_LIMIT if owner == "bot2" else
                                  BOT3_BANKRUPT_LIMIT)

            if current_bot_active and current_bot_money - branch_price >= current_bot_limit and random.random() < 0.7 and name not in ghost_timers:
                bot_buy_branch(name, owner)
            else:
                info_text = f"{owner_str} пропустив купівлю Філії на {name}."
                if owner == "bot":
                    bot_event_text = "Пропуск Філії"; bot_event_timer = FPS * 2; bot_event_y_offset = 0
                elif owner == "bot2":
                    bot2_event_text = "Пропуск Філії"; bot2_event_timer = FPS * 2; bot2_event_y_offset = 0
                else:  # bot3
                    bot3_event_text = "Пропуск Філії"; bot3_event_timer = FPS * 2; bot3_event_y_offset = 0
                return
        
        info_text = f"{owner_str} на своїй фірмі ({name})."
        if owner == "player": player_event_text = "Власність: +0$"; player_event_timer = FPS * 2; player_event_y_offset = 0
        elif owner == "bot": bot_event_text = "Власність: +0$"; bot_event_timer = FPS * 2; bot_event_y_offset = 0
        elif owner == "bot2": bot2_event_text = "Власність: +0$"; bot2_event_timer = FPS * 2; bot2_event_y_offset = 0
        else: bot3_event_text = "Власність: +0$"; bot3_event_timer = FPS * 2; bot3_event_y_offset = 0 
        return

    # 3. Інші клітинки
    if name == "Бюджет" or name == "Шанс":
        event_list = budget_events if name == "Бюджет" else chance_events
        event = random.choice(event_list)
        process_event_for(owner, event)
        return
    elif name == "Податкова":
        apply_tax(owner)
        return
    elif name == "В'язниця":
        pledge_amount = 100 
        info_text = f"{owner_str}: В'язниця! Залог: -{pledge_amount}$"
        pay(owner, "bank", pledge_amount)
        return
    elif name == "Старт":
        if f"+{START_BONUS}" not in info_text:
            info_text = f"{owner_str}: Зупинка на Старті! (бонус вже зараховано)" 
            if owner == "player": player_event_text = "Зупинка на Старті"; player_event_timer = FPS * 2; player_event_y_offset = 0
            elif owner == "bot":  bot_event_text  = "Зупинка на Старті"; bot_event_timer  = FPS * 2; bot_event_y_offset  = 0
            elif owner == "bot2": bot2_event_text = "Зупинка на Старті"; bot2_event_timer = FPS * 2; bot2_event_y_offset = 0
            else: bot3_event_text = "Зупинка на Старті"; bot3_event_timer = FPS * 2; bot3_event_y_offset = 0
        check_immediate_end_conditions()
        return
    elif name == "Казино":
        if owner == "player":
            awaiting_choice = True
            casino_selecting = True
            current_cell = cell
            info_text = f"Казино: зробити ставку {CASINO_BET}$? (Enter/N)"
            player_event_text = "Казино (Enter)"; player_event_timer = FPS * 2; player_event_y_offset = 0
        else:
            current_bot_money  = bot_money  if owner == "bot"  else (bot2_money  if owner == "bot2"  else bot3_money)
            current_bot_limit  = BOT_BANKRUPT_LIMIT if owner == "bot" else (BOT2_BANKRUPT_LIMIT if owner == "bot2" else BOT3_BANKRUPT_LIMIT)
            current_bot_active = bot_active if owner == "bot" else (bot2_active if owner == "bot2" else bot3_active) 
            
            if current_bot_active and current_bot_money - CASINO_BET >= current_bot_limit and random.random() < 0.6:
                bot_play_casino(owner)
            else:
                if owner == "bot":   bot_event_text  = "Пропуск казино"; bot_event_timer  = FPS * 2; bot_event_y_offset  = 0
                elif owner == "bot2": bot2_event_text = "Пропуск казино"; bot2_event_timer = FPS * 2; bot2_event_y_offset = 0
                else: bot3_event_text = "Пропуск казино"; bot3_event_timer = FPS * 2; bot3_event_y_offset = 0 
        return
        
    elif name == "Махінація":
        if owner == "player":
            awaiting_choice = True
            machination_selecting = True
            current_cell = cell
            info_text = "Махінація! Оберіть: (1) Фірма (2) Банк (3) Гравець"
            player_event_text = "Махінація (1,2,3)"; player_event_y_offset = 0
        else:
            bot_choice = random.randint(1, 3)
            perform_choice_machination(owner, bot_choice)
        return

    # 4. Купівля
    if price > 0 and name not in owned_properties:
        if owner == "player":
            awaiting_choice = True
            current_cell = cell
            info_text = f"Купити {name} за ${price}? (Y/N)"
            player_event_text = f"Купити? ({price}$)"
            player_event_y_offset = 0
            return
        else:
            current_bot_money  = bot_money  if owner == "bot"  else (bot2_money  if owner == "bot2"  else bot3_money)
            current_bot_limit  = BOT_BANKRUPT_LIMIT if owner == "bot" else (BOT2_BANKRUPT_LIMIT if owner == "bot2" else BOT3_BANKRUPT_LIMIT)
            current_bot_active = bot_active if owner == "bot" else (bot2_active if owner == "bot2" else bot3_active) 
            
            if current_bot_active and current_bot_money - price >= current_bot_limit:
                prob = 0.6 if current_bot_money > price * 1.2 else 0.35
                owned_same_color = count_color_owned(owner, color) if color else 0
                if owned_same_color >= 1:
                    prob += 0.25
                if random.random() < prob:
                    bot_buy_property(name, price, owner)
                    return
            info_text = f"{owner_str} пропустив купівлю {name}"
            if owner == "bot": bot_event_text = "Пропуск купівлі"; bot_event_timer = FPS * 2; bot_event_y_offset = 0
            elif owner == "bot2": bot2_event_text = "Пропуск купівлі"; bot2_event_timer = FPS * 2; bot2_event_y_offset = 0
            else: bot3_event_text = "Пропуск купівлі"; bot3_event_timer = FPS * 2; bot3_event_y_offset = 0
            return

    info_text = f"{owner_str}: Нічого особливого."
    if owner == "player": player_event_text = "Нічого особливого"; player_event_timer = FPS * 2; player_event_y_offset = 0
    elif owner == "bot": bot_event_text = "Нічого особливого"; bot_event_timer = FPS * 2; bot_event_y_offset = 0
    elif owner == "bot2": bot2_event_text = "Нічого особливого"; bot2_event_timer = FPS * 2; bot2_event_y_offset = 0
    else: bot3_event_text = "Нічого особливого"; bot3_event_timer = FPS * 2; bot3_event_y_offset = 0 


def process_branch_buy(owner, cell_name):
    global player_money, bot_money, bot2_money, bot3_money, branch_properties, info_text, player_event_text, bot_event_text, bot2_event_text, bot3_event_text, player_event_timer, bot_event_timer, bot2_event_timer, bot3_event_timer, game_over, bot_active, bot2_active, bot3_active, player_event_y_offset, bot_event_y_offset, bot2_event_y_offset, bot3_event_y_offset, flash_cell_index, flash_timer 

    cell = find_cell_by_name(cell_name)
    if not cell or len(cell) < 2 or cell[1] <= 0:
         return
    
    branch_price = cell[1] * 2
    owner_str = "Ви" if owner == "player" else ("Бот 1" if owner == "bot" else ("Бот 2" if owner == "bot2" else "Бот 3"))
    
    current_money = (player_money if owner == "player" else bot_money if owner == "bot" else bot2_money if owner == "bot2" else bot3_money)
    limit = (PLAYER_BANKRUPT_LIMIT if owner == "player" else BOT_BANKRUPT_LIMIT if owner == "bot" else BOT2_BANKRUPT_LIMIT if owner == "bot2" else BOT3_BANKRUPT_LIMIT)

    if current_money - branch_price < limit:
        info_text = f"{owner_str}: Недостатньо грошей для купівлі Філії!"
        if owner == "player": player_event_text = "Недостатньо коштів"
        elif owner == "bot":  bot_event_text = "Недостатньо коштів"
        elif owner == "bot2": bot2_event_text = "Недостатньо коштів"
        else: bot3_event_text = "Недостатньо коштів"
    else:
        pay(owner, "bank", branch_price)
        branch_properties[cell_name] = owner
        info_text = f"{owner_str} купили Філію на {cell_name} за ${branch_price}"
        
        # Встановлення анімації спалаху
        current_pos = (player_pos if owner == "player" else bot_pos if owner == "bot" else bot2_pos if owner == "bot2" else bot3_pos)
        flash_cell_index = current_pos
        flash_timer = FLASH_DURATION_FRAMES
        
        if owner == "player": player_event_text = f"Купівля Філії: -{branch_price}$"
        elif owner == "bot":  bot_event_text  = f"Купівля Філії: -{branch_price}$"
        elif owner == "bot2": bot2_event_text = f"Купівля Філії: -{branch_price}$"
        else: bot3_event_text = f"Купівля Філії: -{branch_price}$"

    if owner == "player": player_event_timer = FPS * 2; player_event_y_offset = 0
    elif owner == "bot":  bot_event_timer  = FPS * 2; bot_event_y_offset  = 0
    elif owner == "bot2": bot2_event_timer = FPS * 2; bot2_event_y_offset = 0
    else: bot3_event_timer = FPS * 2; bot3_event_y_offset = 0 
        
    check_immediate_end_conditions()

def bot_buy_branch(cell_name, owner):
    """Логіка купівлі філії ботом 1 або 2 або 3"""
    process_branch_buy(owner, cell_name)

# ====================================================================
# PART 7/9 — бот-інтелект, рух, анімація 
# ====================================================================

def perform_choice_machination(owner, choice):
    global info_text, player_event_text, player_event_timer, bot_event_text, bot_event_timer, bot2_event_text, bot2_event_timer, bot3_event_text, bot3_event_timer, player_event_y_offset, bot_event_y_offset, bot2_event_y_offset, bot3_event_y_offset, flash_cell_index, flash_timer
    
    owner_str = "Ви" if owner == "player" else ("Бот 1" if owner == "bot" else ("Бот 2" if owner == "bot2" else "Бот 3"))
    opponents = [p for p in ["player", "bot", "bot2", "bot3"] if p != owner and ((p == "player" and player_money > PLAYER_BANKRUPT_LIMIT) or (p == "bot" and bot_active) or (p == "bot2" and bot2_active) or (p == "bot3" and bot3_active))]
    
    if choice == 1: # 1. Вкрасти Фірму
        target_props = []
        if opponents:
            for op in opponents:
                target_props.extend([k for k,v in owned_properties.items() if v == op and k not in branch_properties and k not in ghost_timers])
        
        if not target_props:
            info_text = f"Махінація ({owner_str}): Немає фірм для крадіжки!"
        else:
            if random.random() < 0.33:
                prop_to_steal = random.choice(target_props)
                original_owner_str = "вас" if owned_properties[prop_to_steal] == "player" else "бота 1" if owned_properties[prop_to_steal] == "bot" else "бота 2" if owned_properties[prop_to_steal] == "bot2" else "бота 3"
                
                owned_properties[prop_to_steal] = owner 
                info_text = f"Махінація УСПІХ! {owner_str} вкрали {prop_to_steal} у {original_owner_str}!"
                
                flash_cell_index = get_cell_index_by_name(prop_to_steal)
                flash_timer = FLASH_DURATION_FRAMES * 2
                
            else:
                info_text = f"Махінація ПРОВАЛ! {owner_str} не змогли вкрасти фірму."
    
    elif choice == 2: # 2. Вкрасти у Банку
        if random.random() < 0.33:
            amount = random.randint(100, 500)
            pay("bank", owner, amount)
            info_text = f"Махінація УСПІХ! {owner_str} вкрали {amount}$ з Банку!"
        else:
            amount = 200
            pay(owner, "bank", amount)
            info_text = f"Махінація ПРОВАЛ! {owner_str} платять штраф -{amount}$."
            
    elif choice == 3: # 3. Вкрасти у Гравця
        if not opponents:
            info_text = f"Махінація ({owner_str}): Немає гравців для крадіжки!"
        else:
            opponent = random.choice(opponents)
            opponent_str = "вас" if opponent == "player" else "бота 1" if opponent == "bot" else "бота 2" if opponent == "bot2" else "бота 3"

            if random.random() < 0.33:
                amount = random.randint(100, 500)
                pay(opponent, owner, amount)
                info_text = f"Махінація УСПІХ! {owner_str} вкрали {amount}$ у {opponent_str}!"
            else:
                amount = 200
                pay(owner, "bank", amount)
                info_text = f"Махінація ПРОВАЛ! {owner_str} платять штраф -{amount}$."

    if owner == "player": player_event_text = info_text; player_event_timer = FPS * 3; player_event_y_offset = 0
    elif owner == "bot": bot_event_text = info_text; bot_event_timer = FPS * 3; bot_event_y_offset = 0
    elif owner == "bot2": bot2_event_text = info_text; bot2_event_timer = FPS * 3; bot2_event_y_offset = 0
    else: bot3_event_text = info_text; bot3_event_timer = FPS * 3; bot3_event_y_offset = 0
    
    check_immediate_end_conditions()


def bot_buy_property(name, price, owner):
    global bot_money, bot2_money, bot3_money, info_text, bot_event_text, bot2_event_text, bot3_event_text, bot_event_timer, bot2_event_timer, bot3_event_timer, owned_properties, flash_cell_index, flash_timer
    
    pay(owner, "bank", price)
        
    owned_properties[name] = owner
    color = next((c[2] for c in board if c[0]==name and len(c)>2), None)
    
    # Встановлення анімації спалаху
    current_pos = bot_pos if owner == "bot" else (bot2_pos if owner == "bot2" else bot3_pos)
    flash_cell_index = current_pos
    flash_timer = FLASH_DURATION_FRAMES
    
    owner_str = "Бот 1" if owner == "bot" else ("Бот 2" if owner == "bot2" else "Бот 3")
    info_text = f"{owner_str} купив {name} за ${price}"
    event_text = f"Купівля: -{price}$"
    
    if is_monopoly(owner, color):
        event_text += f" (Монополія {color}!)"
        
    if owner == "bot":
        bot_event_text = event_text
        bot_event_timer = FPS * 3
        bot_event_y_offset = 0
    elif owner == "bot2":
        bot2_event_text = event_text
        bot2_event_timer = FPS * 3
        bot2_event_y_offset = 0
    else:  # bot3
        bot3_event_text = event_text
        bot3_event_timer = FPS * 3
        bot3_event_y_offset = 0
        
    check_immediate_end_conditions()

def bot_play_casino(owner):
    global bot_money, bot2_money, bot3_money, bot_dice_roll, bot2_dice_roll, bot3_dice_roll, bot_event_text, bot2_event_text, bot3_event_text, bot_event_timer, bot2_event_timer, bot3_event_timer, info_text, game_over, bot_active, bot2_active, bot3_active, bot_event_y_offset, bot2_event_y_offset, bot3_event_y_offset
    
    owner_str = "Бот 1" if owner == "bot" else ("Бот 2" if owner == "bot2" else "Бот 3")
    
    pay(owner, "bank", CASINO_BET)
    
    number = random.randint(1,6)
    if owner == "bot":
        bot_dice_roll = number
    elif owner == "bot2":
        bot2_dice_roll = number
    else: 
        bot3_dice_roll = number
    
    if number % 2 == 0: 
        multiplier = random.randint(1, CASINO_MAX_MULTIPLIER)
        win = CASINO_BET * multiplier
        profit = win - CASINO_BET 
        
        pay("bank", owner, win) 
            
        info_text = f"{owner_str} казино: випало {number} (виграш), прибуток +{profit}$"
        event_text = f"+{profit}$ (Казино)"
    else: 
        multiplier = random.randint(1, CASINO_LOSE_MULTIPLIER)
        loss = CASINO_BET * multiplier
        
        pay(owner, "bank", loss)
            
        info_text = f"{owner_str} казино: випало {number} (програш), втрата -{loss + CASINO_BET}$"
        event_text = f"-{loss + CASINO_BET}$ (Казино)"

    if owner == "bot":
        bot_event_text = event_text
        bot_event_timer = FPS * 2
        bot_event_y_offset = 0
    elif owner == "bot2":
        bot2_event_text = event_text
        bot2_event_timer = FPS * 2
        bot2_event_y_offset = 0
    else:  # bot3
        bot3_event_text = event_text
        bot3_event_timer = FPS * 2
        bot3_event_y_offset = 0
        
    check_immediate_end_conditions()


def check_immediate_end_conditions():
    # ... (unchanged) ...
    global player_money, bot_money, bot2_money, bo3_money, bot_active, bot2_active, bot3_active, info_text, game_over 
    
    if game_over: return "game_over"

    if player_money >= WIN_MONEY:
        info_text = f"Вітаю! Ти досяг {player_money}$ — Ти ВИГРАВ!"
        game_over = True 
        return "player_win"
        
    if bot_money >= WIN_MONEY:
        info_text = f"Бот 1 досяг {bot_money}$ — Ви програли!"
        game_over = True 
        return "bot_win"
        
    if bot2_money >= WIN_MONEY: 
        info_text = f"Бот 2 досяг {bot2_money}$ — Ви програли!"
        game_over = True 
        return "bot2_win"

    if bot3_money >= WIN_MONEY:
        info_text = f"Бот 3 досяг {bot3_money}$ — Ви програли!"
        game_over = True
        return "bot3_win"
        
    if player_money <= PLAYER_BANKRUPT_LIMIT:
        info_text = f"Ви перевищили борг {abs(PLAYER_BANKRUPT_LIMIT)}$ — Ви програли!"
        game_over = True 
        return "player_lose"
        
    if bot_active and bot_money <= BOT_BANKRUPT_LIMIT:
        info_text = f"Бот 1 перевищив борг {abs(BOT_BANKRUPT_LIMIT)}$ — Бот 1 вибуває!"
        bot_active = False
        liquidate_assets("bot", "bank")
        
    if bot2_active and bot2_money <= BOT2_BANKRUPT_LIMIT: 
        info_text = f"Бот 2 перевищив борг {abs(BOT2_BANKRUPT_LIMIT)}$ — Бот 2 вибуває!"
        bot2_active = False
        liquidate_assets("bot2", "bank")

    if bot3_active and bot3_money <= BOT3_BANKRUPT_LIMIT:
        info_text = f"Бот 3 перевищив борг {abs(BOT3_BANKRUPT_LIMIT)}$ — Бот 3 вибуває!"
        bot3_active = False
        liquidate_assets("bot3", "bank")    

    active_count = 0
    winner = None
    if player_money > PLAYER_BANKRUPT_LIMIT: 
        active_count += 1
        winner = "player"
    if bot_active: 
        active_count += 1
        winner = "bot"
    if bot2_active: 
        active_count += 1
        winner = "bot2"
    if bot3_active:
        active_count += 1
        winner = "bot3"

    if active_count == 1:
        if winner == "player":
             info_text = "Всі суперники банкрути/вибули — Ви ПЕРЕМОГЛИ!"
        elif winner == "bot":
             info_text = "Залишився тільки Бот 1 — Ви програли!"
        elif winner == "bot2":
             info_text = "Залишився тільки Бот 2 — Ви програли!"
        else:
            info_text = "Залишився тільки Бот 3 — Ви програли!"     
        game_over = True
        return f"{winner}_win"

    return None

# ====================================================================
# PART 8/9 — Махінації та Ghost-фірми 
# ====================================================================

def check_for_machinations(owner):
    # ... (unchanged, calls perform_random_machination) ...
    global player_laps, bot_laps, bot2_laps, bot3_laps, awaiting_choice, game_over, info_text, player_machination_lap, bot_machination_lap, bot2_machination_lap, bot3_machination_lap
    
    if game_over: return
    
    if owner == "player":
        if player_laps > 0 and player_laps % 3 == 0 and player_laps > player_machination_lap:
            perform_random_machination(owner)
            player_machination_lap = player_laps 
            
    elif owner == "bot":
        if bot_laps > 0 and bot_laps % 3 == 0 and bot_laps > bot_machination_lap:
            perform_random_machination(owner)
            bot_machination_lap = bot_laps
            
    elif owner == "bot2": 
        if bot2_laps > 0 and bot2_laps % 3 == 0 and bot2_laps > bot2_machination_lap:
            perform_random_machination(owner)
            bot2_machination_lap = bot2_laps

    elif owner == "bot3": 
        if bot3_laps > 0 and bot3_laps % 3 == 0 and bot3_laps > bot3_machination_lap:
            perform_random_machination(owner)
            bot3_machination_lap = bot3_laps        


def perform_random_machination(owner):
    """(СТАРА ЛОГІКА) Виконує *випадкову* махінацію за 3 кола."""
    global awaiting_choice, info_text, player_event_text, bot_event_text, bot2_event_text, bot3_event_text, player_event_timer, bot_event_timer, bot2_event_timer, bot3_event_timer, player_money, bot_money, bot2_money, bot3_money, owned_properties, branch_properties, ghost_timers, bot_active, bot2_active, bot3_active, player_event_y_offset, bot_event_y_offset, bot2_event_y_offset, bot3_event_y_offset, flash_cell_index, flash_timer
    
    machination_name, machination_type = random.choice(machination_events)
    
    owner_str = "Ви" if owner == "player" else "Бот 1" if owner == "bot" else "Бот 2" if owner == "bot2" else "Бот 3"
    
    opponents = [p for p in ["player", "bot", "bot2", "bot3"] if p != owner and ((p == "player" and player_money > PLAYER_BANKRUPT_LIMIT) or (p == "bot" and bot_active) or (p == "bot2" and bot2_active) or (p == "bot3" and bot3_active))]
    if not opponents:
        info_text = f"МАХІНАЦІЯ (3 кола): {machination_name}! (Немає активних цілей)"
        if owner == "player": player_event_text = info_text; player_event_timer = FPS * 3; player_event_y_offset = 0
        elif owner == "bot": bot_event_text = info_text; bot_event_timer = FPS * 3; bot_event_y_offset = 0
        elif owner == "bot2": bot2_event_text = info_text; bot2_event_timer = FPS * 3; bot2_event_y_offset = 0
        else: bot3_event_text = info_text; bot3_event_timer = FPS * 3; bot3_event_y_offset = 0
        return

    opponent = random.choice(opponents)
    opponent_str = "вас" if opponent == "player" else "бота 1" if opponent == "bot" else "бота 2" if opponent == "bot2" else "бота 3"
    
    info_text = f"МАХІНАЦІЯ (3 кола): {machination_name}!"

    if machination_type == "steal_property":
        target_props = [k for k,v in owned_properties.items() if v == opponent and k not in branch_properties and k not in ghost_timers] 
        
        if target_props:
            prop_to_steal = random.choice(target_props)
            
            if owner == "player":
                owned_properties[prop_to_steal] = "player" 
                ghost_timers[prop_to_steal] = GHOST_PROPERTY_LAPS
                info_text += f" Ви конфіскували {prop_to_steal} (Ghost-фірма на {GHOST_PROPERTY_LAPS} кіл)!"
            else: 
                owned_properties[prop_to_steal] = owner
                info_text += f" {owner_str} вкрав {prop_to_steal} у {opponent_str}."
            
            if prop_to_steal in branch_properties:
                 del branch_properties[prop_to_steal] 
                 
            # Встановлення анімації спалаху
            flash_cell_index = get_cell_index_by_name(prop_to_steal)
            flash_timer = FLASH_DURATION_FRAMES * 2
                 
        else:
            info_text += f" {owner_str} не зміг нічого вкрасти у {opponent_str}."
            
    elif machination_type == "steal_money":
        amount = random.randint(100, 300)
        pay(opponent, owner, amount)
        info_text += f" {owner_str} вкрав {amount}$ у {opponent_str}."
        return 

    elif machination_type == "build_branch":
        own_props = [k for k, v in owned_properties.items() if v == owner and k not in branch_properties and k not in ghost_timers]
        monopoly_props = []
        for prop in own_props:
            cell = find_cell_by_name(prop)
            if cell and len(cell) > 2 and is_monopoly(owner, cell[2]):
                monopoly_props.append(prop)

        if monopoly_props:
            prop_to_build = random.choice(monopoly_props)
            branch_properties[prop_to_build] = owner
            info_text += f" {owner_str} незаконно побудував Філію на {prop_to_build}!"
            
            # Встановлення анімації спалаху
            flash_cell_index = get_cell_index_by_name(prop_to_build)
            flash_timer = FLASH_DURATION_FRAMES

        else:
            info_text += f" {owner_str} не зміг побудувати Філію (немає монополії)."

    elif machination_type == "destroy_branch":
        opponent_branches = [k for k, v in branch_properties.items() if v == opponent and k not in ghost_timers] 
        if opponent_branches:
            prop_to_destroy = random.choice(opponent_branches)
            del branch_properties[prop_to_destroy]
            info_text += f" {owner_str} прибрав Філію {prop_to_destroy} у {opponent_str}!"
        else:
            info_text += f" {owner_str} не зміг нічого прибрати (у {opponent_str} немає Філій)."
            
    elif machination_type == "steal_from_bank":
        amount = random.randint(100, 300)
        pay("bank", owner, amount)
        info_text += f" {owner_str} вкрав {amount}$ з Банку!"


    if owner == "player":
        player_event_text = info_text; player_event_timer = FPS * 3; player_event_y_offset = 0
    elif owner == "bot":
        bot_event_text = info_text; bot_event_timer = FPS * 3; bot_event_y_offset = 0
    elif owner == "bot2": 
        bot2_event_text = info_text; bot2_event_timer = FPS * 3; bot2_event_y_offset = 0
    else: 
        bot3_event_text = info_text; bot3_event_timer = FPS * 3; bot3_event_y_offset = 0
        
    check_immediate_end_conditions()

def start_bot_turn():
    # ... (unchanged) ...
    global bot_dice_roll, bot2_dice_roll, bot3_dice_roll, info_text, waiting_for_bot_turn, game_over, bot_active, bot2_active, bot3_active, current_turn_owner 
    
    waiting_for_bot_turn = False 
    if game_over or current_turn_owner == "player" or not current_turn_owner:
        return
        
    if game_controller.move_queue:  
        return
        
    current_bot = current_turn_owner
    dice = random.randint(1,6)
    
    if current_bot == "bot":
        bot_dice_roll = dice
        info_text = f"Бот 1 кидає кубик... Випало {bot_dice_roll}"
        game_controller.enqueue_move(bot_dice_roll, "bot") 
    elif current_bot == "bot2": 
        bot2_dice_roll = dice
        info_text = f"Бот 2 кидає кубик... Випало {bot2_dice_roll}"
        game_controller.enqueue_move(bot2_dice_roll, "bot2")
    elif current_bot == "bot3": 
        bot3_dice_roll = dice
        info_text = f"Бот 3 кидає кубик... Випало {bot3_dice_roll}"
        game_controller.enqueue_move(bot3_dice_roll, "bot3")


# +++ ЗМІНЕНО: Додана анімація руху тексту +++
def reduce_bot_event_timer():
    global bot_event_timer, bot_event_text, bot_event_y_offset
    bot_event_timer -= 1
    bot_event_y_offset -= MONEY_FLOAT_SPEED # Рух вгору
    if bot_event_timer <= 0:
        bot_event_text = ""
        bot_event_y_offset = 0
        
def reduce_bot2_event_timer(): 
    global bot2_event_timer, bot2_event_text, bot2_event_y_offset
    bot2_event_timer -= 1
    bot2_event_y_offset -= MONEY_FLOAT_SPEED # Рух вгору
    if bot2_event_timer <= 0:
        bot2_event_text = ""
        bot2_event_y_offset = 0

def reduce_bot3_event_timer(): 
    global bot3_event_timer, bot3_event_text, bot3_event_y_offset
    bot3_event_timer -= 1
    bot3_event_y_offset -= MONEY_FLOAT_SPEED # Рух вгору
    if bot3_event_timer <= 0:
        bot3_event_text = ""
        bot3_event_y_offset = 0        
        
def reduce_player_event_timer():
    global player_event_timer, player_event_text, player_event_y_offset
    player_event_timer -= 1
    player_event_y_offset -= MONEY_FLOAT_SPEED # Рух вгору
    if player_event_timer <= 0:
        player_event_text = ""
        player_event_y_offset = 0

# ====================================================================
# PART 9/9 — Main Loop 
# ====================================================================
def main():
    global dice_roll, bot_dice_roll, bot2_dice_roll, bot3_dice_roll, awaiting_choice, current_cell, casino_selecting, buying_branch_selecting, machination_selecting
    global info_text, bot_event_timer, bot2_event_timer, bot3_event_timer, bot_event_text, bot2_event_text, bot3_event_text, waiting_for_bot_turn, game_over, bot_active, bot2_active, bot3_player, player_pos, current_turn_owner
    global player_money, player_event_timer, dice_anim_active, dice_anim_end_time, dice_anim_display_value, player_event_y_offset, flash_timer, flash_cell_index

    running = True
    pygame.time.set_timer(pygame.USEREVENT+1, 0) 

    while running:
        clock.tick(FPS)
        screen.fill(WHITE)
        
        draw_board()
        draw_players()
        draw_hud()
        
        if dice_anim_active:
            current_time = pygame.time.get_ticks()
            if current_time >= dice_anim_end_time:
                dice_anim_active = False
                dice_roll = random.randint(1,6)
                info_text = f"Ви кинули кубик. Випало {dice_roll}"
                player_event_text = f"Кидок: {dice_roll}"
                player_event_timer = FPS * 2
                player_event_y_offset = 0
                game_controller.enqueue_move(dice_roll, "player")
            else:
                dice_anim_display_value = random.randint(1,6)
                draw_dice_animation(dice_anim_display_value)
        
        if game_over:
             draw_hud() 

        pygame.display.flip() 

        if not game_over: 
            
            if bot_event_timer > 0:
                reduce_bot_event_timer()
                
            if bot2_event_timer > 0: 
                reduce_bot2_event_timer()
                
            if bot3_event_timer > 0: 
                reduce_bot3_event_timer()    
                
            if player_event_timer > 0:
                reduce_player_event_timer()
                
            if flash_timer > 0:
                flash_timer -= 1
                if flash_timer == 0:
                    flash_cell_index = -1

            if not dice_anim_active:
                game_controller.process_move_step() 

            check_immediate_end_conditions()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if game_over: 
                continue

            if event.type == pygame.USEREVENT+1:
                pygame.time.set_timer(pygame.USEREVENT+1, 0)
                if not dice_anim_active:
                    start_bot_turn()

            if event.type == pygame.KEYDOWN:
                
                if awaiting_choice and current_turn_owner == "player":
                    
                    # 1. Вибір у Казино
                    if casino_selecting:
                        if event.key == pygame.K_RETURN:
                            if player_money - CASINO_BET < PLAYER_BANKRUPT_LIMIT:
                                info_text = "Недостатньо грошей для ставки!"
                                player_event_text = "Недостатньо коштів"
                            else:
                                pay("player", "bank", CASINO_BET)
                                number = random.randint(1,6)
                                dice_roll = number
                                
                                if number % 2 == 0: 
                                    multiplier = random.randint(1, CASINO_MAX_MULTIPLIER)
                                    win = CASINO_BET * multiplier
                                    pay("bank", "player", win)
                                    profit = win - CASINO_BET
                                    info_text = f"Казино: випало {number} (виграш), прибуток +{profit}$"
                                    player_event_text = f"+{profit}$ (Казино)"
                                else: 
                                    multiplier = random.randint(1, CASINO_LOSE_MULTIPLIER)
                                    loss = CASINO_BET * multiplier
                                    pay("player", "bank", loss)
                                        
                                    info_text = f"Казино: випало {number} (програш), загальна втрата -{loss + CASINO_BET}$"
                                    player_event_text = f"-{loss + CASINO_BET}$ (Казино)"
                            
                            player_event_timer = FPS * 2
                            player_event_y_offset = 0
                            awaiting_choice = False
                            casino_selecting = False
                            
                            if not game_over:
                                current_turn_owner = get_next_active_player("player")
                                if current_turn_owner != "player":
                                    pygame.time.set_timer(pygame.USEREVENT+1, 600)
                                    waiting_for_bot_turn = True
                        
                        elif event.key == pygame.K_n:
                            info_text = "Пропущено казино."
                            player_event_text = "Пропуск казино"
                            player_event_timer = FPS * 2
                            player_event_y_offset = 0
                            awaiting_choice = False
                            casino_selecting = False
                            current_cell = None
                            
                            if not game_over:
                                current_turn_owner = get_next_active_player("player")
                                if current_turn_owner != "player":
                                    pygame.time.set_timer(pygame.USEREVENT+1, 600)
                                    waiting_for_bot_turn = True
                            
                    # 2. Вибір Філії
                    elif buying_branch_selecting:
                        if event.key == pygame.K_RETURN:
                            name = current_cell[0]
                            process_branch_buy("player", name)

                            awaiting_choice = False
                            buying_branch_selecting = False
                            current_cell = None
                            
                            if not game_over:
                                current_turn_owner = get_next_active_player("player")
                                if current_turn_owner != "player":
                                    pygame.time.set_timer(pygame.USEREVENT+1, 600)
                                    waiting_for_bot_turn = True
                                
                        elif event.key == pygame.K_n:
                            info_text = "Пропущено купівлю Філії."
                            player_event_text = "Пропуск Філії"
                            player_event_timer = FPS * 2
                            player_event_y_offset = 0
                            awaiting_choice = False
                            buying_branch_selecting = False
                            current_cell = None
                            
                            if not game_over:
                                current_turn_owner = get_next_active_player("player")
                                if current_turn_owner != "player":
                                    pygame.time.set_timer(pygame.USEREVENT+1, 600)
                                    waiting_for_bot_turn = True
                    
                    # 3. Вибір Махінації
                    elif machination_selecting:
                        choice = None
                        if event.key == pygame.K_1:
                            choice = 1
                        elif event.key == pygame.K_2:
                            choice = 2
                        elif event.key == pygame.K_3:
                            choice = 3
                            
                        if choice:
                            perform_choice_machination("player", choice)
                            awaiting_choice = False
                            machination_selecting = False
                            current_cell = None
                            
                            if not game_over:
                                current_turn_owner = get_next_active_player("player")
                                if current_turn_owner != "player":
                                    pygame.time.set_timer(pygame.USEREVENT+1, 600)
                                    waiting_for_bot_turn = True
                    
                    # 4. Вибір Купівлі (Y/N)
                    elif current_cell:
                        if event.key == pygame.K_y:
                            price = current_cell[1]; name = current_cell[0]
                            if player_money - price < PLAYER_BANKRUPT_LIMIT:
                                info_text = "Недостатньо грошей — купівля відмінена."
                                player_event_text = "Недостатньо коштів"
                            else:
                                pay("player", "bank", price)
                                
                                owned_properties[name] = "player"
                                color = current_cell[2] if len(current_cell)>2 else None
                                
                                info_text = f"Ви купили {name} за ${price}"
                                player_event_text = f"Купівля: -{price}$"
                                
                                # Встановлення анімації спалаху
                                flash_cell_index = player_pos
                                flash_timer = FLASH_DURATION_FRAMES
                                
                                if is_monopoly("player", color):
                                    info_text = f"Ви отримали монополію {color}!"
                                    player_event_text += f" (Монополія {color}!)"
                                    
                            player_event_timer = FPS * 2
                            player_event_y_offset = 0
                            awaiting_choice = False
                            current_cell = None
                            
                            if not game_over:
                                current_turn_owner = get_next_active_player("player")
                                if current_turn_owner != "player":
                                    pygame.time.set_timer(pygame.USEREVENT+1, 600)
                                    waiting_for_bot_turn = True
                                    
                        elif event.key == pygame.K_n:
                            info_text = "Пропущено купівлю."
                            player_event_text = "Пропуск купівлі"
                            player_event_timer = FPS * 2
                            player_event_y_offset = 0
                            awaiting_choice = False
                            current_cell = None
                            
                            if not game_over:
                                current_turn_owner = get_next_active_player("player")
                                if current_turn_owner != "player":
                                    pygame.time.set_timer(pygame.USEREVENT+1, 600)
                                    waiting_for_bot_turn = True
                                
                else:
                    if event.key == pygame.K_SPACE:
                        if not game_controller.move_queue and current_turn_owner == "player" and not waiting_for_bot_turn and not game_over and not dice_anim_active: 
                            dice_anim_active = True
                            dice_anim_end_time = pygame.time.get_ticks() + 1000 

    pygame.quit()
    sys.exit()

        
if __name__ == '__main__':
    main()
    
