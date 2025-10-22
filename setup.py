from setuptools import setup

package_name = 'urdf_part'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Akash',
    maintainer_email='akash@example.com',
    description='Minimal URDF robot package',
    license='MIT',
)
