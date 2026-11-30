# Advent of Code 2025

## Table of Contents
[Day 01](#day-01) \
[Disclaimers](#disclaimers)

## Day 01

Part 01 was fairly straightforward since you just need to check the final location of the dial.

Part 02 was harder. The main part that I pulled from the problem statement was that **any time the dial landed on zero** was when it needed to be counted.

This led to a few key conclusions:

1. If I can get the dial to 0 in the allotted ticks, that adds 1 to my zero-counter.
1. Once the dial is on 0, I can just divide by 100 to see how many times the dial touches 0 again.

I saw a few solutions using regex. I hate regex, hence the math.

## Disclaimers
- Any use of AI will be noted
- All solutions will be with Python