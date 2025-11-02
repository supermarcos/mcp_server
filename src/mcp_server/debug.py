# Add debugpy support for remote debugging
try:
    import debugpy
    # 5678 is the default attach port in the VS Code debug configurations
    debugpy.listen(("0.0.0.0", 5678))
    print("⚡ debugpy listening on port 5678")
except ImportError:
    print("debugpy not available")