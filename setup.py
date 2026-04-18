"""
Setup Script for Development
Run: python setup.py develop
"""

from setuptools import setup, find_packages

setup(
    name='number_plate_recognition',
    version='1.0.0',
    description='AI-powered Number Plate Recognition System using Computer Vision and OCR',
    author='Your Name',
    author_email='your.email@example.com',
    url='https://github.com/yourusername/number_plate_recognition',
    packages=find_packages(),
    install_requires=[
        'opencv-python==4.8.1.78',
        'numpy==1.24.3',
        'imutils==0.5.4',
        'pytesseract==0.3.10',
        'Pillow==10.0.0',
        'matplotlib==3.7.2',
        'scikit-image==0.21.0'
    ],
    python_requires='>=3.7',
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Topic :: Software Development :: Libraries',
        'Topic :: Multimedia :: Graphics :: Viewers',
        'Topic :: Scientific/Engineering :: Image Recognition',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ],
    keywords='computer-vision ocr license-plate recognition',
    project_urls={
        'Documentation': 'https://github.com/yourusername/number_plate_recognition#readme',
        'Source': 'https://github.com/yourusername/number_plate_recognition',
        'Tracker': 'https://github.com/yourusername/number_plate_recognition/issues',
    }
)
