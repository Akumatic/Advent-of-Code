# 2026 Day 01: Dusty Shed
Copyright (c) Eric Wastl
#### [Direct Link](https://adventofcode.com/2026/day/1)

## Part 1

There are **only six more types of things** that the Elves need to find and load on the train before it can depart. All of the crates, tanks, boxes, and bins are labeled with the ID number of the type of thing they contain; the Elves have even found **a list of each container's ID number** (your puzzle input) for you to reference.

Unfortunately, although there was clearly a careful inventory management system at work here once, those records seem to have been lost, and so nobody remembers what each ID actually means.

You approach a group of Elves searching for the **contraptions, gizmos, and apparatuses**. They have had no luck searching through the hundreds of crates, but one of the Elves seems to recall that they used to have **a lot of apparatuses** and gizmos **and** contraptions.

Maybe there's a faster way to find what they're looking for: identify the **three most common** IDs in the list. For example:

```
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
```

In this list, the three most common IDs are **`76`**, **`57`**, and **`43`**. Surely, these are the IDs for the gizmos, contraptions, and apparatuses! (Multiplying these IDs together gives **`186276`**.)

Analyze your list of IDs. **What do you get if you multiply together the three IDs which appear most often?**

## Part 2

That worked perfectly! The Elves quickly locate all the contraptions, apparatuses, and gizmos they need.

While they're loaded onto the train, you go to help the Elves looking for the remaining three types of things they need: **thingamabobs, thingamajigs, and screws**. One of the Elves vaguely recalls her grandfather complaining about how he had to walk all the way across the shed every time he needed a thingamajig, thingamabob, **or** a screw, since there were always so few containers of each.

This time, you'll need to identify the **three least common** IDs in the list. In the example list above, the three least common IDs are **`45`**, **`78`**, and **`55`**; these multiply together to produce **`193050`**.

Analyze your list of IDs again. **What do you get if you multiply together the three IDs which appear least often?**
