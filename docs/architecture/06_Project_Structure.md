---
Title: Satutech EOS Project Structure

Document ID: STEOS-STRUCT-001

Version: 1.0.0

Status: Draft

Author: Satutech

Created: 2026-07-19

Last Updated: 2026-07-19

Dependencies:
  - 05_System_Architecture.md

Related Documents:
  - 07_Memory_Architecture.md
  - 08_AI_Architecture.md
  - 09_Database_Design.md
  - 10_Security_Model.md
  - 11_Plugin_Architecture.md
---

# Satutech EOS Project Structure

---

# Table of Contents

1. Introduction
2. Repository Objectives
3. Repository Principles
4. Repository Layout
5. Root Directory Structure
6. Source Code Structure
7. Clean Architecture Mapping
8. Module Responsibilities
9. Configuration Structure
10. Data Structure
11. Assets Structure
12. Testing Structure
13. Import Rules
14. Naming Conventions
15. Future Expansion
16. Version History

---

# 1. Introduction

## Overview

This document defines the official repository structure for Satutech EOS.

It specifies how source code, configuration, documentation, assets, data, tests, and development resources are organized to ensure a consistent, scalable, and maintainable project.

This structure serves as the single source of truth for repository organization.

---

## Purpose

The objectives of this document are to:

- Define the official repository layout.
- Standardize folder organization.
- Establish module boundaries.
- Support Clean Architecture.
- Improve maintainability.
- Simplify onboarding for developers.
- Enable future platform expansion.

---

## Scope

This document covers:

- Repository layout
- Folder hierarchy
- Package organization
- Naming conventions
- Import rules
- Configuration layout
- Asset management
- Test organization

It does not define implementation details or business logic.

---

# 2. Repository Objectives

The repository is designed to achieve the following goals.

## RO-001 Maintainability

Every file should have a clearly defined location and responsibility.

---

## RO-002 Scalability

The repository should support future expansion without major restructuring.

---

## RO-003 Modularity

Features should be organized into independent modules.

---

## RO-004 Consistency

Naming conventions and folder structures should remain consistent throughout the project.

---

## RO-005 Discoverability

Developers should be able to quickly locate any file or module.

---

## RO-006 Platform Independence

The repository should support Desktop, Mobile, Web, and future Hardware clients without restructuring the core project.

---

# 3. Repository Principles

The project structure follows these principles.

- Clean Architecture
- Separation of Concerns
- Feature-based organization
- Low coupling
- High cohesion
- Explicit dependencies
- Documentation-first development
- Test-first mindset
- Future hardware compatibility

---
# 4. Repository Layout

The Satutech EOS repository is organized as a modular monolith. Each top-level directory has a single, well-defined responsibility.

The repository is divided into the following major sections:

- Clients
- Core
- Platform
- Shared
- Documentation
- Tests
- Assets
- Configurations
- Data
- Development Scripts

This organization minimizes coupling while maximizing scalability and maintainability.

---

# 5. Root Directory Structure

The official repository structure is shown below.

```text
Satutech-EOS/
│
├── clients/
│   ├── desktop/
│   ├── mobile/
│   ├── hardware/
│   └── web/
│
├── core/
│   ├── conversation/
│   ├── memory/
│   ├── ai/
│   ├── projects/
│   ├── notes/
│   ├── plugins/
│   └── automation/
│
├── platform/
│   ├── database/
│   ├── storage/
│   ├── security/
│   ├── logging/
│   ├── configuration/
│   └── networking/
│
├── shared/
│   ├── models/
│   ├── constants/
│   ├── utilities/
│   ├── events/
│   └── exceptions/
│
├── tests/
├── docs/
├── assets/
├── configs/
├── data/
├── scripts/
│
├── pyproject.toml
├── README.md
├── LICENSE
└── .gitignore
```

---

# 6. Source Code Structure

## 6.1 Clients

The `clients` directory contains all user-facing applications.

Responsibilities:

- Desktop application
- Mobile application
- Hardware interface
- Web interface

Each client communicates with the EOS Core and does not implement business logic.

---

## 6.2 Core

The `core` directory contains the business logic of Satutech EOS.

Responsibilities:

- Conversation management
- Memory engine
- AI orchestration
- Project management
- Plugin execution
- Automation engine

The core is platform-independent and shared across all clients.

---

## 6.3 Platform

The `platform` directory provides infrastructure services required by the core.

Responsibilities:

- Database access
- File storage
- Security
- Logging
- Configuration
- Networking

The platform layer should never contain business logic.

---

## 6.4 Shared

The `shared` directory contains reusable components used throughout the project.

Examples include:

- Data models
- Constants
- Utility functions
- Event definitions
- Custom exceptions

No business-specific functionality should be implemented here.

# 7. Clean Architecture Mapping

Satutech EOS follows the principles of Clean Architecture to ensure long-term maintainability, scalability, and platform independence.

Each layer has a single responsibility and depends only on lower-level abstractions where appropriate.

## Architecture Layers

```text
Clients
    │
    ▼
Core
    │
    ▼
Platform
    │
    ▼
Shared
```

