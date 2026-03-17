# Pokemon Memory Match Game

A full-stack Pokemon Memory Match game built with Python, Flask, 
SQLite, and vanilla JS. Developed as a final project for 
CSC 299: Vibe Coding at DePaul University — a course focused 
on how to effectively incorporate AI coding assistants into a 
modern development workflow to improve efficiency, code quality, 
and development speed.

## Tech Stack

Python, Flask, SQLite, vanilla HTML/CSS/JS, PokéAPI, uv, pytest

## Getting Started

1. `git clone https://github.com/ashleyd3391/final-project-ashleyd3391`
2. `cd final-project-ashleyd3391`
3. `uv sync`
4. `uv run flask run`

Open http://localhost:5000 in your browser.

## Gameplay Screenshot

![Pokemon Memory Match gameplay](docs/images/gameplay-screenshot.png)

## Running Tests

uv run pytest

## Features

Feature 1: Fetch random Pokemon from PokéAPI
GET /api/game/new returns shuffled pairs of random Pokemon 
with names and sprites. Every game is different.

Feature 2: Game board UI
Flask serves a single HTML/CSS/JS file with card flip logic, 
move counter, and timer. No separate frontend build step needed.

Feature 3: Save score
POST /api/scores saves the player name, move count, and time 
to a SQLite database after each game.

Feature 4: View leaderboard
GET /api/scores returns the top 10 scores ordered by fewest 
moves then fastest time. The leaderboard displays automatically 
on the home screen and after each game.

## Spec-Driven Development

This project was built using GitHub Spec Kit and Claude Code 
as part of CSC 299: Vibe Coding at DePaul University, a course 
focused on how to effectively incorporate AI coding assistants 
into a modern development workflow to improve efficiency, code 
quality, and development speed.

The course taught me how to incorporate AI into my development 
workflow in a way that goes beyond just generating code. Instead 
of jumping straight into writing code, I learned to use 
spec-driven development to define requirements, plan architecture, 
and break work into tasks before implementing anything. Each 
feature in this project went through a full specify, plan, tasks, 
and implement cycle using spec-kit, which resulted in cleaner 
structure, better test coverage, and a more deliberate development 
process. This gave me a deeper understanding of how to prompt AI 
effectively, manage context, and use spec-driven development to 
produce more reliable and maintainable code. All specifications, 
plans, and task breakdowns are documented in the /specs directory.

## Assignment Requirements

Final Project
Deadline for pushing your commits to GitHub: 11:30AM (CST) on 2026-03-18

The goal of this final project is for you to exercise the skills 
you have developed with using AI code assistants during this course.

You are free to choose a project topic that will be enjoyable for 
you. You should endeavor to make it somewhat challenging: neither 
too easy nor too ambitious.

A good strategy is to start early and work on a manageable feature. 
Get one feature working and tested first. Then add one feature at 
a time until you have a satisfactory project. Incremental work.

A bad strategy is to start with only 4 days to go, use up all of 
your usage on other tasks, to start with a feature that is too 
hard, or to stop after just doing one feature.

Requirements:
- You must work with either Claude Code or GitHub Copilot to 
  develop your project.
- You must use spec-kit to develop your project's specification, 
  architecture, implementation, etc.
- You must use Python and uv.
- You must have tests in your project.
- Your program must be developed with at least 4 features 
  (uses of /speckit.specify ... /speckit.implement).
