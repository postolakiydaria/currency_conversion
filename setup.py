#!/usr/bin/env python3


from setuptools import setup, find_packages

setup(
    name='currency_conversion',
    version='0.0.2',
    packages=find_packages("."),
    scripts=['bin/currency_conversion.py'],
    url='https://github.com/postolakiydaria/currency_conversion/',
    license='Apache-2.0',
    author='Daria Postolakiy',
    author_email='postolakiy2006@gmail.com',
    description=' Курсовая работа "Конвертация валют" ',
    include_package_data=True,
    package_data={'': ['tests/data.json', 'tests/test_script.sh']}, # type: ignore
    install_requires=[],
)
