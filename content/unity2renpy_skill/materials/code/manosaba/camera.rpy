# Native camera matrices interpolate source world offset and frustum size.
# Project design pixels / original 14.4-world-unit vertical frustum = 75.
default manosaba_camera_state = (0.0, 0.0, 0.0)
default manosaba_camera_transition = ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0), 0.0, "linear")
default manosaba_camera_shake_state = None
default manosaba_background_shake_state = None

init -10 python:
    import math as _manosaba_camera_math
    import time as _manosaba_camera_time

    def _manosaba_shake_offset(state, elapsed=None):
        if not state:
            return 0.0
        if elapsed is None:
            elapsed = max(0.0, _manosaba_camera_time.monotonic() - state["started"])
        if elapsed >= state["duration"]:
            return 0.0
        left = elapsed
        previous = 0.0
        continuous = state.get("continuous", False)
        for offset, duration in state["offsets"]:
            if duration <= 0.0:
                continue
            if left <= duration:
                p = max(0.0, min(1.0, left / duration))
                if continuous:
                    return previous + (offset - previous) * p*p*(3.0-2.0*p)
                return offset * (1.0 - abs(2.0 * p - 1.0))
            left -= duration
            previous = offset
        return 0.0

    def _manosaba_camera_matrix(x, y, source_zoom):
        # Native SetCameraZoom 0x48FE8C clamps each projected tween sample.
        # Keep the logical target (including Zoom=1) for inheritance and timing.
        # float32(0.99), read from original GameAssembly RVA 0x2AEA910.
        shake = store.manosaba_camera_shake_state
        if shake:
            elapsed = max(0.0, _manosaba_camera_time.monotonic() - shake["started"])
            duration = shake["duration"]
            if duration <= 0.0 or elapsed >= duration:
                store.manosaba_camera_shake_state = None
            else:
                offset = _manosaba_shake_offset(shake)
                if shake["horizontal"]:
                    x += offset / 100.0
                if shake["vertical"]:
                    y += offset / 100.0
        projected_zoom = min(0.9900000095367432, max(0.0, source_zoom))
        scale = 1.0/(1.0-projected_zoom)
        return Matrix.scale(scale, scale, 1.0) * Matrix.offset(-75.0*x, 75.0*y, 0.0)

    class ManosabaCameraMatrix(TransformMatrix, DictEquality):
        nargs = 3
        function = staticmethod(_manosaba_camera_matrix)

    class ManosabaCameraSmoothStep:
        def __call__(self, t):
            return t*t*(3.0-2.0*t)

    class ManosabaBackgroundShake:
        def __call__(self, trans, st, at):
            state = store.manosaba_background_shake_state
            if not state:
                trans.xoffset = trans.yoffset = 0
                return None
            now = _manosaba_camera_time.monotonic()
            if state["started"] is None:
                # Start the short shake on the first background frame.
                state = dict(state, started=now)
                store.manosaba_background_shake_state = state
            elapsed = max(0.0, now - state["started"])
            if elapsed >= state["duration"]:
                store.manosaba_background_shake_state = None
                trans.xoffset = 0
                trans.yoffset = 0
                return None
            offset = _manosaba_shake_offset(state, elapsed) * state.get("pixels_per_unit", 1.0)
            vertical_offset = -offset if state.get("continuous") else offset
            trans.xoffset = offset if state["horizontal"] else 0
            trans.yoffset = vertical_offset if state["vertical"] else 0
            return 0.0

    def _manosaba_prefab_camera_shake(trans, st, at):
        state = store.manosaba_camera_shake_state
        if not state or _manosaba_camera_time.monotonic() >= state["started"] + state["duration"]:
            trans.xoffset = trans.yoffset = 0
            return None
        offset = _manosaba_shake_offset(state) * .75
        trans.xoffset = -offset if state["horizontal"] else 0
        trans.yoffset = offset if state["vertical"] else 0
        return 0.0

    # show_layer_at expects a Transform displayable.  Keep the callback's
    # trans/st/at signature, but wrap it so the layer pipeline does not call
    # the callback as a one-argument layer transform.
    manosaba_background_shake_transform = renpy.display.transform.Transform(
        function=ManosabaBackgroundShake()
    )

    def manosaba_camera_update(seconds=0.3, curve="linear", **changes):
        old = store.manosaba_camera_state
        new = tuple(changes.get(k, old[i]) for i,k in enumerate(("x", "y", "source_zoom")))
        # Source Lazy=false: completing a prior tween precedes a new target.
        store.manosaba_camera_transition = (old, new, seconds, curve)
        store.manosaba_camera_state = new

    def manosaba_camera_pose():
        old, new, seconds, curve = store.manosaba_camera_transition
        warper = ManosabaCameraSmoothStep() if curve == "smoothstep" else _warper.linear
        return manosaba_camera_motion(old, new, seconds, warper)

    _manosaba_spawn_defaults = {
        "camera": {"count": 3, "duration": 0.15, "duration_variation": 0.25,
                   "amplitude": 0.5, "amplitude_variation": 0.5,
                   "horizontal": False, "vertical": True},
        "background": {"count": 3, "duration": 0.15, "duration_variation": 0.25,
                       "amplitude": 0.5, "amplitude_variation": 0.5,
                       "horizontal": False, "vertical": True},
        "character": {"count": 3, "duration": 0.12, "duration_variation": 0.2,
                      "amplitude": 0.5, "amplitude_variation": 0.2,
                      "horizontal": False, "vertical": True},
    }

    def _manosaba_spawn_number(text):
        try:
            return float(str(text).strip())
        except (TypeError, ValueError):
            return None

    def _manosaba_spawn_spec(raw_values=()):
        """Decode Naninovel SpawnShake's assigned positional fields.

        The command omits unassigned fields. An integral first numeric token is
        ShakeCount; the following decimal tokens are ShakeDuration and then
        ShakeAmplitude. Duration/AmplitudeVariation are currently never
        explicitly assigned by the source commands, so their asset defaults
        remain in force. Booleans are ShakeHorizontally then ShakeVertically.
        """
        values = list(raw_values or ())
        target = str(values[0]).strip() if values else "Camera"
        key = "camera" if target.lower() in ("", "camera") else (
            "background" if target.lower() == "mainbackground" else "character")
        spec = dict(_manosaba_spawn_defaults[key])
        spec.update(target=target, raw_values=tuple(values), explicit={})
        nums, bools = [], []
        for value in values[1:]:
            text = str(value).strip()
            low = text.lower()
            if low in ("true", "false"):
                bools.append(low == "true")
                continue
            number = _manosaba_spawn_number(text)
            if number is not None:
                nums.append((text, number))
        if nums and nums[0][0].lstrip("+-").isdigit():
            spec["count"] = max(0, int(nums.pop(0)[1]))
            spec["explicit"]["count"] = True
        if nums:
            spec["duration"] = max(0.0, nums.pop(0)[1])
            spec["explicit"]["duration"] = True
        if nums:
            spec["amplitude"] = max(0.0, nums.pop(0)[1])
            spec["explicit"]["amplitude"] = True
        if bools:
            spec["horizontal"] = bools[0]
            spec["explicit"]["horizontal"] = True
        if len(bools) > 1:
            spec["vertical"] = bools[1]
            spec["explicit"]["vertical"] = True
        return spec

    def _manosaba_spawn_offsets(spec):
        count = max(0, int(spec["count"]))
        amplitude = float(spec["amplitude"])
        # ShakeTransform's variation is randomized by the native runtime. Keep
        # the source defaults and deterministic alternating samples on the
        # display side until a native PRNG trace is available.
        values = []
        for i in range(count):
            sign = -1.0 if i % 2 == 0 else 1.0
            values.append((sign * amplitude, max(0.0, float(spec["duration"]))))
            values.append((0.0, max(0.0, float(spec["duration"]))))
        return values

    def _manosaba_camera_shake_spec(spec, wait=False):
        offsets = _manosaba_spawn_offsets(spec)
        total = sum(duration for _, duration in offsets)
        store.manosaba_camera_shake_state = {
            "started": _manosaba_camera_time.monotonic(),
            "count": spec["count"],
            "duration": max(0.0, total),
            "period": max(0.0, float(spec["duration"])),
            "amplitude": float(spec["amplitude"]),
            "horizontal": bool(spec["horizontal"]),
            "vertical": bool(spec["vertical"]),
            "offsets": tuple(offsets),
            "raw_values": tuple(spec["raw_values"]),
        }
        renpy.restart_interaction()
        if wait and total > 0.0:
            renpy.pause(total, hard=True)

    def manosaba_spawn_shake_raw(raw_values=(), wait=False):
        spec = _manosaba_spawn_spec(raw_values)
        target = str(spec["target"]).lower()
        if target in ("", "camera"):
            _manosaba_camera_shake_spec(spec, wait=wait)
            return
        if target == "mainbackground":
            # ShakeSequence moves to -half delta, +delta, then the origin.
            # All three SmoothStep tweens follow one another without a hold.
            period, amplitude = spec["duration"], spec["amplitude"]
            cycle = ((-amplitude*.5, period*.25), (amplitude, period*.5), (0.0, period*.25))
            offsets = cycle * spec["count"]
            total = period * spec["count"]
            store.manosaba_background_shake_state = {
                "started": None,
                "duration": total,
                "period": period,
                "amplitude": amplitude,
                "pixels_per_unit": config.screen_height / 14.4,
                "horizontal": bool(spec["horizontal"]),
                "vertical": bool(spec["vertical"]),
                "offsets": offsets,
                "continuous": True,
                "raw_values": tuple(spec["raw_values"]),
            }
            # The scene renderer already applies the shake to MainBackground.
            if not renpy.showing("mainbackground", layer="story_actors"):
                renpy.show_layer_at([manosaba_background_shake_transform], layer="master")
            renpy.restart_interaction()
            if wait and total > 0.0:
                renpy.pause(total, hard=True)
            return
        # Ordinary actors use the same source shake fields. Trial-only/custom
        # Renderer targets are intentionally left to their stage implementation.
        tag = target
        if renpy.showing(tag, layer="story_actors") and tag in store.manosaba_actor_positions:
            base = manosaba_actor_current(tag)
            xkeys, ykeys, durations = [base["x"]], [base["y"]], []
            for offset, duration in _manosaba_spawn_offsets(spec):
                xkeys.append(base["x"] + (offset / 100.0 if spec["horizontal"] else 0.0))
                ykeys.append(base["y"] + (offset / 100.0 if spec["vertical"] else 0.0))
                durations.append(duration)
            manosaba_actor_animate(tag, {"x": tuple(xkeys), "y": tuple(ykeys)}, durations=tuple(durations))
            if wait and durations:
                renpy.pause(sum(durations), hard=True)

    def manosaba_background_emote_shake(wait=False):
        """Apply the typed WitchTrials.Views.EmoteShake Stills track.

        EmoteShake stores explicit scene-position-X samples and per-segment
        durations. `Stills` resolves to the background renderer, so it uses
        the master layer transform rather than an actor tag.
        """
        offsets = ((-0.6, 0.05), (0.6, 0.05), (-0.6, 0.05),
                   (0.6, 0.05), (-0.4, 0.05), (0.4, 0.05), (0.0, 0.05))
        store.manosaba_background_shake_state = {
            "started": _manosaba_camera_time.monotonic(),
            "duration": sum(duration for _, duration in offsets),
            "period": 0.05,
            "amplitude": 0.6,
            "horizontal": True,
            "vertical": False,
            "offsets": offsets,
            "raw_values": ("Stills", "EmoteShake"),
        }
        renpy.show_layer_at([manosaba_background_shake_transform], layer="master")
        renpy.restart_interaction()
        if wait:
            renpy.pause(store.manosaba_background_shake_state["duration"], hard=True)

    def manosaba_camera_shake_raw(raw_values=(), wait=False):
        # Compatibility name retained for already-generated story files.
        manosaba_spawn_shake_raw(raw_values, wait=wait)

transform manosaba_camera_motion(old, new, seconds, curve):
    subpixel True
    matrixanchor (0.5, 0.5)
    matrixtransform ManosabaCameraMatrix(*old)
    warp curve seconds matrixtransform ManosabaCameraMatrix(*new)

transform manosaba_prefab_camera_shake:
    subpixel True
    function _manosaba_prefab_camera_shake
