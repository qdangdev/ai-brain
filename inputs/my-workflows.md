---
title: "How I Build Products"
tags: [workflow, product-development, process, methodology]
date: 2024-01-22
type: workflow
---

# How I Build Products

This note documents my personal workflow for building products, from initial idea to launch. It's evolved over years of building both successful and failed projects.

## My Product Development Philosophy

I believe in **building in public, shipping fast, and learning from users**. Perfect is the enemy of shipped.

### Core Principles

1. **Start with the problem, not the solution**
2. **Build the smallest thing that could work**
3. **Get it in front of users as fast as possible**
4. **Iterate based on real feedback, not assumptions**
5. **Focus on one thing at a time**

## The Five-Phase Workflow

### Phase 1: Problem Discovery & Validation

**Goal**: Understand if there's a real problem worth solving.

**My Process**:

1. **Identify the Problem**
   - What specific pain point am I addressing?
   - Who experiences this pain?
   - How are they solving it today?
   - Why are current solutions inadequate?

2. **Talk to Potential Users**
   - I aim for at least 10 conversations
   - Ask about their current workflow
   - Listen for workarounds and frustrations
   - Avoid pitching my solution too early

3. **Validate Problem Severity**
   - Is this a "hair on fire" problem or a "nice to have"?
   - Would they pay to solve this?
   - How much time/money does it cost them now?

**Decision Point**: Only proceed if I find consistent evidence of a painful problem that people are actively trying to solve.

**Time Investment**: 1-2 weeks

### Phase 2: Solution Design

**Goal**: Design the simplest solution that addresses the core problem.

**My Process**:

1. **Define the Core Value Proposition**
   - Using [[Value Equation]], I map out:
     - Dream outcome for the user
     - How to increase perceived likelihood of success
     - Ways to reduce time to value
     - How to minimize effort required

2. **Sketch the User Journey**
   - Map out the happy path first
   - Identify critical decision points
   - Note where users might get stuck
   - Design for the 80% use case

3. **Create Low-Fidelity Mockups**
   - I use Figma or even just pen and paper
   - Focus on flow, not polish
   - Show to 3-5 potential users
   - Iterate based on feedback

4. **Define MVP Scope**
   - List all possible features
   - Ruthlessly cut to the minimum viable set
   - Ask: "What's the smallest thing that delivers value?"

**Decision Point**: Can I build this MVP in 2-4 weeks? If not, cut more scope.

**Time Investment**: 1 week

### Phase 3: Technical Planning

**Goal**: Plan the technical implementation to enable fast iteration.

**My Process**:

1. **Choose the Tech Stack**
   - I default to what I know unless there's a compelling reason to learn something new
   - Prefer boring, proven technologies
   - Consider: Can I deploy this easily? Can I debug it quickly?

2. **Design the Data Model**
   - Start with the data model, not the UI
   - Think about relationships and constraints
   - Consider future extensibility
   - Document key decisions

3. **Plan the Architecture**
   - Keep it simple initially
   - Identify the critical path
   - Plan for observability (logging, metrics)
   - Consider where things might break

4. **Set Up Development Environment**
   - Version control (Git)
   - CI/CD pipeline
   - Staging environment
   - Error tracking (Sentry or similar)

**My Default Stack** (as of 2024):
- **Frontend**: React + TypeScript + Tailwind
- **Backend**: Node.js/Express or Python/FastAPI
- **Database**: PostgreSQL (relational) or MongoDB (document)
- **Hosting**: Vercel (frontend) + Railway/Render (backend)
- **Monitoring**: Sentry for errors, PostHog for analytics

**Time Investment**: 2-3 days

### Phase 4: Build & Ship MVP

**Goal**: Get a working version in users' hands as fast as possible.

**My Process**:

1. **Week 1: Core Functionality**
   - Build the absolute minimum to demonstrate value
   - Focus on the happy path
   - Skip edge cases for now
   - No polish, just functionality

2. **Week 2: Make It Usable**
   - Add basic error handling
   - Improve UX for critical flows
   - Add minimal documentation
   - Set up analytics to track key metrics

3. **Week 3: Polish & Deploy**
   - Fix obvious bugs
   - Add loading states and feedback
   - Write basic onboarding
   - Deploy to production

4. **Week 4: Get First Users**
   - Share with the people I talked to in Phase 1
   - Post in relevant communities
   - Ask for honest feedback
   - Watch how people actually use it

**Key Practices**:
- Commit code daily
- Deploy to staging continuously
- Keep a changelog
- Document decisions in code comments

**Decision Point**: If I can't ship something usable in 4 weeks, the scope is too large.

