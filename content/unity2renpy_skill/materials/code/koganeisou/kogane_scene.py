"""Small, immutable scene recipes. No Ren'Py objects or decoded media here."""

from math import cos, isfinite, sin, pi, floor
from typing import NamedTuple


class ImageAsset(NamedTuple):
    """A direct file reference plus the original Sprite's logical geometry."""
    path: str
    size: tuple
    offset: tuple = (0, 0)
    blend: str = ""
    # File sharing must not collapse the original sprite's switch identity.
    # Empty means its direct path already identifies the source asset.
    identity: str = ""


class Pose(NamedTuple):
    x: float = 0.0
    y: float = 0.0
    scale: float = 1.0
    rotation: float = 0.0
    alpha: float = 0.0
    order: int = 0


class Segment(NamedTuple):
    duration: float
    origin: Pose
    target: Pose
    ease: int = 0


class Slot(NamedTuple):
    key: str
    assets: tuple = ()
    size: tuple = (0, 0)
    pose: Pose = Pose()
    track: tuple = ()
    animation: tuple = ()
    repeat: int = 1
    keep_end: bool = False
    started: float = 0.0
    visible: bool = False
    previous: tuple = ()
    crossfade: float = 0.0
    animation_started: float = 0.0
    hiding: bool = False
    hide_wait: bool = True
    converge: bool = False


class Scene(NamedTuple):
    slots: tuple = ()
    capture: tuple = ()
    capture_start: float = 0.0
    capture_duration: float = -1.0
    filter_values: tuple = ()
    epoch: float = 0.0
    filter_track: tuple = ()


def image_layers(assets):
    for expression in assets:
        if isinstance(expression, ImageAsset):
            yield expression, expression.blend
            continue
        for layer in expression.split("+"):
            name, _, blend = layer.partition("|")
            if not name or blend not in ("", "multiply", "screen"):
                raise ValueError(f"Unsupported image layer: {layer!r}")
            yield name, blend


def project_center(pose, size):
    """Project the original SpriteRenderer center to the 1920x1080 canvas.

    SpritesAsset.CalcSize puts the renderer at (0, height/200) Unity units.
    ImageTransformer uses T(center) S T(position-center) R T(origin), with
    default center=(0,540) pixels and origin=0. The Contents parent is at
    y=-5.4 units; CameraScaler uses 100 pixels/unit. Retaining this chain
    also keeps scaling/rotation about the source pivot instead of the PNG
    center. Evidence: reference/actor_geometry/native-disassembly.txt.
    """
    half_height = size[1] / 2.0
    local_x = -sin(pose.rotation) * half_height
    local_y = cos(pose.rotation) * half_height
    return (960.0 + pose.scale * (pose.x + local_x),
            540.0 - pose.scale * (pose.y - 540.0 + local_y))


def sample_filter_settings(scene, now):
    """Bloom intensity, DOF, threshold and scatter on the original clock."""
    values = dict(scene.filter_values)

    def level(source, name):
        return float(source.get(name, {}).get("intensity", 0.0))

    bloom = values.get("bloom", {})
    target = (level(values, "bloom"), level(values, "dof"),
              float(bloom.get("threshold", 0.0)), float(bloom.get("scatter", 0.0)))
    if not scene.filter_track:
        return target

    started, duration, origin, destination = scene.filter_track
    if duration <= 0 or now >= started + duration:
        return destination

    fraction = max(0.0, min(1.0, (now - started) / duration))
    return tuple(a + (b - a) * fraction for a, b in zip(origin, destination))


def sample_filter_levels(scene, now):
    return sample_filter_settings(scene, now)[:2]


def update_pose(pose, movement, size):
    for key, value in movement.items():
        if type(value) in (int, float) and not isfinite(value):
            raise ValueError(f"Nonfinite movement {key}")
    # momentX/Y are compiler annotations on the already-expanded ^/_ bounce
    # segments. Movement.GetX/GetY use abs/pivot; those flags add no transform.
    for field in ("originX", "originY", "centerX", "centerY"):
        if movement.get(field):
            raise ValueError(f"Unsupported movement {field}: {movement[field]}")
    if movement.get("easeType", 0) not in (0, 22, 24):
        raise ValueError(f"Unsupported easing: {movement['easeType']}")
    values = pose._asdict()
    for key in values:
        value = movement.get(key, 0)
        flag = "abs" + key[0].upper() + key[1:]
        if key == "x":
            value += size[0] * movement.get("pivotX", 0)
        elif key == "y":
            value += size[1] * movement.get("pivotY", 0)
        values[key] = value if movement.get(flag) else values[key] + value
    return Pose(**values)


def make_track(pose, movements, size):
    segments = []
    for movement in movements:
        seconds = movement.get("duration", 0)
        if not isfinite(seconds) or seconds < 0:
            raise ValueError(f"Invalid movement duration: {seconds}")
        target = update_pose(pose, movement, size)
        segments.append(Segment(seconds, pose, target, movement.get("easeType", 0)))
        pose = target
    return tuple(segments)


