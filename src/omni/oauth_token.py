#!/usr/bin/python
# -*- coding: utf-8 -*-

# Hive Omni ERP
# Copyright (c) 2008-2024 Hive Solutions Lda.
#
# This file is part of Hive Omni ERP.
#
# Hive Omni ERP is free software: you can redistribute it and/or modify
# it under the terms of the Apache License as published by the Apache
# Foundation, either version 2.0 of the License, or (at your option) any
# later version.
#
# Hive Omni ERP is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# Apache License for more details.
#
# You should have received a copy of the Apache License along with
# Hive Omni ERP. If not, see <http://www.apache.org/licenses/>.

__author__ = "João Magalhães <joamag@hive.pt>"
""" The author(s) of the module """

__copyright__ = "Copyright (c) 2008-2024 Hive Solutions Lda."
""" The copyright for the module """

__license__ = "Apache License, Version 2.0"
""" The license for the module """

from . import util


class OauthTokenAPI(object):

    def list_oauth_tokens(self, *args, **kwargs):
        util.filter_args(kwargs)
        url = self.base_url + "omni/oauth_tokens.json"
        contents = self.get(url, **kwargs)
        return contents

    def create_oauth_token(self, payload):
        url = self.base_url + "omni/oauth_tokens.json"
        contents = self.post(url, data_j=payload)
        return contents

    def get_oauth_token(self, object_id):
        url = self.base_url + "omni/oauth_tokens/%d.json" % object_id
        contents = self.get(url)
        return contents

    def delete_oauth_token(self, object_id):
        url = self.base_url + "omni/oauth_tokens/%d/delete.json" % object_id
        contents = self.post(url)
        return contents

    def regenerate_oauth_token(self, object_id):
        url = self.base_url + "omni/oauth_tokens/%d/regenerate.json" % object_id
        contents = self.post(url)
        return contents


class OauthToken(dict):
    pass


class OauthTokenRevealed(dict):
    pass


class OauthTokenDelta(dict):
    pass


class OauthTokenAclEntry(dict):
    pass


class OauthTokenPayload(dict):
    pass


class OauthTokenExpiration(object):
    MONTH = "month"
    QUARTER = "quarter"
    YEAR = "year"
    DATE = "date"
    NEVER = "never"


class OauthTokenAuthorized(object):
    UNAUTHORIZED = 1
    AUTHORIZED = 2
