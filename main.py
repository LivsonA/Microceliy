import arcade
import math

WIDTH = 800
HEIGHT = 600
CENTER_SPORE_X = 300
CENTER_SPORE_Y = 400
ALL_POINTS = []
SPORE_RADIUS = 20


def inside_spore(x, y):
    return (
            (x - CENTER_SPORE_X) ** 2 +
            (y - CENTER_SPORE_Y) ** 2
            <= SPORE_RADIUS ** 2
    )


class Gif:
    def __init__(self, start):
        self.points = [start]
        self.connect_with_other_gif = False
        ALL_POINTS.append((self, start[0], start[1]))

    def grow(self, target_x, target_y, delta_time, speed=240.0):
        x, y = self.points[-1]
        dx = target_x - x
        dy = target_y - y
        distance = math.hypot(dx, dy)

        if distance < 2:
            return

        step = min(distance, speed * delta_time)
        nx = x + dx / distance * step
        ny = y + dy / distance * step
        if self.hit(nx, ny):
            self.connect_with_other_gif = True
        else:
            self.points.append((
                nx, ny
            ))
            ALL_POINTS.append((self, nx, ny))

    def hit(self, x, y):
        radius = 16
        for ex, ey in self.points[:-4]:
            if (x - ex) ** 2 + (y - ey) ** 2 <= radius:
                return True
        for branch, ex, ey in ALL_POINTS:
            if branch == self:
                continue
            if inside_spore(ex, ey):
                continue
            else:
                if (x - ex) ** 2 + (y - ey) ** 2 <= radius:
                    return True

    def draw(self):
        if len(self.points) >= 2:
            arcade.draw_line_strip(self.points, arcade.color.WHITE, 3)

        x, y = self.points[-1]
        arcade.draw_circle_filled(x, y, 3, arcade.color.GREEN)


class Spore:
    def __init__(self):
        self.center_x = CENTER_SPORE_X
        self.center_y = CENTER_SPORE_Y

    def draw(self):
        arcade.draw_circle_filled(
            self.center_x,
            self.center_y,
            SPORE_RADIUS,
            arcade.color.WHITE
        )


class Microceliy(arcade.Window):
    def __init__(self, width, height, title, resizable=True):
        super().__init__(width, height, title, resizable=resizable)
        arcade.set_background_color(arcade.color.BLACK)

    def setup(self):
        self.gif_list = []
        self.spore = Spore()

        self.growing_gif = 0
        self.mouse_x = CENTER_SPORE_X
        self.mouse_y = CENTER_SPORE_Y
        self.growth_speed = 240.0

    def on_draw(self):
        self.clear()

        for g in self.gif_list:
            g.draw()

        self.spore.draw()

    def on_update(self, delta_time):
        if self.growing_gif:
            self.growing_gif.grow(
                self.mouse_x,
                self.mouse_y,
                delta_time,
                self.growth_speed
            )
            if self.growing_gif.connect_with_other_gif:
                self.growing_gif = 0

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.mouse_x = x
            self.mouse_y = y
            if arcade.get_pixel(x, y) == (255, 255, 255):
                print(1)
                branch_gif = Gif((x, y))
                self.gif_list.append(branch_gif)
                self.growing_gif = branch_gif
            else:
                new_gif = Gif((CENTER_SPORE_X, CENTER_SPORE_Y))
                self.gif_list.append(new_gif)
                self.growing_gif = new_gif

    def on_mouse_release(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.growing_gif = 0

    def on_mouse_motion(self, x, y, dx, dy):
        self.mouse_x = x
        self.mouse_y = y


def main():
    game = Microceliy(WIDTH, HEIGHT, title="Microceliy Game")
    game.setup()
    arcade.run()


if __name__ == "__main__":
    main()
