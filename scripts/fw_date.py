"""PlatformIO pre-build script: stamp the firmware with the build date.

Defines FW_DATE as "YYYY/MM/DD" for the splash/menu. Done in Python rather than a
`!echo ... $(date ...)` build flag because that shell substitution only works under
a POSIX shell; on Windows the literal text reaches gcc and the build fails.
"""

from datetime import date

Import("env")  # noqa: F821 -- injected by PlatformIO/SCons

env.Append(  # noqa: F821
    CPPDEFINES=[("FW_DATE", env.StringifyMacro(date.today().strftime("%Y/%m/%d")))]  # noqa: F821
)
