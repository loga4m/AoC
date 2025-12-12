These are my notes on how I ideated solutions and, if any, how I  used AI on daily AoC.

### Day 1

Part 1 can be trivially solved using iteration. The key point is to define how we normalize the number of operations.

I recognized that this was something that had to do with modulo arithmetic and identified the tip of the pattern that we get the number normalized on n(mod 100).

I asked AI if it works for negatives (however, I observed it by manual testing too). The point is that I am not sure on how I can prove it mathematically.

Part 2: no AI. We just simulate & normalize & sum.


### Day 2

Note: no AI.

Part 1 can be solved by the pattern we can observe:

Cases:

- Made from only one unique digit:
  - length is odd => valid
  - else => invalid

- Half of num == rest of num => valid

- Otherwise => invalid

That's it.

Part 2 needs some modification to handle at least twice requirement.

- length == 1 => valid

- set(num_digits) == 1 => invalid (first case guarantees we have at least length = 2 now)

- now, we try grouping, starting from smallest
  - if any grouping works => invalid
  - else => valid


### Day 3

Note: no AI usage.

Part 1 is just picking maximum number from two parts. We try to make the first digit from left as high as possible. We also track the index of the last choice to target correct area.

Part 2 requires a bit more careful handling. In this problem, we have to restrict our area of choice from two sides: [last_pick : remaining_pick_size].


### Day 4

Note: no AI usage.

Part 1.

This is pure simulation. As we can observe, we just need to check 8 adjacent *cells*. The key problem is to handle the edge cases.

Part 2.

Something familiar? Of course -- Game of Life. We use detect/update approach.

### Day 5

Part 1 is enough trivial to just solve by checking ids in the ranges.

For part 2, I didn't know what to do except the thing that came to my mind: what are the efficient data structure to store ranges and especially efficient for range queries?

Google **AI overview** showed some. But they were overkill for this problem. Then I asked it what could be solution to get ranges so that there are no overlaps. It told about the algorithm of sorting ranges by keys and use iteration to merge the ranges.

I understood, and implemented.
There rest of the problem is trivial (rng_end - rng_start) + 1.

### Day 6

Note: no AI usage.

This day was a nightmare of parsing.
Part 1 was way easier than part 2. I think that I struggled with part 2 because the parsing structure I used from part 1 was not the right one here.

In part 1, I parsed all numbers to a single list: I didn't want to group. The reason is that we can efficently use defined group_size to get rows (as if the list was a matrix).

We iterate only ops times, and fetch corresponding columns using:

1. Current num_inx (column index).
2. Walking down on the column using next_inx = num_inx + i*group_size where i is [0, group_size - 1].

Then we will apply the corresponding operation.

In part 2, honestly, I would cry. I spent a lot of time fighting a wrong structure. Good sephalophold math!

This time, we parse each column. After all column numbers are parsed until the separator spaces, we group them and append to our expression numbers list (matrix).

We utilize intermediate nums_col list to store the current column numbers.

On each iteration, we use current string tracker, set to empty initially.
Then, we iterate row-wise: column=curr_colum, row=len(input_numbers) (note, our input_numbers is not the list of single digits, but rows).
On iteration, we concatenate current character with the tracker.

Then, we strip the whitespaces and if:
1. Resulting tracker is just -- '', we append our parsed numbers and update nums_col utility list.
2. Otherwise, we append tracker to nums_col.

Now we can iterate over ops and directly apply them to their corresponding parsed numbers!

### Day 7

Part 1: pure simulation with read/update.
Each split increments the count. The point is to correctly put "|".

Part 2: I already wrote the idea in the file.

In my first implementation, the program ran indefinitely. Here I asked **AI** is the program was having infinite recursion (not depth, but just not stopping; this questions seems silly). It said yes, but I was sure.

Then it told

```
No, you shouldn't wait.
With 120 rows and the branching structure in your input, you're likely facing exponential path explosion, not infinite recursion.

You need memoization - cache results for coordinates you've already computed:
```


Facepalm moment. This was the first case I am using memoization after using it for fibonacci once.

Then I added memo and got it done.

### Day 8

This puzzle was very blurry. Brute-force just was impossible.

I asked AI a very general question: what are the data structures/algorithms for shortest distance computing in 3D?

It listed k-d tree and other fancy names. I explored methods like agglomeration.

But the idea was: create a cluster. Since distances are sorted (with box idxs attached), we group two-by-two.

But I couldn't get the right output.

Then AI told about UnionFind and gave its implementation and how I could solve the problem. I learned and implemented: still does not work.

And asked AI to help actually understand the requirements: connections. Still didn't work. Turns out, when we do nothing, we need to count that attempt as a connection too.

I realized I didn't even need AI here: my approach was correct, but needed that connection insight. Then I set my solutions as primary files.

### Day 9

Part 1: brute force.
Part 2: the problem.

I tried my own approach. First, implemented algorithm for generating borders.
Then, the next step was to fill in the area: but this is expensive.

I asked AI how we could do it fast (since speed was problem). It gave some strategies for efficient green tile coordinate generation: but it sucked.

Finally, I looked at reddit: there were visualizations.
People hinted at not complicating: Aha!

The picture looked like a big hole: this means we can generate borders only and on each pair, imagine a rectangle and check its edges if they're within that row range!

Done!

### Day 10

For part 1, I asked AI how could I generate combinations without dynamic loop (to me, seemed complicated).
It proposed some strategies which included bit masking.

I was blown away: we can use bit masking to read binry version of number as combination!

For the second part, I noticed it is Linear Algebra. I knew we could represent operations as vectors and the output is their linear combination.

Then searched for how to compute matrix solutions. First of, it is Gauss-Jordan elimination -- but it didn't work.

The problem was special: integer linear programming.

Then I went to reddit and saw a comment saying "that pulp solved it".

Then, pulp was my way, and it was incredibly expressive & fast.

### Day 11


Part 1 is trivial.

For part 2, it really wasn't.
I tried recursive approches with state tracking but it just couldn't scale.

I asked AI for algorithms to ensure that some specific nodes are explored in the path.

Its idea was topological sort + dynamic programming. That was clever, and I understood some of the idea.

But, at the end, making it explain more easily, I ended up with code. I submitted -- right.

But that was wrong way! Honestly, I was really tired at the time after exams.

Then, I went on creating totally new approach: we can compute by segmenting!

Instead of state tracking which was problematic in my failed attempts, we can separate the path into three segments, ensuring the node pass.

The next problem was just memoization. But this time, it was trivial (not state tracking, pure value computation).

The first submission was clearly wrong thing to do.

### Day 12

When you realize that what you're looking is just science: NP-hard problem.

Reddit to go: people already observed the pattern and the NP-hard part was omitted.


---


This journey was not easy. Alongside to its fun, it was definitely a test to my consistency, patience, honesty, and my real want to make impossible possible.

If I want to describe it,

"I really really every single day with sacrifices climbed 1-3 positions up the mountain and made to the goal -- 10."

Exams, weekends, rest, hunger -- hopefully for something valuable.
