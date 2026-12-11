class Settings():
    def __init__(self):
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (0,0,0)

        self.ship_height = 90
        self.ship_width = 75
        self.ship_speed = 5
        self.ship_limit = 3

        self.alien_width = 100
        self.alien_height = 50
        self.alien_speed = 1.5
        self.fleet_drop_speed = 10
        self.fleet_direction = 1


        self.bullet_speed = 8
        self.bullet_width = 5
        self.bullet_height = 15
        self.bullet_color = (200,0,200)
        self.bullets_allowed = 3
        self.speedup_scale = 1.15
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        self.ship_speed = 5
        self.bullet_speed = 8
        self.alien_speed = 1.5
        self.fleet_direction = 1
        self.alien_points = 50

    def increase_speed(self):
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        
        