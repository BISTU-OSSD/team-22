import urllib.request
import click
import string
import random
import time
from datetime import datetime
import json
import sys
from urllib.request import urlopen
from urllib.error import URLError, HTTPError


@click.group()
def cli():
    """dev-helper: 程序员/学生日常效率命令行工具箱"""
    pass

@cli.command()
def version():
    """查看当前版本号"""
    click.echo("dev-helper version 1.0.0")


if __name__ == '__main__':
    cli()