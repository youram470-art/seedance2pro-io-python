HOMEPAGE = "https://seedance2pro.io"
DOCUMENTATION = "https://seedance2pro.io/docs"
PACKAGE = "seedance2pro-io"
REPOSITORY = "https://github.com/youram470-art/seedance2pro-io-python"
LOCAL_REPOSITORY = "/Users/mac/Documents/code/seedance2_new"
CONTENT_PATH = "content/blog"
APP_PATH = "src/app"


def hello() -> str:
    return "hello from seedance2pro.io"


def get_site_info() -> dict:
    return {
        "name": "seedance2pro.io",
        "homepage": HOMEPAGE,
        "documentation": DOCUMENTATION,
        "package": PACKAGE,
        "repository": REPOSITORY,
        "local_repository": LOCAL_REPOSITORY,
        "content_path": CONTENT_PATH,
        "app_path": APP_PATH,
    }
