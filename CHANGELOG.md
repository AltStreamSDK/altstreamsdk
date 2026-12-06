# Changelog

All notable changes to AltStreamSDK will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Initial repository structure.
- Python project configuration and dependency management using uv.
- Documentation infrastructure using MkDocs Material, mkdocstrings, and Sass.
- Continuous integration configuration for linting, formatting, type checking, testing, and package builds.
- GitHub Pages documentation deployment configuration.
- Contribution guidelines and MIT licensing.
- Asynchronous HTTP transport with GET, POST, PUT, PATCH, and DELETE support.
- Support for versioned and unversioned API endpoints.
- Flexible query parameter and header types.
- HTTP transport and package sanity tests.
- Makefile for local development and validation.
- Public asynchronous AltStream client with automatic connection lifecycle management.
- Base API response model with automatic camelCase aliasing, validation, and serialization.
- Typed Channel, Chatter, Game, Stream, and User API response models.
- Channel-specific chatter relationships and role attributes.
- Nested model validation and support for alternative API field names.

[Unreleased]: https://github.com/AltStreamSDK/altstreamsdk/commits/main/