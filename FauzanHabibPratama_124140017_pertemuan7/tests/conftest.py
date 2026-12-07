import pytest
import webtest
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool

import library_api.models  # noqa: F401  (mendaftarkan model Author dan Book)
from library_api import main
from library_api.models.meta import Base


@pytest.fixture
def engine():
    engine = create_engine(
        'sqlite://',
        poolclass=StaticPool,
        connect_args={'check_same_thread': False},
    )
    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)
    engine.dispose()


@pytest.fixture
def testapp(engine):
    app = main({}, **{'dbengine': engine, 'sqlalchemy.url': 'sqlite://'})
    return webtest.TestApp(app, extra_environ={'HTTP_HOST': 'example.com'})