from setuptools import setup, find_packages

setup(
    name='Mypackage',
    version='0.1',
    packages = find_packages(exclude=['tests*']),
    license='MIT',
    description='EDSA example python package',
    long_description=open('README.md').read(),
    install_requires=['numpy'],
    url='http',
    author='Ochede Faith',
    author_email='ochedefaith@gmail.com'
)