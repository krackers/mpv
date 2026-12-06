try:
    from distutils.version import StrictVersion
except ImportError:
    import re
    from functools import total_ordering

    @total_ordering
    class StrictVersion:
        _re = re.compile(r"^(\d+)\.(\d+)(?:\.(\d+))?(?:([ab])(\d+))?$")

        def __init__(self, vstring):
            m = self._re.match(vstring)
            if not m:
                raise ValueError("invalid version number '%s'" % vstring)
            major, minor, patch, pre, pre_num = m.groups()
            self.version = (int(major), int(minor), int(patch or 0))
            self.prerelease = (pre, int(pre_num)) if pre else None

        def _key(self):
            # a final release sorts after any of its pre-releases
            return (self.version, self.prerelease is None, self.prerelease or ())

        def _coerce(self, other):
            if isinstance(other, str):
                return StrictVersion(other)
            return other if isinstance(other, StrictVersion) else None

        def __eq__(self, other):
            other = self._coerce(other)
            return NotImplemented if other is None else self._key() == other._key()

        def __lt__(self, other):
            other = self._coerce(other)
            return NotImplemented if other is None else self._key() < other._key()

        def __str__(self):
            v = self.version if self.version[2] else self.version[:2]
            s = ".".join(map(str, v))
            return s + ("%s%d" % self.prerelease if self.prerelease else "")

        def __repr__(self):
            return "StrictVersion ('%s')" % self