def track_duration(track):
    return sum(segment.duration for segment in track)


def alpha_track_duration(movements):
    """Return when the last explicit alpha movement finishes."""
    elapsed = 0.0
    alpha_end = 0.0
    for movement in movements:
        duration = movement.get("duration", 0.0)
        if movement.get("absAlpha") or movement.get("alpha", 0.0) != 0.0:
            alpha_end = elapsed + duration
        elapsed += duration
    return alpha_end


def sample_track(track, elapsed, default, envelope=1.0, noise_tick=0):
    for segment in track:
        if segment.duration and elapsed < segment.duration:
            fraction = max(0.0, elapsed / segment.duration)
            if segment.ease == 22:  # Engine.Utils.Animation.Easing.Sine
                fraction = sin(2.0 * pi * fraction)
            if segment.ease == 24:  # Random shake, independently on each axis
                def noise(axis):
                    value = sin((noise_tick + 1) * 12.9898 + (axis + 1) * 78.233) * 43758.5453
                    return (2.0 * (value - floor(value)) - 1.0) * envelope
                return Pose(*(a + (b - a) * noise(axis)
                              for axis, (a, b) in enumerate(zip(segment.origin, segment.target))))
            fraction *= envelope
            return Pose(*(a + (b - a) * fraction for a, b in zip(segment.origin, segment.target)))
        elapsed -= segment.duration
        default = segment.target
    return default


def hide_finished(slot, now):
    return slot.hiding and now >= slot.started + track_duration(slot.track)


def complete_hide(slot, now):
    # ImageComponent.Exit(hide) unloads the image and restores transform defaults.
    # A transparent move is different: its transform must survive the next show.
    return Slot(slot.key) if hide_finished(slot, now) else slot


def sample_slot(slot, now):
    if hide_finished(slot, now):
        return Pose()
    elapsed = max(0, now - slot.started)
    pose = sample_track(slot.track, elapsed, slot.pose)
    if slot.animation:
        animation_elapsed = max(0, now - slot.animation_started)
        duration = track_duration(slot.animation)
        repeats = slot.repeat
        if duration > 0 and (repeats < 1 or animation_elapsed < duration * repeats):
            envelope = max(0.0, 1.0 - animation_elapsed / (duration * repeats)) if slot.converge and repeats > 0 else 1.0
            anim = sample_track(slot.animation, animation_elapsed % duration,
                                Pose(alpha=slot.animation[0].origin.alpha), envelope,
                                int(animation_elapsed * 60.0))
        elif slot.keep_end:
            anim = slot.animation[-1].target
        else:
            anim = Pose(alpha=slot.animation[0].origin.alpha)
        pose = Pose(pose.x + anim.x, pose.y + anim.y, pose.scale * anim.scale,
                    pose.rotation + anim.rotation, anim.alpha, pose.order)
    return pose


def is_moving(slot, now):
    if not slot.visible or hide_finished(slot, now):
        return False
    if slot.previous and now < slot.started + slot.crossfade:
        return True
    if now < slot.started + track_duration(slot.track):
        return True
    duration = track_duration(slot.animation)
    return duration > 0 and (slot.repeat < 1 or now < slot.animation_started + duration * slot.repeat)


def freeze(slot, now):
    slot = complete_hide(slot, now)
    return slot._replace(pose=sample_slot(slot, now), track=(), animation=(),
                         started=now, previous=(), crossfade=0, hiding=False)


def resume_elapsed(scene, elapsed):
    """Resume a saved interaction's visual progress on its restored clock.

    Ren'Py restores the statement's start time. Shift recipe start times by
    the elapsed part of that interaction, preserving ongoing tracks/loops.
    """
    def shift(slot):
        return slot._replace(started=slot.started - elapsed,
                             animation_started=slot.animation_started - elapsed)
    filter_track = scene.filter_track
    if filter_track:
        started, duration, origin, target = filter_track
        filter_track = (started - elapsed, duration, origin, target)
    return scene._replace(slots=tuple(shift(s) for s in scene.slots),
        capture=tuple(shift(s) for s in scene.capture), capture_start=scene.capture_start - elapsed,
        filter_track=filter_track)


def release_finished(scene, now):
    """Drop expired snapshots without changing live motion or older recipes.

    Old scenes remain valid rollback checkpoints; only the new scene stops
    predicting images that can no longer contribute to its composition.
    """
    slots = tuple(s._replace(previous=(), crossfade=0)
                  if s.previous and now >= s.started + s.crossfade else s
                  for s in scene.slots)
    expired = bool(scene.capture) and scene.capture_duration >= 0 and (
        now >= scene.capture_start + scene.capture_duration)
    filter_track = scene.filter_track
    filter_expired = bool(filter_track) and now >= filter_track[0] + filter_track[1]
    if slots == scene.slots and not expired and not filter_expired:
        return scene
    return scene._replace(slots=slots, capture=() if expired else scene.capture,
                          capture_duration=0 if expired else scene.capture_duration,
                          filter_track=() if filter_expired else filter_track, epoch=now)


