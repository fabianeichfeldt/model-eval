"""Application factory."""
from quarry.api.routes import Routes
from quarry.api.upload import UploadEndpoint


def create_app(settings):
    routes = Routes()
    upload = UploadEndpoint()
    upload.settings = settings
    routes.register("/upload", upload)
    return routes
