# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import functools

import utilo

import ltk_data


def compile_names(update: bool = False):
    if todo(update=update):
        utilo.debug('compile names')
    else:
        utilo.debug('nothing to compile')
    for path in todo(update=update):
        ltk_data.pickler(path)


def todo(update: bool = False):
    """\
    >>> next(todo(update=True))
    '.../ltk_data/data/corpora/names/family'
    """
    for item in (
            ltk_data.NAMES_FAMILY,
            ltk_data.NAMES_FEMALE,
            ltk_data.NAMES_MALE,
    ):
        if not update and utilo.exists(ltk_data.picklepath(item)):
            continue
        yield item


class LazyNames:
    """\
    >>> 'Fahrendholz' in ltk_data.NAME_FAMILY
    True
    >>> len(ltk_data.NAME_FAMILY)
    18
    >>> 2 in LazyNames(__file__) | {1, 2, 3}
    True
    """

    # TODO: USE UTILO CODE?
    def __init__(self, filename):
        self.filename = filename

    @functools.cached_property
    def data(self):
        return ltk_data.load_dict(self.filename)

    def __getattr__(self, name):
        return getattr(self.data, name)

    def __iter__(self):
        return iter(self.data)

    def __len__(self):
        return len(self.data)

    def __or__(self, data):
        return self.data | data

    # def __getitem__(self, index):
    #     return self.data[index]

    def __contains__(self, item):
        return item in self.data