def finish_group(scene, now):
    """Run hide Exit after a blocking group, including a dismissed wait."""
    slots = tuple(Slot(s.key) if s.hiding and s.hide_wait else complete_hide(s, now)
                  for s in scene.slots)
    scene = scene._replace(slots=slots, epoch=now) if slots != scene.slots else scene
    return release_finished(scene, now)


def settle(scene, now):
    """Commit movement endpoints when the engine skips an interaction."""
    slots = []
    for slot in scene.slots:
        if slot.hiding:
            slots.append(Slot(slot.key))
            continue
        pose = slot.track[-1].target if slot.track else slot.pose
        looping = bool(slot.animation) and slot.repeat < 1 and track_duration(slot.animation) > 0
        if slot.animation and slot.keep_end and not looping:
            anim = slot.animation[-1].target
            pose = Pose(pose.x + anim.x, pose.y + anim.y, pose.scale * anim.scale,
                        pose.rotation + anim.rotation, anim.alpha, pose.order)
        slots.append(slot._replace(pose=pose, track=(), animation=slot.animation if looping else (), previous=(),
                                   crossfade=0, started=now, visible=slot.visible))
    return scene._replace(slots=tuple(slots), capture=(), capture_duration=0,
                          filter_track=(), epoch=now)


def update_sprite(scene, target_key, assets, params, seconds, now, *, hiding=False, moving=False, stopping=False):
    """The validated sprite geometry/animation algorithm, callable from show/hide."""
    scene = release_finished(scene, now)
    slots = {s.key: complete_hide(s, now) for s in scene.slots}
    action = "stopMovement" if stopping else "hide" if hiding else "move" if moving else "show"
    params = dict(params, assets=assets)
    wait = 0.0
    slot = slots.get(target_key, Slot(target_key))
    pose = sample_slot(slot, now)
    if action == "stopMovement":
        slots[target_key] = freeze(slot, now)
        return scene._replace(slots=tuple(slots.values())), 0.0
    if params.get("keepAnimationMode") and not params.get("animation"):
        pose = sample_track(slot.track, max(0, now - slot.started), slot.pose)
    if action == "show" and not slot.visible:
        pose = pose._replace(alpha=0)
    assets = tuple(params.get("assets", ())) or slot.assets
    if not assets and action == "show":
        raise ValueError(f"{target_key}: no image to {action}")
    movements = params.get("movements", ())
    alpha_duration = alpha_track_duration(movements)
    changing_assets = action == "show" and slot.visible and slot.assets != assets
    previous = ()
    replacement_duration = 0.0
    if changing_assets:
        # SpritesAsset.Apply keeps the current image as its sub
        # image and installs the new one as the main image. A
        # timed alpha movement supplies the fade duration. Direct
        # replacements still crossfade for the command's TIME;
        # use 400 ms when the source provides neither duration.
        replacement_duration = (alpha_duration if alpha_duration > 0 else
                                seconds if seconds > 0 else 0.4)
        alpha_driven = alpha_duration > 0
        previous_pose = pose._replace(alpha=1.0) if alpha_driven else pose
        if alpha_driven and not params.get("location", {}).get("absAlpha"):
            pose = pose._replace(alpha=1.0 - pose.alpha)
        previous = (slot.assets, previous_pose, alpha_driven)
    dimensions = [name.size
                  for name, _ in image_layers(assets)]
    size = (max((s[0] for s in dimensions), default=slot.size[0]),
            max((s[1] for s in dimensions), default=slot.size[1]))
    pose = update_pose(pose, params.get("location", {}), size)
    track = make_track(pose, movements, size)
    animation_data = params.get("animation", ())
    if params.get("keepAnimationMode") and not animation_data:
        # Rebase the existing animation at its current phase.
        animation = slot.animation
        animation_started = slot.animation_started
    else:
        # Animation writes the same ImageComponent alpha as
        # movements (UpdateAnimation -> SetTime), not a second
        # multiplier. Start its alpha curve at the current value.
        animation = make_track(Pose(alpha=pose.alpha), animation_data, size)
        animation_started = now
    if params.get("spriteSheet", {}).get("count") or params.get("isFixed"):
        raise ValueError("Sprite sheets/fixed projection are not used by this trial adapter")
    if params.get("mask"):
        raise ValueError("Image masks need an explicit adapter")
    duration = track_duration(track)
    updated = Slot(target_key, assets, size, pose, track, animation,
                   params.get("animationRepeat", 1), bool(params.get("animationEndMode")),
                   now, bool(assets),
                   previous, replacement_duration,
                   animation_started, action == "hide",
                   not params.get("waitMode"), bool(params.get("animationConverge")))
    updated = complete_hide(updated, now)
    slots[target_key] = updated
    clone = params.get("clone")
    if clone:
        # ImageComponent backs up the old instance before show;
        # the parallel clone.hide fades that snapshot out.
        slots[clone] = freeze(slot, now)._replace(key=clone)
    if not params.get("waitMode"):
        wait = max(wait, duration, seconds)
    return scene._replace(slots=tuple(slots.values()), epoch=now), wait