### Client Layer

Responsibilities:

- User Interface
- User Interaction
- Input Processing
- Output Rendering

This layer must never contain business logic.

---

### Core Layer

Responsibilities:

- Conversation Engine
- Memory Engine
- AI Orchestration
- Project Management
- Plugin Management
- Automation

This is the heart of Satutech EOS.

The Core must not depend on any specific client implementation.

---

### Platform Layer

Responsibilities:

- Database
- File Storage
- Security
- Logging
- Configuration
- Networking

The Platform provides services to the Core.

---

### Shared Layer

Responsibilities:

- Common Models
- Utilities
- Events
- Constants
- Exceptions

The Shared layer contains reusable components that are independent of business logic.

---

# 8. Module Responsibilities

Every module in Satutech EOS has one clearly defined responsibility.

## Conversation Module

Responsible for:

- Managing conversations
- Message routing
- Conversation state
- Context creation

---

## Memory Module

Responsible for:

- Memory storage
- Memory retrieval
- Context management
- User knowledge

---

## AI Module

Responsible for:

- AI provider integration
- Prompt management
- Model selection
- Response generation

---

## Projects Module

Responsible for:

- Workspace management
- Project lifecycle
- File organization
- Project metadata

---

## Plugins Module

Responsible for:

- Plugin discovery
- Plugin loading
- Plugin lifecycle
- Plugin communication

---

## Automation Module

Responsible for:

- Scheduled tasks
- Workflow execution
- Background jobs
- Event automation

---

# 9. Configuration Structure

The configuration system stores all application settings in a centralized and organized manner.

Configuration includes:

- Application settings
- AI provider settings
- User preferences
- Security settings
- Plugin configuration
- Logging configuration

Configuration files should never contain business logic.

---

# 10. Data Structure

The data directory stores runtime application data.

Examples include:

- User data
- Project data
- Memory database
- Cache
- Temporary files
- Session data

Data generated during execution should remain isolated from source code.


# 11. Assets Structure

The `assets` directory contains all non-source resources required by Satutech EOS.

These resources are static and should remain independent of business logic.

## Asset Categories

- Icons
- Images
- Fonts
- Audio
- Animations
- Themes
- Templates

Recommended structure:

```text
assets/
│
├── icons/
├── images/
├── fonts/
├── audio/
├── animations/
├── themes/
└── templates/
```

### Guidelines

- Keep assets organized by category.
- Avoid duplicate resources.
- Use descriptive file names.
- Optimize assets before adding them to the repository.

---

# 12. Testing Structure

Testing is a first-class citizen in Satutech EOS.

Every core module should have corresponding automated tests.

Recommended structure:

```text
tests/
│
├── unit/
├── integration/
├── functional/
├── performance/
└── fixtures/
```

## Unit Tests

Verify individual modules in isolation.

Examples:

- Memory Engine
- AI Manager
- Plugin Loader

---

## Integration Tests

Verify interactions between multiple modules.

Examples:

- Conversation → Memory
- Conversation → AI
- Plugin → Event Bus

---

## Functional Tests

Validate complete user workflows.

Examples:

- Chat session
- Project creation
- Plugin execution

---

## Performance Tests

Measure:

- Startup time
- Memory usage
- AI response latency
- Database performance

---

# 13. Import Rules

To maintain a clean dependency graph, imports must follow these rules.

## Allowed Dependencies

```text
Clients
    ↓
Core
    ↓
Platform
    ↓
Shared
```

### Rules

- Clients may import Core.
- Core may import Platform abstractions.
- Platform may import Shared.
- Shared must not depend on any higher layer.

### Forbidden Dependencies

- Core importing Clients
- Platform importing Clients
- Shared importing Core
- Shared importing Platform

Circular dependencies are strictly prohibited.

---

# 14. Naming Conventions

Consistency is essential across the project.

## Directories

Use:

snake_case

Examples:

```text
conversation_engine
memory_engine
plugin_manager
```

---

## Python Files

Use:

snake_case.py

Examples:

```text
memory_service.py
plugin_loader.py
conversation_router.py
```

---

## Classes

Use:

PascalCase

Examples:

```text
MemoryEngine
ConversationManager
PluginLoader
```

---

## Functions

Use:

snake_case

Examples:

```python
load_memory()
save_project()
generate_response()
```

---

## Constants

Use:

UPPER_CASE

Examples:

```python
DEFAULT_TIMEOUT
MAX_HISTORY_SIZE
SUPPORTED_MODELS
```

---

# 15. Future Expansion

The repository is intentionally designed for long-term growth.

Future additions may include:

- Cloud synchronization
- AI Agent ecosystem
- Marketplace
- Voice interaction
- Hardware operating system
- IoT integration
- Robotics support
- API Gateway
- Distributed services

New functionality should be introduced as independent modules whenever possible.

Existing modules should require minimal modification.

---

# 16. Version History

| Version | Date | Description |
|----------|------------|-----------------------------|
| 1.0.0 | 2026-07-19 | Initial project structure document |


