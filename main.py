#---
import turtle as t
import math
import colorsys

# --- Setup ---
W, H = 900, 900
screen = t.Screen()
screen.setup(W, H)
screen.bgcolor("black")

t.hideturtle()
t.speed(0)
t.tracer(0)          # desactivamos auto‑refresco; lo haremos con t.update()
t.colormode(1.0)

pen = t.Turtle(visible=False)
pen.pensize(1)
pen.up()

# --- Parámetros de la curva (hipotrocoide tipo spiro) ---
R, r, d = 220, 60, 80      # radios y distancia del punto
turns = 9                  # vueltas de la curva
steps = 1200               # puntos (suavidad)
theta_max = 2 * math.pi * turns
dt = theta_max / steps

# --- Estado de animación ---
rot = 0.0                  # rotación global (grados)
rot_speed = 0.6            # velocidad de rotación
h_base = 0.50              # tono base (cian)
h_span = 0.06              # amplitud de variación del tono

def curve_point(theta):
    k = (R - r) / r
    x = (R - r) * math.cos(theta) + d * math.cos(k * theta)
    y = (R - r) * math.sin(theta) - d * math.sin(k * theta)
    return x, y

def rotate_point(x, y, deg):
    rad = math.radians(deg)
    c, s = math.cos(rad), math.sin(rad)
    return x*c - y*s, x*s + y*c

def draw_frame():
    global rot
    pen.clear()        # limpia el dibujo previo para que se vea la rotación
    pen.up()

    # primer punto
    theta = 0.0
    x0, y0 = curve_point(theta)
    x0, y0 = rotate_point(x0, y0, rot)
    pen.goto(x0, y0)
    pen.down()

    # trazo continuo con degradado sutil
    for i in range(1, steps+1):
        theta += dt
        x, y = curve_point(theta)
        x, y = rotate_point(x, y, rot)

        # tono muy discreto entre h_base ± h_span/2
        h = h_base + h_span * (i / steps - 0.5)
        color = colorsys.hsv_to_rgb(h % 1.0, 0.7, 1.0)
        pen.pencolor(color)

        pen.goto(x, y)

    # actualiza la pantalla
    t.update()

    # incrementa rotación y agenda el próximo frame
    rot = (rot + rot_speed) % 360
    screen.ontimer(draw_frame, 16)  # ~60 FPS

# inicia animación
draw_frame()
t.done()
