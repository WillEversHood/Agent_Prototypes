## Analysis of Parent Selection Functions

There are fundamental differences in the strategies that ShinkaEvolve and a math focussed solver like BFS-Prove which heavily influences the ways in which we can make direct comparisons between the two.

### Shinka Evolve

Shinka Evolve is a generalist in the most extreme sense. It has been developed and advertised for the explicit purpose of being able to perform very well at any task requiring logic and 'discovery': Code optimization, mathematics, agent design, etc. This means it is highly capable and it also means it is not configured for any one purpose and can be quite inefficient. There are quantitative structures that make this evident.

### BFS-Prover

BFS-Prover is a purpose built mathematics solving system. It is efficient and employs such a simple solution space exploring algorithm (best first search) in part because the policy model has been finetuned and developed for the express purpose of solving methematics problems. It could not design an agent if it was asked to without significant modifications to its source code and expensive retraining for a new agent specific policy generator. 

### Parent Selection Functions

![Power-law Selection Heatmap](search_space_maps.png)

The first 2 on the left represent the parent selection functions from shinka Evolve. They are a custom weighted function, and a power law selection function. The heat map to the far right represents a performance based selection function from BFS-Prover. I have shown it here without the log normalization for depth. The inclusion of log normalization for depth in the BFS-Prover makes a great deal of sense, as BFS-prover has no specific structures designed to introduce archived or 'old' material to new products. Has no inherent ability to retrace its steps upon finding a failing path. Then log normalization makes a good deal of sense it allows us to prioritize selecting deeper or shallower nodes as parents, so we can strike a balance for each problem or competition between exploitation and exploration. This simplicity makes this system fast and efficient, but it also means that it is quite limited. In ShinkaEvolve the parent selection functions are not responsible for management in this sense. Certainly, they can select older parents from which to explore, but that is not their responsibility or focus at least functorially like it is with BFS-Search. ShinkaEvolve is built with forced and configurable introduction of archived material as a seperate strucuture. It also has meta review of this and other processes such that as it runs on a problem it optimizes all of these process for the best possible results while running. For problem sets with variance and diversity this makes a system like shinka evolve a clear choice; though, it will be slower and less efficient and comparably effective to a system like BFS-Prover on simple problems.

### Power Law Selection Function

This parent selection function can be toggled to be anything from a random sampling to purely hill climbing and exlpoitive. It makes quick work of easier problems and is quite similar to the parent selection function in BFS-prover aside from it being log normalized for depth.

### Weighted Selection Function

This function is weighted between selecting for novelty and selecting for performance. Shinka Evolve used the number of children is as a proxy for novelty. This is somewhat intuitive as these parent's children contian their strategies and fewer children means that a given strategy has been evolved less. The other side of this function selects for performance qualities in a similar way to both the power law function and BFS-prover. The balance between exploration and exploitation can be adjusted with a parameter here as well. From my reading I have seen that this parent selection function helps ShinkaEvolve excel at the most tricky and difficult problems that exist at the edge of current understanding e.g. the circle packing problem. As can be seen it focusses on selecting nodes that have not been explored and that are highly likely to be successful. Intuitively it makes some sense then that this strategy is a helpful for problems that require innovation. 

![Power-law Selection Heatmap](Wheighted_function_2.png)

The weakness of this function is that it is heavily preoccupied by pursuing novelty in the search space. Even if we increase its' focus on performance by increasing the lambda coefficient to 20 high performing attempts with no children will always be explored first. For difficult problems this is great and it acts like regularization in a LLM, preventing ShinkaEvolve from converging to quickly on any strategy. For an easy problem exploration does not matter and can be wasteful hence, highlighting the usefulness of strategies like BFS-search for easier problems.

## Takeaways 

ShinkaEvolve is a highly capable learning system that can solve highly difficult problems by balancing exploitation of effective strategies, evolving promising strategies, and forcing novelty by occasionally mixing seperate strategies and intermixing current strategies with older highly rated strategies. It has shortcomings as well. It is not idealized for use in a business setting and could benefit from the addition of automatic modulation between its exploration focussed parent selection functions and its exploitation focussed parent selection function(power law). Additionally, focussing on making the power law selection highly exploitive at easy problems would also be beneficial. ShinkaEvolve could also see improvements in more challenging problems. If it were required to optimize a very large code base, or math proof with thousands of lines and many individual files or concepts, piece-wise solving would be a vital strategy to integrate. ShinkaEvolve could currently be susceptible to the same issues confronting other bleeding edge solver where they struggle to maintain a good understanding of the problem focuse at large, leading to misaligned goals and agenda within a solver. Finally, I know Artemis uses GA, though I am not privy to its specifics, It seems prudent to compare and contrast the two and evaluate what can be adapted to improve Artemis moving foreward.

