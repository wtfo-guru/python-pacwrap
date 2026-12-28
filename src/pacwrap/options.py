import os

from wtforglib.kinds import Fspec, StrAnyDict


class Options:
    """Class to manage options."""

    debug: int
    output: Fspec | None
    quiet: bool
    names_only: bool
    refresh: bool
    verbose: int
    test: bool
    errors: int

    def __init__(self, opts: StrAnyDict | None = None):
        """Construct options class."""
        if opts is None:
            opts = {}
        self.debug = opts.get("debug", 0)
        self.output = str(opts.get("output", None))
        if self.output == "None":
            self.output = None
        self.quiet = opts.get("quiet", False)
        self.names_only = opts.get("names_only", False)
        self.refresh = opts.get("refresh", False)
        self.verbose = opts.get("verbose", 0)
        self.test = opts.get("test", False)
        self.errors = 0
        if self.test:
            c_name = self.__class__.__name__
            print(f"created instance of class {c_name}")

    def isdebug(self) -> bool:
        """Return true if debug option > 0."""
        return self.debug > 0

    def isverbose(self) -> bool:
        """Return true if verbose option > 0."""
        return self.verbose > 0

    def istest(self) -> bool:
        """Return value of test option."""
        return self.test

    def trace(self, message: str, level: int = 1) -> None:
        """Trace message."""
        if self.test or self.debug >= level:
            print(message)

    def requires_super_user(self, prefix: str = "Specified action") -> None:
        """Require super user permission."""
        if os.geteuid() != 0 and not self.test:
            raise PermissionError(
                f"{prefix} requires super user priviledges.",
            )

    def _debug(self, message: str) -> None:
        """Debug message."""
        self.trace(message)

    def _verbose(self, message: str, level: int = 1) -> None:
        """Show message if verbose level exceeds threshold."""
        if self.test or self.verbose >= level:
            print(message)
