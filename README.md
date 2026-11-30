# Advent of Code 2025

## Table of Contents
[Day 01](#day-01) \
[Day 02](#day-02) \
[Disclaimers](#disclaimers)

## Day 01

Part 01 was fairly straightforward since you just need to check the final location of the dial.

Part 02 was harder. The main part that I pulled from the problem statement was that **any time the dial landed on zero** was when it needed to be counted.

This led to a few key conclusions:

1. If I can get the dial to 0 in the allotted ticks, that adds 1 to my zero-counter.
1. Once the dial is on 0, I can just divide by 100 to see how many times the dial touches 0 again.

I saw a few solutions using regex. I hate regex, hence the math.

## Day 02

### Base Logic

1. Only need to check numbers with an even number of digits
1. Only need to get to the halfway point;
    Ex: for a 6 digit id (ABCDEF) the following is true:
        a: get all the numbers for the ABC segment since the DEF segment will also look like ABC -> ABCABC
        b: the smallest number for ABC is 100 (since 001 is not a valid id)
        c: the range for ABC is [100, 999]
1. The high memory solution for this is to make the list of [100, 999] and cut out anything that is below or above the provided inclusive range
1. The more optimized solution is to not include the out-of-range ids in the sum


### Edge cases: 
1. AAA - BBBB (different lengths of values in range)
1. Single digit ids have no 2x repeats
1. Multiple different repeats in the same id
    - Ex: "21212121" repeats "21" four times and "2121" twice

### Comentary
I'm not the biggest fan of this solution. Generally, I dislike using so many loops, but I don't feel like trying to optimize this at the moment.

## Disclaimers
- Any use of generative AI will be noted
- All solutions will be with Python