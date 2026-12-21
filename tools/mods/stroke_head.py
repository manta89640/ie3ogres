"""Closed brush tips for travelling trails."""

import math

from hissatsu_kit import billboard, clamp01, cross, dot, smooth, span, sub3, unit


def shade(u, v):
    angle = math.atan2(v, u)
    rim = 0.93 + 0.018 * math.sin(5 * angle) + 0.012 * math.sin(9 * angle)
    r = math.hypot(u, v) / rim
    alpha = smooth(span(r, 0.43, 0.54)) * (1.0 - smooth(span(r, 0.92, 1.0)))
    heat = 1.0 - smooth(span(r, 0.56, 0.98))
    return clamp01(heat + 0.06 * math.sin(3 * angle)), alpha


def ball_pose(pos, eye, axis, scale, radius, stroke_width):
    # Project the stretched ball onto the camera plane so the rim follows its silhouette.
    view = unit(sub3(eye, pos))
    depth = dot(view, axis)
    width = radius * scale[0]
    length = math.hypot(width * depth, radius * scale[2] * math.sqrt(clamp01(1.0 - depth * depth)))
    rot = billboard(pos, eye, up=cross(view, axis))
    return rot, [length + 0.78 * width, max(1.75 * width, 0.38 * stroke_width), 1.0]