**Time Investment**: 3-4 weeks

### Phase 5: Learn & Iterate

**Goal**: Understand what's working and what's not, then improve.

**My Process**:

1. **Collect Feedback**
   - Set up user interviews (weekly)
   - Monitor analytics for usage patterns
   - Track support requests and bug reports
   - Watch session recordings (with permission)

2. **Analyze Usage Data**
   - What features are people using?
   - Where do they drop off?
   - What's the activation rate?
   - Are people coming back?

3. **Prioritize Improvements**
   - Fix critical bugs immediately
   - Improve high-friction points
   - Add features users explicitly request
   - Remove features nobody uses

4. **Ship Updates Regularly**
   - Weekly releases for the first month
   - Bi-weekly after that
   - Communicate changes to users
   - Celebrate wins, learn from failures

**Metrics I Track**:
- Activation rate (% who complete key action)
- Retention (Day 1, Day 7, Day 30)
- Time to value (how long until first success)
- Feature usage (what people actually use)
- User feedback sentiment

**Time Investment**: Ongoing

## My Decision-Making Framework

When I'm stuck on a decision during product development, I use this framework:

### The Three Questions

1. **Does this help users achieve their goal faster/better?**
   - If yes → probably worth doing
   - If no → probably not worth doing

2. **Can I ship this in less than a week?**
   - If yes → do it now
   - If no → break it down or defer it

3. **Will I learn something valuable from this?**
   - If yes → worth the experiment
   - If no → skip it

### When to Pivot vs. Persevere

**Pivot if**:
- Users aren't engaging after 3 months
- Feedback consistently points to a different problem
- I'm not excited about working on it anymore
- The market has fundamentally changed

**Persevere if**:
- Some users are getting real value
- Usage is growing (even if slowly)
- Feedback is about execution, not the core idea
- I'm still learning and improving

## Tools I Use

### Planning & Design
- **Notion**: Product roadmap, user research notes
- **Figma**: UI/UX design and prototyping
- **Miro**: User journey mapping, brainstorming

### Development
- **VS Code**: Primary editor
- **GitHub**: Version control and CI/CD
- **Cursor/Copilot**: AI-assisted coding
- **Postman**: API testing

### Deployment & Monitoring
- **Vercel/Railway**: Hosting
- **Sentry**: Error tracking
- **PostHog**: Product analytics
- **Uptime Robot**: Uptime monitoring

### Communication
- **Loom**: Video updates for users
- **Discord/Slack**: Community building
- **Email**: Direct user communication

## Common Pitfalls I've Learned to Avoid

### 1. Building in Isolation
**Mistake**: Spending months building without user feedback.
**Solution**: Share work-in-progress weekly, even if it's rough.

### 2. Premature Optimization
**Mistake**: Optimizing performance before having users.
**Solution**: Make it work, then make it fast (if needed).

### 3. Feature Creep
**Mistake**: Adding features because they're "cool" or "easy."
**Solution**: Every feature must serve the core value proposition.

### 4. Ignoring Analytics
**Mistake**: Building based on gut feel instead of data.
**Solution**: Instrument everything, review metrics weekly.

### 5. Perfect Code Syndrome
**Mistake**: Refactoring endlessly instead of shipping.
**Solution**: Ship messy code, refactor when it hurts.

## Integration with My Other Frameworks

This workflow integrates several of my core frameworks:

- **[[Value Equation]]**: Used in Phase 2 to design the solution
- **[[First Principles Thinking]]**: Applied when challenging assumptions about what's necessary
- **[[Systems Thinking]]**: Helps understand how different parts of the product interact
- **[[Content Strategy]]**: Informs how I communicate with users and build in public

## Recent Adaptations

I've recently started incorporating:
- **AI-assisted coding**: Using Cursor/Copilot to speed up implementation
- **No-code tools**: For rapid prototyping before writing code
- **Community-first approach**: Building audience before building product
- **Async-first communication**: Using Loom and written updates instead of meetings

## Success Metrics for This Workflow

I consider this workflow successful when:
- I ship an MVP within 4-6 weeks of starting
- At least 10 people use the product in the first month
- I get actionable feedback that improves the product
- I learn something valuable, even if the product fails
- I maintain momentum and don't get stuck in analysis paralysis

## Continuous Improvement

This workflow itself is a work in progress. I review and update it quarterly based on:
- What worked in recent projects
- New tools and techniques I've learned
- Feedback from other builders
- Changes in the technology landscape

The key is to have a process, but not be dogmatic about it. Adapt based on the specific project and context.