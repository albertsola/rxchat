import reflex as rx

config = rx.Config(
    app_name="rxchat_demo",
    plugins=[rx.plugins.RadixThemesPlugin()],
    disable_plugins=[rx.plugins.SitemapPlugin],
)
