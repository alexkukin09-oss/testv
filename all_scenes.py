import pygame as pg
import sys
import os
from load_img import *
from game_button import *
from scene import *
import json
from random import choice
pg.init()

width = 800
height = 800

IS_FULLSCREEN = False
IS_SMALL_WIN = True
IS_MEDIUM_WIN = False

class MainMenu(Scene):
    def __init__(self, width, height):
        super().__init__(width, height)
        self.btn_start = GameButton(width//2+175, height-500, 150, 150, img = 'assets/start_button_unactivate.png', img_activate = 'assets/start_button_activate.png')
        self.btn_exit = GameButton(width//2+175, height-150, 150, 150, img = 'assets/exit_button_unactivate.png', img_activate = 'assets/exit_button_activate.png')
        self.btn_settings = GameButton(width//2+175, height-325, 150, 150, img = 'assets/settings_button_unactivate.png', img_activate = 'assets/settings_button_activate.png')
        self.name = 'MainMenu'
        self.start_music('sound/fon_music.mp3')
        self.bg = load_img('assets/img_bg3.png', (width, height))

        
    def hendler(self, event):
        super().hendler(event)
        if self.btn_start.is_clicked(event):
            return 'game'
        if self.btn_exit.is_clicked(event):
            return 'quit'
        if self.btn_settings.is_clicked(event):
            return 'settings'
            
    def update(self):
        super().update()
        self.btn_start.update(self.mouse)
        self.btn_exit.update(self.mouse)
        self.btn_settings.update(self.mouse)
            
    def draw(self, scene):
        super().draw(scene)
        self.btn_start.draw(scene, self.font)
        self.btn_exit.draw(scene, self.font)
        self.btn_settings.draw(scene, self.font)
        
class GameMenu(Scene):
    def __init__(self, width, height):
        super().__init__(width, height)
        self.bg = load_img('assets/img_bg3.png', (width, height))
        self.btn_new_game = pg.Rect(width-200, height-400, 100, 50)
        self.btn_load_game = pg.Rect(width-200, height-350, 100, 50)
        self.btn_exit = pg.Rect(width-200, height-300, 100, 50)
        self.color_new_game = (200, 200, 200)
        self.color_load_game = (200, 200, 200)
        self.color_return_game = (255, 200, 100)
        self.start_music('sound/fon_music_2.mp3')
        
    def update(self):
#         super().update()
        if self.btn_new_game.collidepoint(self.mouse):
            self.color_new_game = (100, 100, 100)
        else:
            self.color_new_game = (200, 200, 200)
        if self.btn_load_game.collidepoint(self.mouse):
            self.color_load_game = (150, 150, 150)
        else:
            self.color_load_game = (200, 200, 200)
        if self.btn_exit.collidepoint(self.mouse):
            self.color_return_game = (205, 255, 205)
        else:
            self.color_return_game = (255, 200, 100)
            
    def draw(self, scene):
        super().draw(scene)
        pg.draw.rect(scene, self.color_new_game, self.btn_new_game)
        pg.draw.rect(scene, self.color_load_game, self.btn_load_game)
        pg.draw.rect(scene, self.color_return_game, self.btn_exit)
        scene.blit(self.font.render('New game', True, (0, 0, 0)), (self.btn_new_game.x, self.btn_new_game.y))
        scene.blit(self.font.render('Load game', True, (0, 0, 0)), (self.btn_load_game.x, self.btn_load_game.y))
        scene.blit(self.font.render('Back', True, (0, 0, 0)), (self.btn_exit.x, self.btn_exit.y))
    
    def hendler(self, event):
        super().hendler(event)
        if event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.btn_new_game.collidepoint(self.mouse):
                    return 'scenarios'
                elif self.btn_load_game.collidepoint(self.mouse):
                    pass
                    return 'load_game'
                elif self.btn_exit.collidepoint(self.mouse):
                    return 'MainMenu'
                
class SettingsMenu(Scene):
    def __init__(self, width, height):
        super().__init__(width, height)
        self.width = width
        self.height = height
        self.r_width, self.r_height = self.width-200, self.height-200
        self.recurse_scene = pg.Surface((self.r_width,
                                         self.r_height))
        self.main_bg = load_img('assets/img_bg3.png',
                                (self.width,
                                 self.height))
        self.rec_bg = load_img('assets/Setting_bg.png',
                               (self.r_width,
                                self.r_height))
        self.rect_recurse_scene = pg.Rect(100,
                                          100,
                                          self.r_width,
                                          self.r_height)
        self.move = False
        button_x = self.rect_recurse_scene.x + self.r_width - 150
        button_y = self.rect_recurse_scene.y + self.r_height - 150
#         self.self.r_width//2+150
#         self.r_height-200
        self.btn_exit = GameButton(button_x,
                                   button_y,
                                   150,
                                   150,
                                   img = 'assets/exit_button_unactivate.png',
                                   img_activate = 'assets/exit_button_activate.png')
#         self.btn_small_res = GameButton(200,  200, 140, 40, text='800x800')
        self.btn_small_res = GameMoveButton(200, 200, 140, 40,
                                            img = 'assets/music_way.png',
                                            img_activate = 'assets/polzynok_unactivate.png')
        self.btn_medium_res = GameButton(400,  200, 140, 40, text='1024x768')
        self.btn_fullscreen = GameButton(600,  200, 140, 40, text='full')
        self.music_slider = Slider(self.width,
                                   self.height,
                                   400,
                                   50,
                                   val=audio_manager.music_volume,
                                   track_path='assets/music_way.png',
                                   handle_path = 'assets/polzynok_unactivate.png')
        self.sound_slider = Slider(self.width,
                                   self.height+100,
                                   400,
                                   50,
                                   val=audio_manager.sound_volume,
                                   name='sound',
                                   track_path='assets/sound_way.png',
                                   handle_path = 'assets/polzynok_unactivate.png')
        self.offset_x = 0
        self.offset_y = 0
        
        self.resize = False
        self.resize_mouse_pos = (0, 0)
        self.resize_start_pos = (0, 0)
        self.resize_start_size = (self.r_width, self.r_height)
        
        self.resize_max_w = width - 50
        self.resize_max_h = height - 50
        self.resize_min_w = 200
        self.resize_min_h = 200
        
        self.sqrt_resize = 16
        
    def _get_coords_sqrt_resize(self):
        return pg.Rect(self.rect_recurse_scene.x,
                       self.rect_recurse_scene.y,
                       self.sqrt_resize,
                       self.sqrt_resize)
        
    def draw(self, scene):
        super().draw(scene)
        if self.main_bg:
            scene.blit(self.main_bg, (0, 0))
        else:
            scene.fill((0, 255, 0))
        if self.rec_bg:
            scale = pg.transform.scale(self.rec_bg,
                                           (self.rect_recurse_scene.width,
                                            self.rect_recurse_scene.height))
            self.recurse_scene.blit(scale, (0, 0))
        else:
            self.recurse_scene.fill((255, 0, 0))
        scene.blit(self.recurse_scene, self.rect_recurse_scene)
        self.music_slider.draw(scene)
        self.sound_slider.draw(scene)
        self.btn_exit.draw(scene, self.font)
        
        self.btn_small_res.draw(scene, self.font, scalew = 2, scaleh = 2)
        self.btn_medium_res.draw(scene, self.font)
        self.btn_fullscreen.draw(scene, self.font)
        
    def update(self):
#         super().update()
        
        self.button_resize(self.rect_recurse_scene.x,
                           self.rect_recurse_scene.y,
                           self.rect_recurse_scene.width,
                           self.rect_recurse_scene.height)
        
    def hendler(self, event):
        global IS_FULLSCREEN, IS_MEDIUM_WIN, IS_SMALL_WIN, width, height
        
        super().hendler(event)
        
        self.music_slider.hendler(event)
        self.sound_slider.hendler(event)
        
        if self.btn_exit.is_clicked(event):
            return 'MainMenu'
        
        if self.btn_small_res.is_clicked(event):
            width, height = 800, 800
            IS_SMALL_WIN = not IS_SMALL_WIN
            if IS_SMALL_WIN:
                IS_FULLSCREEN, IS_MEDIUM_WIN = False, False
            return 'apply_res'
        
        if self.btn_medium_res.is_clicked(event):
            width, height = 1024, 768
            IS_MEDIUM_WIN = not IS_MEDIUM_WIN
            if IS_MEDIUM_WIN:
                IS_FULLSCREEN, IS_SMALL_WIN = False, False
            return 'apply_res'
        
        if self.btn_fullscreen.is_clicked(event):
            IS_FULLSCREEN = not IS_FULLSCREEN
            if IS_FULLSCREEN:
                IS_SMALL_WIN, IS_MEDIUM_WIN = False, False
            return 'apply_res'
        
        if (event.type == pg.MOUSEBUTTONDOWN
            and event.button == 1
            and self.rect_recurse_scene.collidepoint(event.pos)
            and not self.music_slider.move
            and not self.sound_slider.move
            and not self.resize):
            self.move = True
            self.offset_x = self.rect_recurse_scene.x - event.pos[0]
            self.offset_y = self.rect_recurse_scene.y - event.pos[1]
            
        elif event.type == pg.MOUSEBUTTONUP and event.button == 1:
            self.move = False
            self.resize = False
            
        elif event.type == pg.MOUSEMOTION and self.move:
            new_x = event.pos[0] + self.offset_x
            new_y = event.pos[1] + self.offset_y
            max_x = self.width - self.rect_recurse_scene.width
            max_y = self.height - self.rect_recurse_scene.height
            self.rect_recurse_scene.x = max(0, min(new_x, max_x))
            self.rect_recurse_scene.y = max(0, min(new_y, max_y))
            
        sqrt = self._get_coords_sqrt_resize()
        
        if (event.type == pg.MOUSEBUTTONDOWN
            and event.button == 1
            and sqrt.collidepoint(event.pos)):
            self.resize = True
            self.resize_mouse_pos = event.pos
            self.resize_start_pos = (self.rect_recurse_scene.x,
                                     self.rect_recurse_scene.y)
            self.resize_start_size = (self.r_width, self.r_height)
            
        elif event.type == pg.MOUSEMOTION and self.resize:
            self.dx = self.resize_mouse_pos[0] - event.pos[0]
            self.dy = self.resize_mouse_pos[1] - event.pos[1]
            
            new_w = max(self.resize_min_w,
                        min(self.resize_start_size[0] + self.dx,
                                               self.resize_max_w))
            new_h = max(self.resize_min_h,
                        min(self.resize_start_size[1] + self.dy,
                                               self.resize_max_h))
            self.r_width = new_w
            self.r_height = new_h
            
            self.rect_recurse_scene.x = self.resize_start_pos[0] + self.resize_start_size[0] - new_w
            self.rect_recurse_scene.y = self.resize_start_pos[1] + self.resize_start_size[1] - new_h
            
            self.rect_recurse_scene.width = new_w
            self.rect_recurse_scene.height = new_h
            
            self.recurse_scene = pg.Surface((new_w, new_h))
            self.button_resize(self.rect_recurse_scene.x,
                               self.rect_recurse_scene.y,
                               new_w,
                               new_h)
            
    def button_resize(self, x, y, w, h):
        scale = max(0.35, min(1.0,
                              min(w/self.resize_max_w,
                                h/self.resize_max_h)))
        
        pad = int(100 * scale)
        title_pad = int(250 * scale)
        
        res_width = int(140 * scale)
        res_height = int(40 * scale)
        res_pad = int(100 * scale)
        
        res_buttons = (self.btn_small_res,
                       self.btn_medium_res,
                       self.btn_fullscreen)
        
        for i, btn in enumerate(res_buttons):
            btn.rect.width = res_width
            btn.rect.height = res_height
            btn.rect.x = x + pad
            btn.rect.y = y + pad + title_pad + res_pad * i
            
        self.btn_small_res.update(self.mouse)
        self.btn_small_res.activate = True if IS_SMALL_WIN else False
        
        self.btn_medium_res.update(self.mouse)
        self.btn_medium_res.activate = True if IS_MEDIUM_WIN else False
        
        self.btn_fullscreen.update(self.mouse)
        self.btn_fullscreen.activate = True if IS_FULLSCREEN else False
        
        slider_w = int(400 * scale)
        slider_h = int(50 * scale)
        
        self.sound_slider.main_rect.width = slider_w
        self.music_slider.main_rect.width = slider_w
        self.sound_slider.main_rect.height = slider_h
        self.music_slider.main_rect.height = slider_h
        
        self.sound_slider.main_rect.x = x + 1.25 * pad 
        self.sound_slider.main_rect.y = y + pad
        self.music_slider.main_rect.x = x + 1.25 * pad
        self.music_slider.main_rect.y = y + pad + res_pad
        
        for s in (self.music_slider, self.sound_slider):
            s.polzynok_width = max(10, s.main_rect.width // 5)
            s.runway = s.main_rect.width - s.polzynok_width
            s.polzynok_rect.height = slider_h
            if s.picture_main_rect:
                s.picture_main_rect = load_img(s.track_path, (s.main_rect.width,
                                                              s.main_rect.height))
            if s.picture_polzynok:
                s.picture_polzynok = load_img(s.handle_path, (s.polzynok_width,
                                                              s.main_rect.height))
            s.polzynok_move_by_value()
        
        exit_res = int(scale * 200)
        self.btn_exit.rect.width = exit_res
        self.btn_exit.rect.height = exit_res
        self.btn_exit.rect.x = x + w - exit_res - pad
        self.btn_exit.rect.y = y + h - exit_res - pad
        if self.btn_exit.img and self.btn_exit.img_activate:
            self.btn_exit.img = load_img(self.btn_exit.img_path, (exit_res, exit_res))
            self.btn_exit.img_activate = load_img(self.btn_exit.img_activate_path, (exit_res, exit_res))
        self.btn_exit.update(self.mouse)
        
class Scenarios(Scene):
    # 35500 солнц до уничтожения всех врагов 
    castles = [{'title':'Necrptozis',
                'heroes':['Vidomina', 'Straker'],
                'bonus':['gold', 'resources', 'artifact']},
               {'title':'Sky castle',
                'heroes':['Gabriel', 'Azazel'],
                'bonus':['gold', 'resources', 'artifact']}]
    difficulty = 0.8, 1, 1.6
    size = {'minimal':(50, 50),
            'small':(120, 120),
            'medium':(640, 640),
            'big':(1000, 1000),
            'Mega':(12000, 12000)}
    def __init__(self, width, height):
        super().__init__(width, height)
        self.width = width
        self.height = height
        self.main_bg = load_img('assets/scenarios_bg.png',
                                (self.width,
                                 self.height))
        self.rect_list = pg.Rect(100, 0, 400, 650) # ЭТО СТОЛБЫ
        panel_x = 510
        panel_width = 280
        self.picture_rect = pg.Rect(panel_x, 0, panel_width, 200)
        self.name_rect = pg.Rect(panel_x, 200, panel_width, 50)
        self.description_rect = pg.Rect(panel_x, 250, panel_width, 150)
        self.enemies_rect = pg.Rect(panel_x, 400, panel_width//2, 50)
        self.allies_rect = pg.Rect(panel_x+panel_width//2, 400,
                                   panel_width//2, 50)
        self.defeat_condition = pg.Rect(panel_x, 450, panel_width, 50)
        self.victory_condition = pg.Rect(panel_x, 500, panel_width, 50)
        self.difficulty_rect = pg.Rect(panel_x, 550, panel_width, 50)
        self.alter_rect = pg.Rect(200, 200, 400, 400)
        self.btn_alternative = GameButton(panel_x, 600, panel_width, 50) # замки
        self.alter_exit = pg.Rect(self.alter_rect.right-20,
                                  self.alter_rect.y, 20, 20)
        self.btn_start = GameButton(self.width - 602,
                                    self.height - 120,
                                    200, 100,
                                    img = 'assets/start_button_unactivate.png',
                                   img_activate = 'assets/start_button_activate.png')
        self.btn_exit = GameButton(self.width - 200,
                                   self.height - 150,
                                   145,
                                   145,
                                   img = 'assets/exit_button_unactivate.png',
                                   img_activate = 'assets/exit_button_activate.png')
        self.scenarios_bg = load_img('assets/scenarios_rect.png',
                                (400,
                                650))
        self.height_row = 50
        self.row_bg = load_img('assets/scenarios.png', (305, self.height_row))
        self.max_count_row = 11 # сценарии которые видны
        self.scenarios_font = pg.font.Font('fonts/Bahnschrift.ttf', 30)
        self.castles_font = pg.font.Font('fonts/Bahnschrift.ttf', 15)
        self.scrolling = 0
        self.description_scroll = 0
        self.victory_scroll = 0
        self.defeat_scroll = 0
        self.real_index = 0
        self.difficulty_choose = 1
        self.alter_open = False # состояние окна выбора замков
        self.difficulty_btns = []
        map_size = list(Scenarios.size.keys())
        self.size_btns = []
        for i in range(len(Scenarios.size)):
            x = self.rect_list.x + 65 + i * (self.height_row + 5)
            btn = GameButton(x, self.rect_list.y + 5,
                             self.height_row-10, self.height_row-10,
                             f'assets/size_{map_size[i]}.png',
                             f'assets/size_{map_size[i]}.png')
            self.size_btns.append(btn)
        for i in (j := ['eazy', 'normal', 'hard']):
            x = self.difficulty_rect.x + 25 + j.index(i) * (self.height_row + 5)
            btn = GameButton(x, self.difficulty_rect.y + 5,
                             self.height_row-10, self.height_row-10,
                             f'assets/difficulty_{i}.png',
                             f'assets/difficulty_{i}.png')
            self.difficulty_btns.append(btn)
        self._build_scenarios()
        self._scenarios_info(self.real_index)
        
        
    def hendler(self, event):
        super().hendler(event)        
        
        if self.btn_exit.is_clicked(event):
            return 'game'
        if self.alter_open:
            if ((event.type == pg.KEYDOWN
                and event.key == pg.K_ESCAPE)
                or (event.type == pg.MOUSEBUTTONDOWN
                and self.alter_exit.collidepoint(event.pos)
                and event.button == 1)):
                self.alter_open = False
            else:
                if self.real_index < len(self.data):
                    self.castle_menu(self.real_index)
                else:
                    self.castle_menu(0)
            return
        if self.btn_alternative.is_clicked(event):
            self.alter_open = True
            return
        if self.btn_start.is_clicked(event):
            pass
        if (event.type == pg.MOUSEBUTTONDOWN
            and self.rect_list.collidepoint(event.pos)
            and event.button == 1):
            y = self.mouse[1]
            x = self.mouse[0]
            if 147 <= x <= 452:
                index = y // self.height_row
                if index >= 1 and index < self.max_count_row:
                    index -= 1
                    self.real_index = index + self.scrolling
                    if self.real_index < len(self.data):
                        self._scenarios_info(self.real_index)
                    else:
                        print('None')
        if (event.type == pg.MOUSEWHEEL
            and self.rect_list.collidepoint(self.mouse)):
            wheel = self.scrolling - event.y
            max_wheel = self.max_count_row - 1 # максимальное кол-во пустых пластин
            max_scrolling = len(self.data) - self.max_count_row + max_wheel
            self.scrolling = max(0,
                                 min(wheel, max_scrolling))
        txt_height = self.scenarios_font.get_height()
        if (event.type == pg.MOUSEWHEEL
            and self.description_rect.collidepoint(self.mouse)):
            self.description_scroll = max(0,
                                          min(self.max_description_scroll,
                                              self.description_scroll-
                                              (event.y*txt_height)))
        if (event.type == pg.MOUSEWHEEL
            and self.victory_condition.collidepoint(self.mouse)):
            self.victory_scroll = max(0,
                                    min(self.max_victory_condition_scroll,
                                      self.victory_scroll-
                                      (event.y*txt_height)))
        if (event.type == pg.MOUSEWHEEL
            and self.defeat_condition.collidepoint(self.mouse)):
            self.defeat_scroll = max(0,
                                    min(self.max_defeat_condition_scroll,
                                      self.defeat_scroll-
                                      (event.y*txt_height)))
        for btn in self.difficulty_btns:
            if btn.is_clicked(event):
                self.difficulty_choose = self.difficulty_btns.index(btn)
                break
        for btn in self.size_btns:
            if btn.is_clicked(event):
                btn.activate = not btn.activate # добавить фильтр
                self._filter()
            
        
    def draw(self, scene):
        super().draw(scene)
        if self.main_bg:
            scene.blit(self.main_bg, (0, 0))
        else:
            scene.fill((0, 255, 0))
#         scene.blit(self.scenarios_bg, self.rect_list)
        self.btn_exit.draw(scene, self.font)
        self.btn_start.draw(scene, self.font)
        for i in range(self.max_count_row - 1):
            y = self.rect_list.y + (i + 1) * self.height_row
            index = i + self.scrolling
            if self.row_bg:
                scene.blit(self.row_bg, (147, y))
                title = self.titles[index] if index < len(self.titles) else ''
                size = self.sizes[index] if index < len(self.titles) else None
                if title:
                    scene.blit(title, (207, y + 10))
                if size:
                    scene.blit(size, (157, y + 5))
        for btn in self.size_btns:
            btn.draw(scene)
            if btn.activate:
                pg.draw.rect(scene, (0, 255, 0), btn.rect, 4)
        s = pg.Surface((self.difficulty_rect.width,
                               self.difficulty_rect.height),
                              pg.SRCALPHA)
        s.fill((*(255, 0, 103), 127))
        scene.blit(s, self.difficulty_rect)
        for btn in self.difficulty_btns:
            btn.draw(scene)
        difficulty_txt = self.scenarios_font.render(f'{round(self.difficulty[self.difficulty_choose]*100)}%',
                                                    True, (255, 255, 255))
        scene.blit(difficulty_txt, (self.difficulty_rect.x + 25 + 3 * (self.height_row + 5),
                                    self.difficulty_rect.y + 10))
        scene.blit(self.scenarios_bg, self.rect_list)
        self.btn_alternative.draw(scene, self.font)
        scene.blit(self.picture_surf, self.picture_rect)
        
        s = pg.Surface((self.name_rect.width,
                               self.name_rect.height),
                              pg.SRCALPHA)
        s.fill((*(255, 0, 103), 127))
        scene.blit(s, self.name_rect)
        scene.blit(self.name_surf, self.name_rect)
        
        s = pg.Surface((self.description_rect.width,
                               self.description_rect.height),
                              pg.SRCALPHA)
        s.fill((*(0, 255, 103), 127))
        scene.blit(s,
                   self.description_rect)
        scene.set_clip(self.description_rect)
        scene.blit(self.description_surf,
                   (self.description_rect.x,
                    self.description_rect.y-self.description_scroll)) # отображение текста со скроллингом
        scene.set_clip(None)
        
        s = pg.Surface((self.enemies_rect.width,
                               self.enemies_rect.height),
                              pg.SRCALPHA)
        s.fill((*(0, 0, 103), 127))
        scene.blit(s, self.enemies_rect)
        scene.blit(self.enemies_surf, self.enemies_rect)
        
        s = pg.Surface((self.allies_rect.width,
                               self.allies_rect.height),
                              pg.SRCALPHA)
        s.fill((*(255, 255, 103), 127))
        scene.blit(s, self.allies_rect)
        scene.blit(self.allies_surf, self.allies_rect)
        
        s = pg.Surface((self.defeat_condition.width,
                               self.defeat_condition.height),
                              pg.SRCALPHA)
        s.fill((*(100, 0, 103), 127))
        scene.blit(s, self.defeat_condition)
        scene.set_clip(self.defeat_condition)
        scene.blit(self.defeat_condition_surf,
                   (self.defeat_condition.x,
                    self.defeat_condition.y-self.defeat_scroll))
        scene.set_clip(None)
        
        s = pg.Surface((self.victory_condition.width,
                               self.victory_condition.height),
                              pg.SRCALPHA)
        s.fill((*(0, 100, 103), 127))
        scene.blit(s, self.victory_condition)
        scene.set_clip(self.victory_condition)
        scene.blit(self.victory_condition_surf,
                   (self.victory_condition.x,
                    self.victory_condition.y-self.victory_scroll))
        scene.set_clip(None)
        if self.alter_open:
            pg.draw.rect(scene, (0, 0, 255), self.alter_rect)
            pg.draw.rect(scene, (255, 0, 0), self.alter_exit)
            x = self.scenarios_font.render('x',
                                        True, (255, 255, 255))
            scene.blit(x, x.get_rect(center = self.alter_exit.center))
            for i, y in (('castles', 10), ('heroes', 130), ('bonus', 250)):
                scene.blit(self.scenarios_font.render(i, True,
                                                      (255, 255, 255)),
                           (self.alter_rect.x+190,
                            self.alter_rect.y+y))
        
        
    def update(self):
        super().update()
        self.btn_start.update(self.mouse)
        self.btn_alternative.update(self.mouse)
        
    def _sorted(self, data):
        sizes_keys = tuple(Scenarios.size.keys())
        return sorted(data,
                      key=lambda x: sizes_keys.index(x.get('size', '')))
    
    def _filter(self):
        # разобраться с двойной фильтрацией
        activate_btns = [name for name, btn in zip(Scenarios.size, self.size_btns) if btn.activate]
        if not activate_btns:
            self.data = self.all_data
            self._build_scenarios()
            return None
        self.data = [i for i in self.all_data if i.get('size', '') in activate_btns]
        self.data = self._sorted(self.data)
        self.scrolling = 0
        self._build_surfaces()
        self._scenarios_info(0)
        
    def _build_scenarios(self):
        try:
            with open('scenarios.json', 'r', encoding='utf-8') as s:
                self.all_data = json.load(s)
        except FileNotFoundError:
            self.all_data = [{}]
            print('FileNotFoundError')
        self.data = self._sorted(self.all_data) # сортировка по размеру без условий
        self._build_surfaces()
        
    def _build_surfaces(self):
        self.titles = []
        self.sizes = []
        for i in range(len(self.data)):
            title = self.data[i].get('title', '')
            size = self.data[i].get('size', '')
            self.titles.append(self.scenarios_font.render(title,
                                           True,
                                            (255, 255, 255)))
            size_image = load_img(f'assets/size_{size}.png',
                                  (self.height_row-10,
                                   self.height_row-10))
            self.sizes.append(size_image)
            
    def _scenarios_info(self, index):
        if index >= len(self.data):
            return None
        scenarios = self.data[index]
        name = scenarios.get('title', '')
        picture = scenarios.get('picture_path',
                                'assets/polzynok_unactivate.png')
        description = scenarios.get('description', '')
        enemies = str(len(scenarios.get('enemies', '')))
        allies = str(len(scenarios.get('allies', '')))
        d_condition = scenarios.get('d_condition', 'Потерять всё')
        v_condition = scenarios.get('v_condition', '')
        def build(txt, rect, bg, scroll = 0):
            max_width = rect.width - 10
            max_height = rect.height
            lines = []
            if txt:
                line = ''
                for i in txt.split():
                    current = line + (' ' if line else '') + i
                    if self.scenarios_font.size(current)[0] <= max_width:
                        line = current
                    else:
                        lines.append(line)
                        line = i
                lines.append(line)
            txt_surf = [self.scenarios_font.render(i,
                                                   True,
                                                   (255,
                                                    255,
                                                    255)) for i in lines]
            y = 5
            if not scroll:
                n = 0
                for i in txt_surf:
                    n += i.get_height() + y
                surf_height = n
                if n > max_height:
                    scroll += 100
            surf = pg.Surface((rect.width, surf_height), pg.SRCALPHA)
            surf.fill((*bg, 0))
            for i in txt_surf:
                surf.blit(i, (5, y))
                y += i.get_height() + 5
            return surf, scroll
        self.picture_surf = pg.Surface((self.picture_rect.width,
                                        self.picture_rect.height))
        img_picture = load_img(picture, (self.picture_rect.width,
                                        self.picture_rect.height))
        if not img_picture:
            img_picture = load_img('assets/polzynok_unactivate.png',
                                   (self.picture_rect.width,
                                    self.picture_rect.height))
        self.picture_surf.blit(img_picture, (0, 0))
        self.name_surf = build(name, self.name_rect, (255, 0, 103))[0]
        self.description_surf, self.max_description_scroll = build(description,
                                      self.description_rect,
                                      (0, 255, 103))
        self.allies_surf = build(allies, self.allies_rect,
                                 (255, 255, 103))[0]
        self.enemies_surf = build(enemies, self.enemies_rect,
                                  (0, 0, 103))[0]
        self.defeat_condition_surf, self.max_defeat_condition_scroll = build(d_condition,
                                           self.defeat_condition,
                                           (100, 0, 103))
        self.victory_condition_surf, self.max_victory_condition_scroll = build(v_condition,
                                            self.victory_condition,
                                            (0, 100, 103))
    
    def castle_menu(self, index):
        castle = self.data[index].get('castles',
            [{"title":"Necrptozis",
            "heroes":["Vidomina", "Straker"],
            "bonus":["gold", "resources", "artifact"]}])
        
        e_castle = self.data[index].get('enemies',
            [{"title":"Necrptozis",
            "heroes":["Vidomina", "Straker"],
            "bonus":["gold", "resources", "artifact"]}])
        
        a_castle = self.data[index].get('allies', [])
        hero = castle[0].get('heroes', 'Straker')
        e_hero = castle[0].get('heroes', 'Straker')
        a_hero = castle[0].get('heroes', '') if len(a_castle) > 0 else None
        def build(txt, rect, bg):
            if txt:
                txt_surf = self.castles_font.render(txt,
                                                True,
                                                (255,
                                                255,
                                                255))
            else:
                txt_surf = self.castles_font.render('None',
                                                True,
                                                (255,
                                                255,
                                                255))
            surf = pg.Surface((rect.width, rect.height), pg.SRCALPHA)
            surf.fill((*bg, 0))
#             surf.blit(txt_surf, (rect.width, rect.height))
            return surf, txt_surf
        
        def place(cells, topy):
            total_width = len(cells)*60 + (len(cells)-1)*6 + 60
            palaces = []
            for i, j in enumerate(cells):
                castle_rect = pg.Rect(self.alter_rect.x+36+i*66, topy,
                                   60, 60)
                castle_surf, castle_txt = build(j[0],
                                 castle_rect,
                                 (0, 0, 0))
                txt = castle_txt.get_rect(center=(castle_rect.centerx,
                                                  castle_rect.bottom+5))
                palaces.append({'rect':castle_rect,
                                'surf':castle_surf,
                                'txt':castle_txt,
                                'txt_rect':txt,
                                'type':j[1]})
            return palaces
                
        castles_cells = [(castle[i].get('title', 'labubu'), 'castle') for i in range(len(castle))]
        castles_cells.append(('мне повезёт', 'castle'))
        heroes_cells = [(hero[i], 'hero') for i in range(len(hero))]
        heroes_cells.append(('мне повезёт', 'hero'))
        bonus_cells = [(i, 'bonus') for i in castle[0].get('bonus')]
        bonus_cells.append(('мне повезёт', 'bonus'))
        self.castles_cells = place(castles_cells, self.alter_rect.y+50)
        self.heroes_cells = place(heroes_cells, self.alter_rect.y+170)
        self.bonus_cells = place(bonus_cells, self.alter_rect.y+300)