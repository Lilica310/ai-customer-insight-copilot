# AI Customer Insight Copilot

> **Project status: Local prototype implemented and tested; repository synchronization in progress.** The latest Dify workflow configuration and validation materials have not yet been fully uploaded. The repository documents a personal proof of concept, not a production deployment.

## Project Overview

A personal proof-of-concept AI application designed to automate customer feedback analysis for a simulated travel-booking SaaS platform.

The project explores how large language models, retrieval-augmented generation (RAG), and workflow automation can support practical business processes.

## Business Problem

Customer feedback often contains unstructured information about bugs, feature requests, service issues, and customer needs.

Manually reviewing and categorizing this feedback can be time-consuming and inconsistent.

## Proposed Solution

An AI-powered workflow that:

- Analyzes unstructured customer feedback
- Classifies feedback into business categories
- Identifies customer pain points and needs
- Retrieves relevant information from a knowledge base
- Generates structured and actionable recommendations
- Supports prioritization and business routing

## Technology Stack

- Dify
- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- JSON Schema
- Prompt Engineering
- AI Agents
- Workflow Automation

## Workflow Design

```mermaid
flowchart TD
    A[Customer Feedback] --> B[Knowledge Retrieval]
    B --> C[LLM Structured Analysis]
    C --> D{High Priority?}
    D -->|Yes| E[Investigation Agent]
    E --> F[High Priority Output and Review Recommendation]
    D -->|No| G[Standard Output]
```

This diagram is reconstructed from historical project notes; exact configuration awaits verification against the original Dify export.

## Testing and Validation

Initial functional testing was conducted using simulated business scenarios, including:

- Booking confirmation issues
- Payment-related customer feedback
- Feature requests

The testing focused on output consistency, knowledge retrieval relevance, and alignment with business requirements.

## Project Status

Local proof of concept implemented and tested with simulated data; repository synchronization is in progress.

This repository contains business requirements, a synthetic knowledge base, prompts, schemas, reconstructed technical documentation, and initial test observations. The latest local Dify workflow configuration, original workflow export, and additional reproducible validation evidence have not yet been fully synchronized to GitHub.

This project is not a production system and does not contain real customer data.

## Future Improvements

- Explore n8n for cross-system workflow automation
- Integrate external APIs and webhooks
- Add deterministic business rules
- Improve error handling and logging
- Expand test coverage
- Develop more comprehensive evaluation methods

## Learning Objectives

- Business requirements analysis
- AI application development
- Workflow orchestration
- System integration
- Functional testing
- Reliable AI solution delivery

## Repository Documentation

- [Original Phase 0 Business Requirements](docs/requirements/phase-0-brd.md) (Chinese)
- [Architecture and recovered configuration](docs/architecture.md)
- [Synthetic knowledge base](knowledge-base/Travel_SaaS_Knowledge_Base.txt)
- [Historical validation record](tests/validation-record.md)
- [Roadmap and outstanding verification](docs/roadmap.md)

The historical validation record distinguishes reported observations from reproducible test evidence. This prototype was developed with AI-assisted guidance.
