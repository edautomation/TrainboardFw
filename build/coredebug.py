#!/usr/bin/env python3

# Trainboard Firmware
# Copyright (C) 2024-2026 Emile Décosterd
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.

# The Arduino framework script hard-codes CORE_DEBUG_LEVEL=0. Defining it again
# in build_flags triggers a "redefined" warning on every file, so this post
# script replaces the framework's definition with ours.

Import("env")

CORE_DEBUG_LEVEL = 4


def _is_core_debug_level(define):
    name = define[0] if isinstance(define, (list, tuple)) else define
    return name == "CORE_DEBUG_LEVEL"


defines = [d for d in env.get("CPPDEFINES", []) if not _is_core_debug_level(d)]
env.Replace(CPPDEFINES=defines)
env.Append(CPPDEFINES=[("CORE_DEBUG_LEVEL", CORE_DEBUG_LEVEL)])
