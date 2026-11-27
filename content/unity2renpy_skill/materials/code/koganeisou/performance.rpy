# Ren'Py 8.6.2 owns glyph, decoded-image, texture and shader lifetimes.
# Keep large CJK faces streamed by HarfBuzz instead of buffering whole files.
init -10 python:
    config.font_memory_buffer_size = 2 * 1024 * 1024
    config.cache_surfaces = False
    # Native driver-specific program binaries are validated by the renderer;
    # unsupported drivers fall back to normal compilation automatically.
    config.gl_program_cache = True

    def kg_defer_persistent_save():
        # 8.6.2's check_update_task picks this up cooperatively during idle.
        # Keep the click/EOF path free of synchronous pickle/compress/disk IO.
        renpy.persistent.pending_save = True

    def kogane_predict_text_shader():
        # The mask is constructed in render(), outside normal screen-tree
        # prediction. Compile this one combination during native idle work.
        renpy.start_predict_shader("renpy.texture", "kogane.text_mask")

    config.start_callbacks.append(kogane_predict_text_shader)
