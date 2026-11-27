init python:
    build.name="DimensionLovers"
    build.version="0.1.7"
    build.classify("**/saves/**", None)
    build.classify("**/persistent", None)
    build.classify("**/persistent.*", None)
    build.classify("**/*.save", None)
    build.classify("**/tests*", None)
    build.classify("**/testdata/**", None)
    build.classify("**/__pycache__/**", None)
    build.classify("**/*.pyc", None)
    build.classify("**/*.log", None)
    build.classify("**/*.keystore", None)
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
