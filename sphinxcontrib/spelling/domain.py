from typing import ClassVar

from sphinx.domains import Domain

from . import directive, role


class SpellingDomain(Domain):
    name = "spelling"
    label = "Spelling Checker"
    directives: ClassVar = {
        "word-list": directive.SpellingDirective,
    }
    roles: ClassVar = {"word": role.spelling_word, "ignore": role.spelling_ignore}

    def get_objects(self):
        return []

    def resolve_xref(self, env, fromdocname, builder, typ, target, node, contnode):
        """resolve cross reference"""
        return

    def resolve_any_xref(self, env, fromdocname, builder, target, node, contnode):
        return []

    def merge_domaindata(self, docnames, otherdata):
        pass
