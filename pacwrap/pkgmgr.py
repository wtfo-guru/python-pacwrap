import subprocess
import tempfile
from pathlib import Path
from typing import IO, BinaryIO, NoReturn

from pacwrap.options import Options

XPERM = 0o755


class Error(Exception):
    """Base class for exceptions in this module."""


class PackageHandler(Options):  # noqa: WPS214
    """Abstract super class to specific handlers."""

    def unhandled(self, action: str) -> NoReturn:
        """Raises NotImplementedError."""
        c_name = self.__class__.__name__
        raise NotImplementedError(
            f"class {c_name} doesn't handle a file {action}!",
        )

    def file_action(self, fpath: str) -> int:
        """Reports package specified file."""
        return self.run_command(self._file_cmd_args(fpath))

    def find_action(self, package: str) -> int:
        """Searches for specified package."""
        self.unhandled("find")

    def info_action(self, package: str) -> int:
        """Reports info for specified package."""
        return self.run_command(self._info_cmd_args(package))

    def install_action(self, package: str) -> int:
        """Install specified package."""
        self.requires_super_user()
        return self._install_action(package)

    def uninstall_action(self, package: str) -> int:
        """Uninstall specified package."""
        self.requires_super_user()
        return self._uninstall_action(package)

    def list_packages(self) -> int:
        """List packages."""
        self.unhandled("list packages")

    def run_pipes_script(self, cmds: tuple[str, ...]) -> int:
        """Create a script file of piped commands and run it."""
        joined = " | ".join(cmds)
        if self.test:
            print(f"noex: {joined}")
            return 0
        script = f"#!/bin/sh\n\n{joined}"
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", delete=False
        ) as fp:
            sname = Path(fp.name)
            print(script, file=fp)
            fp.close()
            sname.chmod(XPERM)
            rtn_val = self.run_command((fp.name,))
            return rtn_val

    def decode_if(self, bval: bytes | IO[bytes] | None) -> str:  # noqa:WPS234
        """Decodes darn byte like stuff."""
        if isinstance(bval, bytes):
            return bval.decode("utf-8")
        if isinstance(bval, BinaryIO):
            return bval.read().decode("utf-8")
        print(f"NOTICE: Unable to decode type: {type(bval)!s}")
        return ""

    def handle_cmd_out(  # noqa: WPS234
        self,
        out: bytes | IO[bytes] | None,
        err: bytes | IO[bytes] | None,
        rcode: int,
    ) -> None:
        """Manage subprocess outputs."""
        ostr: str
        estr: str
        ostr = self.decode_if(out)
        if rcode:
            estr = self.decode_if(err)
        else:
            estr = ""
        if self.output:
            with open(self.output, "w") as outf:
                outf.write(ostr)
                if estr:
                    outf.write(f"stderr:\n{estr}")
        if not self.quiet:
            print(ostr)
            if estr:
                print(f"stderr:\n{estr}")

    def run_command(self, args: tuple[str, ...]) -> int:
        """Runs commands specified by args."""
        if self.test:
            print("noex: {}".format(" ".join(args)))
            return 0
        res = subprocess.run(args, check=False, shell=False, capture_output=True)
        self.handle_cmd_out(res.stdout, res.stderr, res.returncode)
        return res.returncode

    def list_package(self, package_nm: str) -> int:
        """List files in specified package."""
        return self.run_command(self._list_package_args(package_nm))

    def _list_package_args(self, package_nm: str) -> tuple[str, ...]:
        """Return list package command args for handler."""
        self.unhandled("_list_package_args")

    def _info_cmd_args(self, package: str) -> tuple[str, ...]:
        """Return info command args for handler."""
        self.unhandled("_info_cmd_args")

    def _install_action(self, package: str) -> int:
        """Install specified package."""
        self.unhandled("_install_action")

    def _uninstall_action(self, package: str) -> int:
        """Install specified package."""
        self.unhandled("_uninstall_action")

    def _file_cmd_args(self, fpath: str) -> tuple[str, ...]:
        """Return file command args for handler."""
        self.unhandled("_file_cmd_args")
