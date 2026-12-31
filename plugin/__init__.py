# if the name isn't plugin, it's likely LocalAudioYomichanRemote (or LocalAudioDev for the original add-on)
# (meaning it was ran by Anki!)
# This if statement prevents the functions from automatically running
# and essentially starting the server again
if __name__ != "plugin":
    from aqt import mw
    from aqt.utils import showWarning

    from .consts import PORT
    from .server import run_server
    from .gui import init_gui

    addon_config = mw.addonManager.getConfig(__name__) or {}
    server_port = addon_config.get("port", PORT)

    if not run_server(port=server_port):
        showWarning(
            "Local Audio Server (Remote) could not start. "
            "The port may already be in use (for example by the original "
            "'Local Audio Server for Yomichan' add-on). Disable the other add-on "
            "or change the port in this add-on's config, then restart Anki."
        )
    init_gui()
