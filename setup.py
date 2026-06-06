from setuptools import setup

setup(
    name="hbmqtt-auth-ovyon",
    version="1.0.2",
    description="HBMQTT Authentication plugin for OVYON OS",
    author="Paulus Schoutsen",
    author_email='paulus@ovyon.io',
    url="https://github.com/ovyon/hbmqtt-auth-ovyon",
    license='Apache License 2.0',
    packages=['hbmqtt_auth_ovyon'],
    platforms='all',
    install_requires=[
        'hbmqtt',
    ],
    classifiers=[
        'Programming Language :: Python :: 3.5',
        'Programming Language :: Python :: 3.6',
    ],
    entry_points={
        'hbmqtt.broker.plugins': [
            'auth_ovyon = hbmqtt_auth_ovyon:HassAuthPlugin',
        ],
    }
)
