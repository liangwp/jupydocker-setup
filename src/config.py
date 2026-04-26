"""
This module implements a global "static" class for reading, validating,
caching, and updating configs during runtime.

This module should be loaded early in the program's lifecycle like so.
```
Configs.load_env()
```

After which all other modules may import this and read configs from it.
```
import Configs from config

Configs.get('JD_DEBUG')
```
"""

import os
from loguru import logger


class Configs:
    # Stores all parsed configs. This is a dictionary of validated values.
    _configmap = {}
    _do_not_print = set()

    @classmethod
    def _validate_variable_name(cls, variable, default=None, do_not_print=False):
        """
        Validates that an existing variable isn't being overwritten.
        Also captures default values and whether a value should be printed in
        `print_conf()`

        :param variable: Variable name that is being set.
        :type variable: str
        :param default: Default value of this variable, defaults to `None`.
        :type default: any, optional
        :param do_not_print: If True, value will not be printed out in the
                             print_conf() function call, defaults to False
        :type do_not_print: bool, optional
        :raises KeyError: If variable already exists.
        :raises ValueError: If value is required but not defined.
        :return: Raw, unvalidated value for this variable, or default value.
        :rtype: any
        """
        if variable in cls._configmap:
            raise KeyError(f'Config "{variable}" already exists.')

        if default is not None:
            value = os.environ.get(variable, default)
        else:
            try:
                value = os.environ[variable]
            except KeyError:
                raise ValueError(f'Config required "{variable}".')

        if do_not_print:
            cls._do_not_print.add(variable)

        return value

    @classmethod
    def _validate_bool(cls, variable, default=None, do_not_print=False):
        """
        Validates "boolean" configs received from env vars, and sets the
        output value into the config map.
        """
        _value = cls._validate_variable_name(variable, default, do_not_print)

        _value = _value.strip().lower()

        if _value == "0" or _value == "false":
            value = False
        elif _value == "1" or _value == "true":
            value = True
        else:
            raise ValueError(
                f'Expect "0", "1", "true", or "false" for "{variable}". Received "{value}".'
            )

        cls._configmap[variable] = value

    @classmethod
    def get(cls, variable):
        try:
            return cls._configmap[variable]
        except KeyError:
            raise KeyError(f'Config "{variable}" does not exist.')

    @classmethod
    def load_env(cls):
        """
        This function retrieves all the environment variables specified IN THIS
        FUNCTION. Defaults are also specified here, along with whether a
        variable should be printed in teh print_conf function (eg. at system
        startup).

        To add more env configs, explicitly retrieve them here, with a relevant
        validation function, or write a new validation function.

        Reference implementation: cls._validate_bool
        """

        cls._validate_bool("JD_DEBUG", default="0", do_not_print=False)
        cls._validate_bool("JD_JUPYTER", default="0", do_not_print=False)

    @classmethod
    def print_conf(cls):
        logger.info("Configs Retrieved ::")

        for k, v in cls._configmap.items():
            if k not in cls._do_not_print:
                logger.info(f"Config :: {k}: {v}")
            else:
                logger.info(f"Config :: {k}: *******")

    def __init__(self):
        raise TypeError("This class is static and cannot be instantiated.")
