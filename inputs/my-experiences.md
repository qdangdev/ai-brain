---
title: "My Professional Experiences"
tags: [experience, mortgage, fintech, coding, projects]
date: 2024-01-18
type: decision
---

# My Professional Experiences

This note captures key experiences from my career that have shaped how I think about building products and solving problems.

## Mortgage Industry Work

I spent several years working in the mortgage technology space, which taught me invaluable lessons about complex systems, regulatory constraints, and user experience in high-stakes environments.

### The Loan Origination System Project

**Context**: Led the development of a loan origination system (LOS) that needed to handle the entire mortgage application process from pre-qualification to closing.

**Key Challenges**:
- Navigating complex regulatory requirements (TRID, RESPA, HMDA)
- Integrating with 15+ third-party services (credit bureaus, title companies, appraisers)
- Managing state-specific variations in lending rules
- Ensuring data accuracy for compliance audits

**What I Learned**:

1. **Complexity Management**: Breaking down a massive system into manageable components is critical. I learned to use [[Domain-Driven Design]] to create clear boundaries between different parts of the system.

2. **Regulatory Constraints as Design Inputs**: Instead of treating regulations as obstacles, I learned to use them as design constraints that actually improve the system. For example, TRID's disclosure timing requirements forced us to build better notification systems.

3. **The Importance of Audit Trails**: In mortgage, everything needs to be traceable. This taught me to build comprehensive logging and audit capabilities from day one, not as an afterthought.

4. **User Experience in Complex Domains**: Mortgage is inherently complex, but that doesn't mean the UX has to be. I learned to hide complexity behind simple interfaces while maintaining power for advanced users.

### Technical Decisions That Mattered

**Event Sourcing for Loan State**: We implemented event sourcing to track every change to a loan application. This was crucial for:
- Regulatory compliance and audits
- Debugging issues in production
- Understanding user behavior patterns
- Rolling back problematic changes

**Microservices Architecture**: We broke the monolith into services:
- Document management service
- Pricing engine
- Compliance validation service
- Third-party integration service
- Notification service

This allowed teams to work independently and deploy without coordinating releases.

### Mistakes and Lessons

**Mistake #1**: Initially tried to build a generic "workflow engine" that could handle any loan type. This was too abstract and slowed us down.

**Lesson**: Start specific, generalize later. Build for the 80% case first, then extend.

**Mistake #2**: Underestimated the complexity of state management across distributed services.

**Lesson**: Invest in proper state management patterns early. We eventually adopted the Saga pattern for distributed transactions.

## Coding Projects

Beyond my day job, I've built numerous side projects that taught me different aspects of software development.

### Personal Finance Dashboard

**What**: A React-based dashboard that aggregates data from multiple financial accounts and provides insights.

**Tech Stack**: React, Node.js, PostgreSQL, Plaid API

**Key Learnings**:
- Working with financial APIs and OAuth flows
- Data visualization with D3.js and Recharts
- Secure credential storage and encryption
- Building responsive, mobile-first interfaces

**Interesting Challenge**: Handling different date formats and time zones across various financial institutions. This taught me to always normalize data at the ingestion point.

### AI-Powered Code Review Tool

**What**: A tool that uses GPT-4 to review pull requests and suggest improvements.

**Tech Stack**: Python, FastAPI, GitHub API, OpenAI API

**Key Learnings**:
- Prompt engineering for consistent, useful output
- Rate limiting and cost management with LLM APIs
- Integrating with GitHub webhooks
- Balancing automation with human judgment

**Insight**: AI is great at catching patterns and suggesting improvements, but context is everything. The tool works best when it has access to project-specific guidelines and coding standards.

### Real-Time Collaboration Platform

**What**: A collaborative document editor similar to Google Docs, built to understand operational transformation.

**Tech Stack**: Node.js, Socket.io, MongoDB, React

**Key Learnings**:
- Operational Transformation (OT) algorithms
- WebSocket management and reconnection logic
- Conflict resolution in distributed systems
- Optimistic UI updates

**Biggest Challenge**: Handling network partitions and ensuring eventual consistency. This project deepened my understanding of distributed systems concepts.

## Cross-Cutting Patterns

Across all these experiences, I've noticed recurring patterns in how I approach problems:

### 1. Start with the Data Model

I always begin by understanding and modeling the data. Good data models make everything else easier. Bad data models create technical debt that's hard to escape.

### 2. Build for Observability

Whether it's mortgage compliance or debugging a distributed system, being able to see what's happening is crucial. I now build logging, metrics, and tracing into every project from the start.

### 3. Optimize for Change

Requirements will change. Technologies will evolve. I design systems to be modular and loosely coupled so changes in one area don't cascade everywhere.

### 4. User Empathy

The best technical solution means nothing if users can't or won't use it. I've learned to involve users early and often, especially in complex domains like mortgage.

### 5. Incremental Delivery

Big bang releases are risky. I prefer to ship small, incremental changes that can be validated quickly. This applies to both features and refactoring.

## How These Experiences Shape My Current Work

When I approach a new project now, I draw on these experiences:

- **From mortgage work**: I understand complex domains, regulatory constraints, and the importance of audit trails
- **From side projects**: I'm comfortable with modern web technologies, APIs, and AI integration
- **From distributed systems**: I think about failure modes, consistency, and observability

## Related Concepts

These experiences connect to several frameworks I use:
- [[First Principles Thinking]] - Breaking down complex problems
- [[Systems Thinking]] - Understanding how components interact
- [[Value Equation]] - Focusing on what creates real value for users

## Current Focus

Right now, I'm particularly interested in:
- AI-powered developer tools
- Knowledge management systems
- Building products that help people think better
- Bridging the gap between technical complexity and user simplicity

These interests are directly informed by my experiences in mortgage (complex domains), coding projects (technical implementation), and a desire to build tools that genuinely help people.