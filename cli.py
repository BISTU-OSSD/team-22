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

@cli.command()
@click.option('-l', '--length', default=12, type=int, help='密码长度，默认为 12 位')
def pass_gen(length):
    """生成随机强密码/Token工具"""
    # 定义密码包含的字符集：大小写字母 + 数字 + 特殊符号
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    
    # 随机抽取 length 个字符并拼接成字符串
    password = ''.join(random.choice(chars) for _ in range(length))
    
    click.echo(f"生成的随机密码 ({length} 位): {password}")

if __name__ == '__main__':
    cli()
