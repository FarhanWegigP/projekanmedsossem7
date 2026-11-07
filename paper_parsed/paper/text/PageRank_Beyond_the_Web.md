---
sumber: paper/PageRank Beyond the Web.pdf
doi: -
---

# **PAGERANK BEYOND THE WEB** 

## DAVID F. GLEICH 

**Abstract.** Google’s PageRank method was developed to evaluate the importance of web-pages via their link structure. The mathematics of PageRank, however, are entirely general and apply to any graph or network in any domain. Thus, PageRank is now regularly used in bibliometrics, social and information network analysis, and for link prediction and recommendation. It’s even used for systems analysis of road networks, as well as biology, chemistry, neuroscience, and physics. We’ll see the mathematics and ideas that unite these diverse applications. 

## **Key words.** PageRank, Markov chain 

**1. Google’s PageRank.** Google created PageRank to address a problem they encountered with their search engine for the world wide web [Brin and Page, 1998; Page et al., 1999]. Given a search query from a user, they could immediately find an immense set of web pages that contained virtually the exact same words as the user entered. Yet, they wanted to incorporate a measure of a page’s importance into these results to distinguish highly recognizable and relevant pages from those that were less well known. To do this, Google designed a system of scores called PageRank that used the link structure of the web to determine which pages are important. While there are many derivations of the PageRank equations [Langville and Meyer, 2006; Pan et al., 2004; Higham, 2005], we will derive it based on a hypothetical random web surfer. Upon visiting a page on the web, our random surfer tosses a coin. If it comes up heads, the surfer randomly clicks a link on the current page and transitions to the new page. If it comes up tails, the surfer _teleports_ to a – possibly random – page independent of the current page’s identity. Pages where the random surfer is more likely to appear based on the web’s structure are more important in a PageRank sense. 

More generally, we can consider random surfer models on a graph with an arbitrary set of nodes, instead of pages, and transition probabilities, instead of randomly clicked links. The teleporting step is designed to model an external influence on the importance of each node and can be far more nuanced than a simple random choice. Teleporting _is_ the essential distinguishing feature of the PageRank random walk that had not appeared in the literature before [Vigna, 2009]. It ensures that the resulting importance scores always exist and are unique. It also makes the PageRank importance scores easy to compute. 

These features: simplicity, generality, guaranteed existence, uniqueness, and fast computation are the reasons that PageRank is used in applications far beyond its origins in Google’s web-search. (Although, the success that Google achieved no doubt contributed to additional interest in PageRank!) In biology, for instance, new microarray experiments churn out thousands of genes relevant to a particular experimental condition. Models such as GeneRank [Morrison et al., 2005] deploy the exact same motivation as Google, and almost identical mathematics in order to assist biologists in finding and ordering genes related to a microarray experiment or related to a disease. Throughout our review, we will see applications of PageRank to biology, chemistry, ecology, neuroscience, physics, sports, and computer systems. 

Two uses underlie the majority of PageRank applications. In the first, PageRank is used as a network centrality measure [Kosch¨utzki et al., 2005]. A network centrality score yields the importance of each node in light of the entire graph structure. And the goal is to use PageRank to help understand the graph better by focusing on what 

PageRank reveals as important. It is often compared or contrasted with a host of other centrality or graph theoretic measures. These applications tend to use global, near-uniform teleportation behaviors. 

In the second type of use, PageRank is used to illuminate a region of a large graph around a target set of interest; for this reason, we call the second use a localized measure. It is also called personalized PageRank based on PageRank’s origins in the web. Consider a random surfer in a large graph that periodically teleports back to a single start node. If the teleportation is sufficiently frequent, the surfer will never move far from the start node, but the frequency with which the surfer visits nodes before teleporting reveals interesting properties of this localized region of the network. Because of this power, teleportation behaviors are much more varied for these localized applications. 

**2. The mathematics of PageRank.** There are many slight variations on the PageRank problem, yet there is a core definition that applies to the almost all of them. It arises from a generalization of the random surfer idea. Pages where the random surfer is likely to appear have large values in the stationary distribution of a Markov chain that, with probability _α_ , randomly transitions according to the link structure of the web, and with probability 1 _− α_ teleports according to a _teleportation distribution vector_ **v** , where **v** is usually a uniform distribution over all pages. In the generalization, we replace the notion of “transitioning according to the link structure of the web” with “transitioning according to a stochastic matrix **P** .” This simple change divorces the mathematics of PageRank from the web and forms the basis for the applications we discuss. Thus, it abstracts the random surfer model from the introduction in a relatively seamless way. Furthermore, the vector **v** is a critical modeling tool that distinguishes between the two typical uses of PageRank. For centrality uses, **v** will resemble a uniform distribution over all possibilities; for localized uses, **v** will focus the attention of the random surfer on a region of the graph. 

Before stating the definition formally, let us fix some notation. Matrices and vectors are written in bold, Roman letters ( **A** _,_ **x** ), scalars are Greek or indexed, unbold Roman ( _α, Ai,j_ ). The vector **e** is the column vector of all ones, and all vectors are column vectors. 

Let _Pi,j_ be the probability of transitioning from page _j_ to page _i_ . (Or more generally, from “thing _j_ ” to “thing _i_ ”.) The stationary distribution of the PageRank Markov chain is called the PageRank vector **x** . It is the solution of the eigenvalue problem: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0002-07.png]

<!-- Start of picture text -->
( α P  + (1  − α ) ve T ) x  =  x . (2.1)<br><!-- End of picture text -->

Many take this eigensystem as the definition of PageRank [Langville and Meyer, 2006]. We prefer the following definition instead: 

Definition 2.1 (The PageRank Problem). _Let_ **P** _be a column-stochastic matrix where all entries are non-negative and the sum of entries in each column is 1. Let_ **v** _be a column stochastic vector_ ( **e**<sup>_T_</sup> **v** = 1) _, and let_ 0 _< α <_ 1 _be the teleportation parameter. Then the PageRank problem is to find the solution of the linear system_ 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0002-10.png]

<!-- Start of picture text -->
( I  − α P ) x  = (1  − α ) v , (2.2)<br><!-- End of picture text -->

_where the solution_ **x** _is called the PageRank vector._ 

The eigenvector and linear system formulations are equivalent if we seek an eigenvector **x** of (2.1) with **x** _≥_ 0 and **e**<sup>_T_</sup> **x** = 1, in which case: 

**x** = _α_ **Px** + (1 _− α_ ) **ve**<sup>_T_</sup> **x** = _α_ **Px** + (1 _− α_ ) **v** _⇔_ ( **I** _− α_ **P** ) **x** = (1 _− α_ ) **v** _._ 

We prefer the linear system because of the following reasons. In the linear system setup, the existence and uniqueness of the solution is immediate: the matrix **I** _− α_ **P** is a diagonally dominant M-matrix. The solution **x** is non-negative for the same reason. Also, there is only one possible normalization of the solution: **x** _≥_ 0 and **e**<sup>_T_</sup> **x** = 1. Anecdotally, we note that, among the strategies to solve PageRank problems, those based on the linear system setup are both more straightforward and more effective than those based on the eigensystem approach. And in closing, Page et al. [1999] describe an iteration more akin to a linear system than an eigenvector. 

Computing the PageRank vector **x** is simple. The humble iteration 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0003-04.png]

<!-- Start of picture text -->
x ( k +1) =  α Px ( k ) + (1  − α ) v where x (0) =  v or x (0) = 0<br><!-- End of picture text -->

is equivalent both to the power method on (2.1) and the Richardson method on (2.2), and more importantly, it has excellent convergence properties when _α_ is not too close to 1. To see this fact, note that the true solution **x** = _α_ **Px** + (1 _− α_ ) **v** and consider the error after a single iteration: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0003-06.png]

<!-- Start of picture text -->
x  − x ( k +1) = [ α Px  + (1  − α ) v ] − [ α Px ( k ) + (1  − α ) v ] =  α P ( x  − x ( k ) ) .<br>� �� � � �� �<br>the true solution x the updated iterate x ( k +1)<br><!-- End of picture text -->

Thus, the following theorem characterizes the error after _k_ iterations from two different starting conditions: 

Theorem 2.2. _Let α,_ **P** _,_ **v** _be the data for a PageRank problem to compute a PageRank vector_ **x** _. Then the error after k iterations of the update_ **x**<sup>(</sup><sup>_k_+1)</sup> = _α_ **Px**<sup>(</sup><sup>_k_)</sup> + (1 _− α_ ) **v** _is:_ 

_1. if_ **x**<sup>(0)</sup> = **v** _, then ∥_ **x** _−_ **x**<sup>(</sup><sup>_k_)</sup> _∥_ 1 _≤∥_ **x** _−_ **v** _∥_ 1 _α_<sup>_k_</sup> _≤_ 2 _α_<sup>_k_</sup> _; or_ 

_2. if_ **x**<sup>(0)</sup> = 0 _, then the error vector_ **x** _−_ **x**<sup>(</sup><sup>_k_)</sup> _≥_ 0 _for all k and ∥_ **x** _−_ **x**<sup>(</sup><sup>_k_)</sup> _∥_ 1 = **e**<sup>_T_</sup> ( **x** _−_ **x**<sup>(</sup><sup>_k_)</sup> ) = _α_<sup>_k_</sup> _._ 

Common values of _α_ range between 0 _._ 1 and 0 _._ 99; hence, in the worst case, this method needs at most 3656 iterations to converge to a global 1-norm error of 2<sup>_−_52</sup> _≈_ 10<sup>_−_16</sup> (because _α_<sup>3656</sup> _≤_ 2<sup>_−_53</sup> to account for the possible factor of 2 if starting from **x**<sup>(0)</sup> = **v** ). For the majority of applications we will see, the matrix **P** is sparse with fewer than 10 _,_ 000 _,_ 000 non-zeros; and thus, these solutions can be computed efficiently on a modern laptop computer. 

Aside 2.3. _Although this theorem seems to suggest that_ **x**<sup>(0)</sup> = 0 _is a superior choice, practical experience suggests that starting with_ **x**<sup>(0)</sup> = **v** _results in a faster method. This may be confirmed by using a computable bound on the error based on the residual. Let_ **r**<sup>(</sup><sup>_k_)</sup> = (1 _− α_ ) **v** _−_ ( **I** _− α_ **P** ) **x**<sup>(</sup><sup>_k_)</sup> = **x**<sup>(</sup><sup>_k_+1)</sup> _−_ **x**<sup>(</sup><sup>_k_)</sup> _be the residual after k iterations. We can use ∥_ **x** _−_ **x**<sup>(</sup><sup>_k_)</sup> _∥_ 1 = _∥_ ( **I** _− α_ **P** )<sup>_−_1</sup> **r**<sup>(</sup><sup>_k_)</sup> _∥_ 1 _≤_ 1 _−_ <u>1</u> _α_<sup>_∥_</sup><sup>**r**(</sup><sup>_k_)</sup><sup>_∥_</sup> 1<sup>_inorderto_</sup> _check for early convergence._ 

This setup for PageRank, where the choice of **P** , **v** , and _α_ vary by application, applies broadly as the subsequent sections show. However, in many descriptions, authors are not always careful to describe their contributions in terms of a column stochastic matrix **P** and distribution vector **v** . Rather, they use the following pseudoPageRank system instead: 

Definition 2.4 (The pseudo-PageRank problem). _Let_ **P**<sup>**¯**</sup> _be a column substochastic matrix where P_<sup>¯</sup> _i,j ≥_ 0 _and_ **e**<sup>_T_</sup><sup>**¯**</sup> **P** _≤_ **e**<sup>_T_</sup> _element-wise. Let_ **f** _be a non-negative vector, and let_ 0 _< α <_ 1 _be a teleportation parameter. Then the pseudo-PageRank problem is to find the solution of the linear system_ 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0003-15.png]

<!-- Start of picture text -->
( I  − α P ¯ ) y  =  f (2.3)<br><!-- End of picture text -->

_where the solution_ **y** _is called the pseudo-PageRank vector._ 

Again, the pseudo-PageRank vector always exists and is unique because **I** _− α_ **P**<sup>**¯**</sup> is also a diagonally dominant M-matrix. Boldi et al. [2007] was the first to formalize this definition and distinction between PageRank and pseudo-PageRank, although they used the term PseudoRank and the normalization ( **I** _− α_ **P**<sup>**¯**</sup> ) **y** = (1 _− α_ ) **f** ; some advantages of this alternative form are discussed in Section 5.2. The two problems are equivalent in the following formal sense (which has an intuitive understanding explained in Section 3.1, Strongly Preferential PageRank): 

Theorem 2.5. _Let_ **y** _be the solution of a pseudo-PageRank system with α,_ **P**<sup>**¯**</sup> _and_ **f** _. Let_ **v** = **f** _/_ ( **e**<sup>_T_</sup> **f** ) _. Then if_ **y** _is renormalized to sum to_ 1 _, that is_ **x** = **y** _/_ ( **e**<sup>_T_</sup> **y** ) _, then_ **x** _is the solution of a PageRank system with α,_ **P** = **P**<sup>**¯**</sup> + **vc**<sup>_T_</sup> _, and_ **v** _, where_ **c**<sup>_T_</sup> = **e**<sup>_T_</sup> _−_ **e**<sup>_T_</sup><sup>**¯**</sup> **P** _≥_ 0 _is a correction vector to make_ **P**<sup>**¯**</sup> _stochastic._ 

_Proof_ . First note that _α,_ **P** , and **v** is a valid PageRank problem. This is because **f** is non-negative and thus **v** is column stochastic by definition, and also **P** is column stochastic because **c** _≥_ 0 (hence **P** _≥_ 0) and **e**<sup>_T_</sup> **P** = **e**<sup>_T_</sup><sup>**¯**</sup> **P** + **c**<sup>_T_</sup> = **e**<sup>_T_</sup> . Next, note that the solution of the PageRank problem for **x** satisfies: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0004-06.png]

<!-- Start of picture text -->
x  =  α Px ¯  +  α vc T x  + (1  − α ) v  =  α Px ¯  +  γ f where γ = α c T  x  + (1  − α ) .<br>e T f<br><!-- End of picture text -->

Hence ( **I** _− α_ **P**<sup>**¯**</sup> ) **x** = _γ_ **f** and so **x** = _γ_ **y** . But, we know that **e**<sup>_T_</sup> **x** = 1 because **x** is a solution of a PageRank problem, and the theorem follows. 

The importance of this theorem is it shows that underlying any pseudo-PageRank system is a true PageRank system in the sense of Definition 2.1. The difference is entirely in terms of the normalization of the solution – which was demonstrated by Del Corso et al. [2004]; Berkhin [2005]; Del Corso et al. [2005]. The result of Theorem 2.2 also applies to solving the pseudo-PageRank system, albeit with the following revisions: 

Theorem 2.6. _Let α,_ **P**<sup>**¯**</sup> _,_ **f** _be the data for a pseudo-PageRank problem to compute a pseudo-PageRank vector_ **y** _. Then the error after k iterations of the update_ **y**<sup>(</sup><sup>_k_+1)</sup> = _α_ **Py**<sup>**¯**(</sup><sup>_k_)</sup> + **f** _is:_ 

_1. if_ **y**<sup>(0)</sup> = 1 _−_ <u>1</u> _α_<sup>**f**</sup><sup>_,then∥_</sup><sup>**y**</sup><sup>_−_</sup><sup>**y**(</sup><sup>_k_)</sup><sup>_∥_</sup> 1<sup>_≤∥_</sup><sup>**y**</sup><sup>_−_</sup><sup>**f**</sup><sup>_∥_</sup> 1<sup>_αk≤_</sup><sup><u>2</u></sup> 1<sup>**<u>e</u>**</sup> _−_<sup>_T_</sup> _α_<sup>**<u>f</u>**</sup><sup>_αk;or_</sup> 

_2. if_ **y**<sup>(0)</sup> = 0 _, then the error vector_ **y** _−_ **y**<sup>(</sup><sup>_k_)</sup> _≥_ 0 _for all k and ∥_ **y** _−_ **y**<sup>(</sup><sup>_k_)</sup> _∥_ 1 = **e**<sup>_T_</sup> ( **y** _−_ **y**<sup>(</sup><sup>_k_)</sup> ) _≤ α_<sup>_k_</sup> _._ 

Aside 2.7. _The error progression proceeds at the same rate for both PageRank and pseudo-PageRank. This can be improved for pseudo-PageRank if the vector_ **c**<sup>_T_</sup> = **e**<sup>_T_</sup> _−_ **e**<sup>_T_</sup><sup>**¯**</sup> **P** _>_ 0 _(element-wise). In such cases, then we can derive an equivalent system with a smaller value of α and a suitably rescaled matrix_ **P**<sup>**¯**</sup> _._ 

These formal results represent the mathematical foundations of all of the PageRank systems that arise in the literature (with a few technical exceptions that we will study in Section 5). The results depend only on the construction of a stochastic matrix or sub-stochastic matrix, a teleportation distribution, and a parameter _α_ . Thus, they apply generally and have no intrinsic relationship back to the original motivation of PageRank for the web. Each type of PageRank problem has a unique solution that always exists, and the two convergence theorems justify that simple algorithms for PageRank converge to the unique solutions quickly. These are two of the most attractive features of PageRank. 

One final set of mathematical results is important to understand the behavior of localized PageRank; however, the precise statement of these results requires a lengthy and complicated diversion into graph partitioning, graph cuts, and spectral graph 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0005-02.png]

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0005-03.png]

Fig. 2.1. _An illustration of the empirical properties of localized PageRank vectors with teleportation to a single node in an isolated region. In the graph at left, the teleportation vector is the single circled node. The PageRank vector is shown as the node color in the right figure. PageRank values remain high within this region and are nearly zero in the rest of the graph. Theory from Andersen et al. [2006] explains when this property occurs._ 

theory. Instead, we’ll state this a bit informally. Suppose that we solve a localized PageRank problem in a large graph, but the nodes we select for teleportation lie in a region that is somehow isolated, yet connected to the rest of the graph. Then the final PageRank vector is large only in this isolated region and has small values on the remainder of the graph. This behavior is exactly what most uses of localized PageRank want: they want to find out what is nearby the selected nodes and far from the rest of the graph. Proving this result involves spectral graph theory, Cheeger inequalities, and localized random walks – see Andersen et al. [2006] for more detail. Instead, we illustrate this theory with Figure 2.1. 

Next, we will see some of the common constructions of the matrices **P** and **P**<sup>**¯**</sup> that arise when computing PageRank on a graph. These justify that PageRank is also a simple construction. 

**3. PageRank constructions.** When a PageRank method is used within an application, there are two common motivations. In the centrality case, the input is a graph representing relationships or flows between a set of things – they may be documents, people, genes, proteins, roads, or pieces of software – and the goal is to determine the expected importance of each piece in light of the full set of relationships and the teleporting behavior. This motivation was Google’s original goal in crafting PageRank. In the localized case, the input is also the same type of graph, but the goal is to determine the importance relative to a small subset of the objects. In either case, we need to build a stochastic or sub-stochastic matrix from a graph. In this section, we review some of the common constructions that produce a PageRank or pseudo-PageRank system. For a visual overview of some of the possibilities, see Figures 3.1 and 3.2. 

_Notation for graphs and matrices._ Let **A** be the adjacency matrix for a graph where we assume that the vertex set is _V_ = _{_ 1 _, . . . , n}_ . The graph could be directed, in which case **A** is non-symmetric, or undirected, in which case **A** is symmetric. The graph could also be weighted, in which case _Ai,j_ gives the positive weight of edge ( _i, j_ ). Edges with zero weight are assumed to be irrelevant and equivalent to edges that are not present. For such a graph, let **d** be the vector of node out-degrees, or equivalently, the vector of row-sums: **d** = **Ae** . The matrix **D** is simply the diagonal matrix with **d** on the diagonal. Weighted graphs are extremely common in applications when the 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0006-02.png]

<!-- Start of picture text -->
Applications & Theory &<br>Constructions Algorithms<br>Strongly preferential Pseudo-<br>PageRank PageRank<br>Reverse Dirichlet Eigensystems<br>Directed or<br>undirected Randomwalk Substochasticmatrix Weakly preferentialPageRank PageRank<br>graph<br>Linear systems<br>Weighted<br>Sink preferential<br>PageRank Other transformations<br><!-- End of picture text -->

Fig. 3.1. _An overview of PageRank constructions and how they relate. The vast majority of PageRank applications fall somewhere on the red path._ 

weights reflect a measure of the _strength_ of the relationships between two nodes. 

**3.1. The standard random walk.** In the standard construction of PageRank, the matrix **P** represents a uniform random walk operation on the graph **A** . When the graph is weighted, the simple generalization is to model a non-uniform walk that chooses subsequent nodes with probability proportional to the connecting edge’s weight. The elements of **P**<sup>**¯**</sup> are rather similar between the two cases: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0006-06.png]

<!-- Start of picture text -->
P ¯ j,i = Ai,j = Ai,j = probability of taking the transition<br>� k Ai,k di from i to j via a random walk step .<br><!-- End of picture text -->

Notice two features of this construction. First, we transpose between _j, i_ and _i, j_ . This is because _Ai,j_ indicates an edge from node _i_ to node _j_ , whereas the probability transition matrix element _i, j_ indicates that node _i can be reached_ via node _j_ . Second, we have written **P**<sup>**¯**</sup> and _P_<sup>¯</sup> _j,i_ here because there may be nodes of the graph with _no outlinks_ . These nodes are called _dangling nodes_ . Dangling nodes complicate the construction of stochastic matrices **P** in a few ways because we must specify a behavior for the random walk at these nodes in order to fully specify the stochastic matrix. 

As a matrix formula, the standard random walk construction is: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0006-09.png]

<!-- Start of picture text -->
¯P  =  A T D + .<br><!-- End of picture text -->

Here, we have used the _pseudo-inverse_ of the degree matrix to “invert” the diagonal matrix in light of the dangling nodes with 0 out-degrees. Let **c**<sup>_T_</sup> be the sub-stochastic correction vector. For the standard random walk construction, **c**<sup>_T_</sup> is just an indicator vector for the dangling nodes: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0006-11.png]

<!-- Start of picture text -->
1 node i is dangling<br>ci = 1  − � P ¯ k,i =<br>0 otherwise.<br>k �<br><!-- End of picture text -->

We shall now see a few ideas that turn these sub-stochastic matrices into fully stochastic PageRank problems. 

_Strongly Preferential PageRank._ Given a directed graph with dangling nodes, the standard random walk construction produces the sub-stochastic matrix **P**<sup>**¯**</sup> described above. If we had just used this matrix to solve a pseudo-PageRank problem with 

a stochastic teleportation vector **f** = (1 _− α_ ) **v** , then, by Theorem 2.5, the result is equivalent up to normalization to computing PageRank on the matrix: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0007-03.png]

<!-- Start of picture text -->
P  = P ¯  +  cv T .<br><!-- End of picture text -->

This construction models a random walk that transitions according to the distribution **v** when visiting a dangling node. This behavior reinforces the effect of the teleportation vector **v** , or preference vector as it is sometimes called. Because of this reinforcement, Boldi et al. [2007] called the construction **P** = **P**<sup>**¯**</sup> + **cv**<sup>_T_</sup> a _strongly preferential PageRank_ problem. Again, many authors are not careful to _explicitly_ choose a correction to turn the sub-stochastic matrix into a stochastic matrix. Their lack of choice, then, _implicitly_ chooses the strongly preferential PageRank system. 

_Weakly Preferential PageRank & Sink Preferential PageRank._ Boldi et al. [2007] also proposed the _weakly preferential PageRank_ system. In this case, the behavior of the random walk at dangling nodes is adjusted _independently_ of the choice of teleportation vector. For instance, Langville and Meyer [2004] advocates transitioning uniformly from dangling nodes. In such a case, let **u** = **e** _/n_ be the uniform distribution vector, then a weakly preferential PageRank system is: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0007-06.png]

<!-- Start of picture text -->
P  = P ¯  +  cu T .<br><!-- End of picture text -->

We note that another choice of behavior is for the random walk to remain at dangling nodes until it moves away via a teleportation step: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0007-08.png]

<!-- Start of picture text -->
P  = P ¯  + diag( c ) .<br><!-- End of picture text -->

We call this final method _sink preferential PageRank_ . These systems are less common. These choices should be used when the matrix **P** models some type of information or material flow that must be decoupled from the teleporting behavior. 

**3.2. Reverse PageRank.** In reverse PageRank, we compute PageRank on the transposed graph **A**<sup>_T_</sup> . This corresponds to reversing the direction of each edge ( _i, j_ ) to be an edge ( _j, i_ ). Reverse PageRank is often used to determine _why_ a particular node is important rather than _which_ nodes are important [Fogaras, 2003; Gy¨ongyi et al., 2004; Bar-Yossef and Mashiach, 2008]. Intuitively speaking, in reverse PageRank, we model a random surfer that follows in-links instead of out-links. Thus, large reverse PageRank values suggest nodes that can reach many nodes in the graph. When these are localized, they then provide evidence for why a node has large PageRank. 

**3.3. Dirichlet PageRank.** Consider a PageRank problem where we wish to fix the importance score of a subset of nodes [Chung et al., 2011]. Let _S_ be a subset of nodes such that _i ∈ S_ implies than _vi_ = 0. A Dirichlet PageRank problem seeks a solution of PageRank where each node _i_ in _S_ is fixed to a _boundary_ value _bi_ . Formally, the goal is to find **x** : 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0007-12.png]

<!-- Start of picture text -->
( I  − α P ) x  = (1  − α ) v where xi =  bi for i ∈ S.<br><!-- End of picture text -->

These problems reduce to solving a pseudo-PageRank system. Consider a block partitioning of **P** based on the set _S_ and the complement set of vertices _S_<sup>¯</sup> : 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0007-14.png]

<!-- Start of picture text -->
P  = P S,  ¯ S .<br>� PP  ¯ S,SS,S P  ¯ S,S  ¯�<br><!-- End of picture text -->

Then the Dirichlet PageRank problem is 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0008-02.png]

<!-- Start of picture text -->
I 0<br>= (1  − α ) .<br>� −α P  ¯ S,S I  − α P  ¯ S,S  ¯�� xb S  ¯� � v 0 ¯ S �<br><!-- End of picture text -->

This system is equivalent to a pseudo-PageRank problem with **P**<sup>**¯**</sup> = **P** ¯ _S,S_ ¯ and **f** = (1 _− α_ ) **v** ¯ _S_ + _α_ **P** ¯ _S,S_ **b** . 

**3.4. Weighted PageRank.** In the standard random walk construction for PageRank on an unweighted graph, the probability of transitioning from node _i_ to any of it’s neighbors _j_ is the same: 1 _/di_ . Weighted PageRank [Xing and Ghorbani, 2004; Jiang, 2009] alters this assumption such that the walk preferentially visits high-degree nodes. Thus, the probability of transitioning from node _i_ to node _j_ depends on the degree of _j_ relative to the total sum of degrees of all _i_ ’s neighbors. In our notation, if the input is adjacency matrix **A** with degree matrix **D** , then the sub-stochastic matrix **¯P** is given by the non-uniform random walk construction on the weighted graph with adjacency matrix **W** = **AD** , that is, **P**<sup>**¯**</sup> = **DA**<sup>_T_</sup> diag( **ADe** )<sup>+</sup> . More generally, let **D** _W_ be a non-negative weighting matrix. It could be derived from the graph itself based on the out-degree, in-degree, or total-degree (the sum of in- and out-degree), or from some external source. Then **P**<sup>**¯**</sup> = **D** _W_ **A**<sup>_T_</sup> diag( **AD** _W_ **e** )<sup>_−_1</sup> . _Let us note that weighted PageRank uses a specific choice of weights for the prior importance of each node; the setting here already adapts seamlessly to edge-weighted graphs._ 

**3.5. PageRank on an undirected graph.** One final construction is to use PageRank on an undirected graph. Those familiar with Markov chain theory often find this idea puzzling at first. A uniform random walk on a connected, undirected graph has a well-known, unique stationary distribution [Stewart, 1994, is a good numerical treatment of such issues]: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0008-06.png]

<!-- Start of picture text -->
A � T �� D − � 1 x  =  x is solved by x  =  De / ( e T d ) .<br>P<br><!-- End of picture text -->

This works because both the row and column sums of **A** and **A**<sup>_T_</sup> are identical, and the resulting construction is a _reversible Markov chain_ [Aldous and Fill, 2002, is a good reference on this topic]. If _α <_ 1, then the PageRank Markov chain _is not_ a reversible Markov chain even on an undirected graph, and hence, has no simple stationary distribution. PageRank vectors of undirected graphs, when combined with carefully constructed teleportation vectors **v** , yield important information about the presence of small isolated regions in the graph [Andersen et al., 2006; Gleich and Mahoney, 2014]; formally these results involve graph cuts and small conductance sets. These vectors are most useful when the teleportation vector is far away from the uniform distribution, such as the case in Figure 2.1 where the graph is undirected. 

Aside 3.1. _Of course, if the teleportation distribution_ **v** = **De** _/_ ( **e**<sup>_T_</sup> **d** ) _, then the resulting chain is reversible. The PageRank vector is then equal to_ **v** _itself. There are also specialized PageRank-style constructions that preserve reversibility with more interesting stationary distributions [Avrachenkov et al., 2010]._ 

**4. PageRank applications.** When PageRank is used within applications, it tends to acquire a new name. We will see: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0009-02.png]

<!-- Start of picture text -->
3<br>2<br>4 5<br>1 6<br><!-- End of picture text -->

## A directed graph 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0009-04.png]

<!-- Start of picture text -->
0 0 0 0 0 0 0 1<br>1 0 1 0 0 0 2 0<br>0 0 0 0 1 0 1 0<br>A  = d  = c  =<br>0 1 1 0 1 0 3 0<br>0 0 0 0 0 1 1 0<br>0 0 0 0 1 0 1 0<br><!-- End of picture text -->

The adjacency matrix, degree vector, and correction vector 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0009-06.png]

<!-- Start of picture text -->
Random walk<br>0 1 / 2 0 0 0 0<br> 0 0 0 1 / 3 0 0 <br>¯P  = 0 1 / 2 0 1 / 3 0 0<br>0 0 0 0 0 0<br>0 0 1 1 / 3 0 1<br> 0 0 0 0 1 0 <br>¯P  =  A T D +<br><!-- End of picture text -->

# _Reverse_ 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0009-08.png]

<!-- Start of picture text -->
0 0 0 0 0 0<br> 1 0 1 / 2 0 0 0 <br>¯P  = 0 0 0 0 1 / 3 0<br>0 1 1 / 2 0 1 / 3 0<br>0 0 0 0 0 1<br> 0 0 0 0 1 / 3 0 <br>¯P  =  A  diag( A T e ) +<br><!-- End of picture text -->

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0009-09.png]

<!-- Start of picture text -->
Strongly preferential<br>0 1 / 2 0 0 0 0<br> 0 0 0 1 / 3 0 0 <br>P  = 1 / 3 1 / 2 0 1 / 3 0 0<br>1 / 3 0 0 0 0 0<br>1 / 3 0 1 1 / 3 0 1<br> 0 0 0 0 1 0 <br>P  = P ¯  +  vc T<br><!-- End of picture text -->

# _Dirichlet_ 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0009-11.png]

<!-- Start of picture text -->
0 0 1 / 3 0 0<br> 1 / 2 0 1 / 3 0 0 <br>¯P  = 0 0 0 0 0<br>0 1 1 / 3 0 1<br> 0 0 0 1 0 <br>S =  { 2 ,  3 ,  4 ,  5 ,  6 }<br>¯P  = ¯P  ¯ S,S ¯<br>S ⊂ V<br><!-- End of picture text -->

# _Weakly preferential_ 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0009-13.png]

<!-- Start of picture text -->
1 / 6 1 / 2 0 0 0 0<br> 1 / 6 0 0 1 / 3 0 0 <br>P  = 1 / 6 1 / 2 0 1 / 3 0 0<br>1 / 6 0 0 0 0 0<br>1 / 6 0 1 1 / 3 0 1<br> 1 / 6 0 0 0 1 0 <br>P  = P ¯  +  uc T<br>u ̸  =  v<br><!-- End of picture text -->

# _Weighted_ 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0009-15.png]

<!-- Start of picture text -->
0 1 / 4 0 0 0 0<br> 0 0 0 3 / 10 0 0 <br>¯P  = 0 3 / 4 0 3 / 10 0 0<br>0 0 0 0 0 0<br>0 0 1 4 / 10 0 1<br> 0 0 0 0 1 0 <br><!-- End of picture text -->

**¯P** = ( **D** _W_ **A**<sup>_T_</sup> ) diag( **AD** _W_ **e** )<sup>+</sup> **D** _W_ is a diagonal weighting matrix, e.g. total degree here 

Fig. 3.2. _A directed graph and some of the different PageRank constructions on that graph. For the stochastic constructions, we have_ **v**<sup>_T_</sup> = [ 0 0<sup><u>1</u></sup> 3 <u>13 13</u><sup>0 ]</sup><sup>_and_</sup><sup>**u**=</sup><sup>**e**</sup><sup>_/n.Notethatnode_4</sup><sup>_is_</sup> _dangling in the reverse PageRank construction. For the weighted construction, the total degrees are_ [ 1 3 3 3 4 2 ] _._ 

GeneRank TimedPageRank ObjectRank HostRank ProteinRank CiteRank FolkRank DirRank IsoRank AuthorRank ItemRank TrustRank MonitorRank PopRank BuddyRank BadRank BookRank FactRank TwitterRank VisualRank 

The remainder of this section explores the uses of PageRank within different domains. It is devoted to the most interesting and diverse uses and should not, necessarily, be read linearly. Our intention is not to cover the full details, but to survey the diversity of applications of PageRank. We recommend returning to the primary sources for additional detail. 

Chemistry _·_ §4.1 

Biology _·_ §4.2 

Neuroscience _·_ §4.3 

Engineered systems _·_ §4.4 

Mathematical systems _·_ §4.5 Sports _·_ §4.6 

Literature _·_ §4.7 

Bibliometrics _·_ §4.8 Databases _&_ Knowledge systems _·_ §4.9 Recommender systems _·_ §4.10 Social networks _·_ §4.11 The web, redux _·_ §4.12 

**4.1. PageRank in chemistry.** The term “graph” arose from “chemico-graph” or a picture of a chemical structure [Sylvester, 1878]. Much of this chemical terminology remains with us today. For instance, the valence of a molecule is the number of potential bonds it can make. The valence of a vertex is synonymous with its degree, or the number of connections it makes in the graph. It is fitting, then, that recent work by Mooney et al. [2012] uses PageRank to study molecules in chemistry. In particular, they use PageRank to assess the change in a network of molecules linked by hydrogen bonds among water molecules. Given the output of a molecular dynamics simulation that provides geometric locations for a solute in water, the graph contains edges between the water molecules if they have a potential hydrogen bond to a solute molecule. The goal is to assess the hydrogen bond potential of a solvent. The PageRank centrality scores using uniform teleportation with _α_ = 0 _._ 85 are strongly correlated with the degree of the node – which is expected – but the deviance of the PageRank score from the degree identifies important outlier molecules with smaller degree than many in their local regions. The authors compare the networks based the PageRank values with and without a solute to find structural differences. 

**4.2. PageRank in biology** **_&_ bioinformatics: GeneRank, ProteinRank, IsoRank.** Biology and bioinformatics are currently awash in network data. Some of the most interesting applications of PageRank arise when it is used to study these networks. Most of these applications use PageRank to reveal localized information about the graph based on some form of external data. 

_GeneRank._ Microarray experiments are a measurement of whether or not a gene’s expression is promoted or repressed in an experimental condition. Microarrays estimate the outcomes for thousands of genes simultaneously in a few experimental conditions. The results are extremely noisy. GeneRank [Morrison et al., 2005] is a PageRankinspired idea to help to denoise them. The essence of the idea is to use a graph of known relationships between genes to find genes that are highly related to those promoted or repressed in the experiment, but were not themselves promoted or repressed. Thus, they use the microarray expression results as the teleportation distribution vector for a PageRank problem on a network of known relationships between genes. The network of relationships between genes is undirected, unweighted with a few thousand nodes. This problem uses a localized teleportation behaviour and, experimentally, the best choice of _α_ ranges between 0 _._ 75 and 0 _._ 85. Teleporting is used to focus the search. 

_Finding correlated genes._ This same idea of using a network of known relationships in concert with an experiment encapsulates many of the other uses of PageRank in biology. Jiang et al. [2009] use a combination of PageRank and BlockRank [Kamvar et al., 2003; Kamvar, 2010] on tissue-specific protein-protein interaction networks in order to find genes related to type 2 diabetes. The teleportation is provided by 34 proteins known to be related to that disease with _α_ = 0 _._ 92. 

Winter et al. [2012] use PageRank to study pancreatic ductal adenocarcinoma, a type of cancer responsible for 130,000 deaths each year, with a particularly poor prognosis (2% mortality after five years). They identified seven genes that better predicted patient survival than all existing tools, and validated this in a clinical trial. One curious feature is that their teleportation parameter was small, _α_ = 0 _._ 3. This was chosen based on a cross-validation strategy in a statistically rigorous way. The particular type of teleportation they used was based on the correlation between the expression level of a gene and the survival time of the patient. 

_ProteinRank._ The goal of ProteinRank [Freschi, 2007] is similar, in spirit, to GeneRank. Given an undirected network of protein-protein interactions and human- 

curated functional annotations about what these proteins do, the goal is to find proteins that may share a functional annotation. Thus, the PageRank problem is, again, a localized use. The teleportation distribution is given by a random choice of nodes with a specific functional annotation. The PageRank vector reveals proteins that are highly related to those with this function, but do not themselves have that function labeled. 

_Protein distance._ Recall that the solution of a PageRank problem for a given teleportation vector **v** involves solving ( **I** _− α_ **P** ) **x** = (1 _− α_ ) **v** . The resolvent matrix **X** = (1 _− α_ )( **I** _− α_ **P** )<sup>_−_1</sup> corresponds to computing PageRank vectors that teleport to every individual node. The entry _Xi,j_ is the value of the _i_ th node when the PageRank problem is localized on node _j_ . One interpretation for this score is the PageRank that node _j_ contributes to node _i_ , which has the flavor of a similarity score between node _i_ and _j_ . Voevodski et al. [2009] base an affinity measure between proteins on this idea. Formally, consider an undirected, unweighted protein-protein interaction network. Compute the matrix **X** for _α_ = 0 _._ 85, and the affinity matrix **S** = min( **X** _,_ **X**<sup>_T_</sup> ). (For an undirected graph, a quick calculation shows that **X**<sup>_T_</sup> = **D**<sup>_−_1</sup> **XD** .) For each vertex _i_ in the graph, form links to the _k_ vertices with the largest values in row of _i_ of **S** . These PageRank affinity scores show a much larger correlation with known protein relationships than do other affinity or similarity metrics between vertices. 

_IsoRank._ Consider the problem of deciding if the vertices of two networks can be mapped to each other. The relationship between this problem and PageRank is surprising and unexpected; although precursor literature existed [Jeh and Widom, 2002; Blondel et al., 2004]. Singh et al. [2007] proposes a PageRank problem to estimate how much of a match the two nodes are in a diffusion sense. They call it IsoRank based on the idea of ranking graph isomorphisms. Let **P** be the Markov chain for one network and let **Q** be the Markov chain for the second network. Then IsoRank solves a PageRank problem on **Q** _⊗_ **P** . The solution vector **x** is a vectorized form of a matrix **X** where _Xij_ indicates a likelihood that vertex _i_ in the network underlying **P** will match to vertex _j_ in the network underlying **Q** . See Figure 4.1 for an example. If we have an apriori measure of similarity between the vertices of the two networks, we can add this as a teleportation distribution term. IsoRank problems are some of the largest PageRank problems around due to the Kronecker product (e.g. Gleich et al. [2010] has a problem with 4 billion nodes and 100 billion edges). But there are quite a few good algorithmic approaches to tackle them by using properties of the Kronecker product [Bayati et al., 2013] and low-rank matrices [Kollias et al., 2011]. 

The IsoRank authors consider the problem of matching protein-protein interaction networks between distinct species. The goal is to leverage insight about the proteins from a species such as a mouse in concert with a matching between mouse proteins and human proteins, based on their interactions, in order to hypothesize about possible functions for proteins in a human. For these problems, each protein is coded by a gene sequence. The authors construct a teleportation distribution by comparing the gene sequences of each protein using a tool called BLAST. They found that using _α_ around 0 _._ 9 gave the highest structural similarity between the two networks. 

**4.3. PageRank in neuroscience.** The human brain connectome is one of the most important networks, about which we understand surprisingly little. Applied network theory is one of a variety of tools currently used to study it [Sporns, 2011]. Thus, it is likely not surprising that PageRank has been used to study the properties of networks related to the connectome [Zuo et al., 2011]. Most recently, PageRank helped evaluate the importance of brain regions given observed correlations of brain activity. In the resulting graph, two voxels of an MRI scan are connected if the correlation 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0012-02.png]

<!-- Start of picture text -->
0 1 / 3 1 / 2 0<br>1 C 1 / 2 0 1 / 2 1<br>B P  = 1 / 2 1 / 3 0 0 A B C D E<br>� 0 1 / 3 0 0 � 1 0 . 03 0 . 05 0 . 05 0 . 09 0 . 03<br>0 0 0 1 / 4 0 2 0 . 04 0 . 07 0 . 07 0 . 15 0 . 04<br>2 3 D  0 0 1 / 2 1 / 4 0  3 0 . 03 0 . 05 0 . 05 0 . 09 0 . 03<br>Q  = 0 1 / 2 0 1 / 4 0 4 0 . 02 0 . 03 0 . 03 0 . 05 0 . 02<br>1 1 / 2 1 / 2 0 1<br>4 A E<br> 0 0 0 1 / 4 0 <br>(1) Two graphs (b) Their stochastic matrices (c) The IsoRank solution<br><!-- End of picture text -->

Fig. 4.1. _An illustration of the IsoRank problem. The solution, written here as a matrix, gives the similarity between pairs of nodes of the graph. For instance, node_ 2 _is most similar to node D. Removing this match, then nodes_ 1 _and_ 3 _are indistinguishable from B and C. Removing these leaves node_ 4 _equally similar to A and E. In this example we solved_ ( **I** _− α_ **Q** _⊗_ **P** ) **x** = (1 _− α_ ) **e** _/_ 20 _with α_ = 0 _._ 85 _._ 

between their functional MRI time-series is high. Edges with weak correlation are deleted and the remainder are retained with either binary weights or the correlation weights. The resulting graph is also undirected, and they use PageRank, combined with community detection and known brain regions, in order to understand changes in brain structure across a population of 1000 individuals that correlate with age. 

Connectome networks are widely hypothesized to be hierarchically organized. Given a directed network that should express a hierarchical structure, how can we recover the order of the nodes that minimizes the discrepancy with a hierarchical hypothesis? Crofts and Higham [2011] consider PageRank for this application on networks of neural connections from C. Elegans. They find that this gives poor results compared with other network metrics such as the Katz score [Katz, 1953], and communicability [Estrada et al., 2008]. In their discussion, the authors note that this result may have been a mismatch of models, and conjecture that the flow of influence in PageRank was incorrect. Literature involving Reverse PageRank (Section 3.2) strengthens this conjecture. Let us reiterate that although PageRank models are easy to apply, they must be employed with some care in order to get the best results. 

**4.4. PageRank in complex engineered systems: MonitorRank.** The applications of PageRank to networks in chemistry, biology, and neuroscience are part of the process of investigating and analyzing something we do not fully understand. PageRank methods are also used to study systems that we explicitly engineered. As these engineered systems grow, they become increasingly complex, with networks and submodules interacting in unpredictable, nonlinear ways. Network analysis methods like PageRank, then, help reveal these details. We’ll see two examples: software systems and city systems. 

_MonitorRank._ Diagnosing root causes of issues in a modern distributed system is painstaking work. It involves repeatedly searching through error logs and tracing debugging information. MonitorRank [Kim et al., 2013] is a system to provide guidance to a systems administrator or developer as they perform these activities. It returns a ranked list of systems based on the likelihood that they contributed to, or participated in, an anomalous situation. Consider the systems underlying the LinkedIn website: each service provides one or more APIs that allow other services to utilize its resources. For instance, the web-page generator uses the database and photo store. The photo store in turn uses the database, and so on. Each combination of a service and a programming interface becomes a node in the MonitorRank graph. Edges are directed and indicate the direction of function calls – e.g. web-page to photo store. Given that an anomaly was detected in a system, MonitorRank solves a personalized PageRank 

problem on a weighted, augmented version of the call graph, where the weights and augmentation depend on the anomaly detected. (The construction is interesting, albeit tangential, and we refer readers to that paper for the details.) The localized PageRank scores help determine the anomaly. The graphs involved are fairly small: a few hundred to a few thousand nodes. 

_PageRank of the Linux kernel._ The Linux kernel is the foundation for an open source operating system. It has evolved over the past 20 years with contributions from nearly 2000 individuals in an effort with an estimated value of $3 billion. As of July 2013, the Linux kernel comprised 15.8 million lines of code containing around 300,000 functions. The kernel call graph is a network that represents dependencies between functions and both PageRank and reverse PageRank, as centrality scores, produce an ordering of the most important functions in Linux [Chepelianskii, 2010]. The graphs were directed with a few million edges. Teleportation was typical: _α_ = 0 _._ 85 with a global, uniform **v** = **e** _/n_ . They find that utility functions such as `printk` , which prints messages from the kernel, and `memset` , a routine that initializes a region of memory, have the highest PageRank, whereas routines that initialize the system such as `start` ~~`k`~~ `ernel` have the highest reverse PageRank. Chepelianskii [2010] further uses the distribution of PageRank and reverse PageRank scores to characterize the properties of a software system. (This same idea is later used for Wikipedia too, Zhirov et al. 2010, Section 4.12.) 

_Roads and Urban Spaces._ Another surprising use of PageRank is with road and urban space networks. PageRank helps to predict both traffic flow and human movement in these systems. The natural road construction employed is an interesting graph. A natural road is more or less what it means: it’s a continuous path, built from road segments by joining adjacent segments together if the angle is sufficiently small and there isn’t a better alternative. (For help visualizing this idea, consider traffic directions that state: “Continue straight from High street onto Main street.” This would mean that there is one natural road joining High street and Main street.) Using PageRank with _α_ = 0 _._ 95, Jiang et al. [2008] finds that PageRank is the best network measure in terms of predicting traffic on the individual roads. These graphs have around 15,000 nodes and around 50,000 edges. Another group used PageRank to study Markov chain models based on the line-graph of roads [Schlote et al., 2012]. That is, given a graph of intersections (nodes) and roads (edges), the line graph, or dual graph, changes the role of roads to the nodes and intersections to the edges. In this context, PageRank’s teleportation mirrors the behavior of starting or ending a journey on each street. This produces a different value of _α_ for each node that reflects the tendency of individuals to park, or end their journey, on each street. Note that this is slightly different setup where each node has a separate teleportation parameter _α_ , rather than a different entry in the teleportation vector. Assuming that each street has some probability of a journey ending there, then this system is equivalent to a more general PageRank construction (Section 5.5). These Markov chains are used to study road planning and optimal routing in light of new constraints imposed by electric vehicles. 

An urban space is the largest space of a city observable from a single vantage point. For instance, the Mission district of San Francisco is too large, but the area surrounding Dolores Park is sufficiently small to be appreciated as a whole. For the study by Jiang [2009], an urban space is best considered as a city neighborhood or block. The urban space network connects adjacent spaces, or blocks, if they are physically adjacent. The networks of urban spaces in London, for instance, have up to 20,000 

nodes and 100,000 links. In these networks, weighted PageRank (Section 3.4) best predicts human mobility in a case study of movement within London. It outperforms PageRank, and in fact, they find that weighted PageRank with _α_ = 1 accounts for up to 60% of the observed movement. Both using weighted PageRank and _α_ = 1 make sense for these problems – individuals and businesses are likely to co-locate places with high connectivity, and individuals cannot teleport over the short time-frames used for the human mobility measurements. Based on the evidence here, we would hypothesize that using _α <_ 1 would better generalize over longer time-spans. 

**4.5. PageRank in mathematical systems.** Graphs and networks arise in mathematics to abstract the properties of systems of equations and processes to relationships between simple sets. We present one example of what PageRank reveals about a dynamical system by abstracting the phase-space to a discrete set of points and modeling transitions among them. Curiously, PageRank and its localization properties has not yet been used to study properties of Cayley graphs from large, finite groups, although closely related structures have been examined [Frahm et al., 2012]. 

_PageRank of symbolic images and Ulam networks._ Let _f_ be a discrete-time dynamical system on a compact state space _M_ . For instance, _M_ will be the subset of R<sup>2</sup> formed by [0 _,_ 2 _π_ ] _×_ [0 _,_ 2 _π_ ] for our example below. Consider a covering of _M_ by cells _C_ . In our forthcoming example, this covering will just be a set of non-overlapping cells that form a regular, discrete partition into cells of size 2 _π/N ×_ 2 _π/N_ . The symbolic image [Osipenko, 2007] of _f_ with respect to _C_ is a graph where the vertices are the cells and _Ci ∈ C_ links to _Cj ∈ C_ if _x ∈ Ci_ and _f_ ( _x_ ) _∈ Cj_ . The Ulam network is a weighted approximation to this graph that is constructed by simulating _s_ starting points within cell _Ci_ and forming weighted links to their destinations _Cj_ [Shepelyansky and Zhirov, 2010]. The example studied by those authors, and the example we will consider here, is the Chirikov typical map. 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0014-05.png]

<!-- Start of picture text -->
yt +1 =  ηyt  +  k  sin( xt  +  θt )<br>xt +1 =  xt  +  yt +1 .<br><!-- End of picture text -->

It models a kicked oscillator. We generate _T_ random phases _θt_ and look at the map: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0014-07.png]

<!-- Start of picture text -->
f ( x, y ) = ( xT  +1 , yT  +1) mod 2 π where x 1 =  x, y 1 =  y.<br><!-- End of picture text -->

That is, we iterate the map for _T_ steps for each of the _T_ random phase shifts _θ_ 1 _, . . . , θT_ . Applying the construction above with _s_ = 1000 random samples from each cell yields a directed weighted graph _G_ with _N_<sup>2</sup> nodes and at most _N_<sup>2</sup> _s_ edges. PageRank on this graph, with uniform teleportation, yields beautiful pictures of the transient behaviors of this chaotic dynamical system; these are easy to highlight with modest teleportation parameters such as _α_ = 0 _._ 85 because this regime inhibits the dynamical system from converging to its stable attractors. This application is particularly useful for modeling the effects of different PageRank constructions as we illustrate in Figure 4.2. For that figure, the graph has 262 _,_ 144 nodes and 4 _,_ 106 _,_ 079 edges, _η_ = 0 _._ 99 _, k_ = 0 _._ 22 _, T_ = 10. 

**4.6. PageRank in sports.** Stochastic matrices and eigenvector ranking methods are nothing new in the realm of sports ranking [Keener, 1993; Callaghan et al., 2007; Langville and Meyer, 2012]. One of the natural network constructions for sports is the winner network. Each team is a node in the network, and node _i_ points to node _j_ if _j_ won in the match between _i_ and _j_ . These networks are often weighted by the score by which team _j_ beat team _i_ . Govan et al. [2008] used the centrality sense of PageRank with uniform teleportation and _α_ = 0 _._ 85 to rank football teams with these 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0015-02.png]

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0015-03.png]

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0015-04.png]

Fig. 4.2. _PageRank vectors of the symbolic image, or Ulam network, of the Chirikov typical map with α_ = 0 _._ 9 _and uniform teleportation. From left to right, we show the standard PageRank vector, the weighted PageRank vector using the unweighted cell in-degree count as the weighting term, and the reverse PageRank vector. Each node in the graph is a point_ ( _x, y_ ) _, and it links to all other points_ ( _x, y_ ) _reachable via the map f (see the text). The graph is weighted by the likelihood of the transition. PageRank, itself, highlights both the attractors (the bright regions), and the contours of the transient manifold that leads to the attractor. The weighted vector looks almost identical, but it exhibits an interesting stippling effect. The reverse PageRank highlights regions of the phase-space that are exited quickly, and thus, these regions are dark or black in the PageRank vector. The solution vectors were scaled by the cube-root for visualization purposes. These figures are incredibly beautiful and show important transient regions of these dynamical systems._ 

winner networks. The intuitive idea underlying these rankings is that of a random fan that follows a team until another team beats them, at which point they pick up the new team, and periodically restarts with an arbitrary team. In the Govan et al. [2008] construction, they corrected dangling nodes using a strongly preferential modification, although, we note that a sink preferential modification may have been more appropriate given the intuitive idea of a random fan. Radicchi [2011] used PageRank on a network of tennis players with the same construction. Again, this was a weighted network. PageRank with _α_ = 0 _._ 85 and uniform teleportation on the tennis network placed Jimmy Conors in the best player position. 

**4.7. PageRank in literature: BookRank.** PageRank methods help with three problems in literature. What are the most important books? Which story paths in hypertextual literature are most likely? And what should I read next? 

For the first question, Jockers [2012] defines a complicated distance metric between books using topic modeling ideas from latent Dirichlet allocation [Blei et al., 2003]. Using PageRank as a centrality measure on this graph, in concert with other graph analytic tools, allows Jockers to argue that Jane Austin and Walter Scott are the most original authors of the 19th century. 

Hypertextual literature contains multiple possible story paths for a single novel. Among American children of similar age to me, the most familiar would be the _Choose your own adventure_ series. Each of these books consists of a set of storylets; at the conclusion of a storylet, the story either ends, or presents a set of possibilities for the next story. Kontopoulou et al. [2012] argue that the random surfer model for PageRank maps perfectly to how users read these books. Thus, they look for the most probable storylets in a book. For this problem, the graphs are directed and acyclic, the stochastic matrix is normalized by outdegree, and we have a standard PageRank problem. They are careful to model a weakly preferential PageRank system that deterministically transitions from a terminal (or dangling) storylet back to the start of 

the book. Teleporting is uniform in their experiments. They find that both PageRank and a ranking system they derive give useful information about the properties of these stories. 

_Books & tags: BookRank._ Traditional library catalogs use a carefully curated set of index terms to indicate the contents of books. These enabled content-based search prior to the existence of fast full-text search engines. Social cataloging sites such as LibraryThing and Shelfari allow their users to curate their own set of index terms for books that they read, and easily share this information among the user sites. The data on these websites consists of _books_ and _tags_ that indicate the topics of books. BookRank, which is localized PageRank on the bipartite book-tag graph [Meng, 2009], produces eerily accurate suggestions for what to read next. For instance, if we use teleportation to localize on Golub and van Loan’s text “Matrix Computations”, Boyd and Vandenberghe’s “Convex Optimization”, and Hastie, Tibshirani, and Friedman’s “Elements of Statistical Learning”, then the top suggestion is a book on Combinatorial Optimization by Papadimitriou and Steiglitz. A similar idea underlies the general FolkRank system [Hotho et al., 2006] that we’ll see shortly (Section 4.9). 

**4.8. PageRank in bibliometrics: TimedPageRank, CiteRank, AuthorRank.** The field of bibliometrics is another big producer and consumer of network ranking methods, starting with seminal work by Garfield on aggregating data into a citation network between journals [Garfield, 1955; Garfield and Sher, 1963] and proceeding through Pinski and Narin [1976], who defined a close analogue of PageRank. In almost all of these usages, PageRank is used as a centrality measure to reveal the most important journals, papers, and authors. 

_Citations among journals._ The citation network Garfield originally collected and analyzed is the journal-journal citation network. It is a weighted network where each node is a journal and each edge is the number of citations between articles of the journals. ISI’s impact factor is a more refined analysis of these citation patterns. Bollen et al. [2006] takes ISI’s methods a step further and finds that a combination of the impact factor with the PageRank value in the journal citation produces a ranked list of journals that better correlates with experts’ judgements. PageRank is used as a centrality measure here with uniform teleportation and weights that correspond to the weighted citation network. The graph had around 6000 journals. The Eigenfactor system [West et al., 2010] uses a PageRank vector on the journal co-citation network with uniform teleportation and _α_ = 0 _._ 85 to measure the influence of a journals. It also shows these rankings on easy-to-browse website. 

_Citations among papers: TimedPageRank, CiteRank._ Moving beyond individual journals, we can also study the citation network among individual papers using PageRank. In a paper citation network, each node is an individual article and the edges are directed based on the citation. Modern bibliographic and citation databases such as arXiv and DBLP make these networks easy to construct. They tend to have hundreds of thousands of nodes and a few million edges. TimedPageRank is an idea to weight the edges of the stochastic matrix in PageRank such that more recent citations are more important. Formally, it is the solution of 

( **I** _− α_ **A**<sup>_T_</sup> **D**<sup>_−_1</sup> **W** ) **x** = (1 _− α_ ) **e** 

where **W** is a diagonal matrix with weights between 0 and 1 that reflects the age of the paper (1 is recent and 0 is old). The matrix **A**<sup>_T_</sup> **D**<sup>_−_1</sup> **W** is column sub-stochastic and so this is a pseudo-PageRank problem. CiteRank is a subsequent idea that uses the teleportation in PageRank to increase the rank of recent articles [Walker et al., 

2007]. Thus, _vi_ is smaller if paper _i_ is older and _vi_ is larger if paper _i_ is more recent. The goal of both methods is to produce temporally relevant orderings that remove the bias of older articles to acquire citations. 

While the previous two papers focused on how to make article importance more accurate, Chen et al. [2007] attempts to use PageRank in concert with the number of citations to find _hidden gems_ . One notable contribution is the study of _α_ in citation analysis: based on a heuristic argument about how we build references for an article, they recommend _α_ = 0 _._ 5. Moreover, they find papers with higher PageRank scores than would be expected given their citation count. These are the hidden gems of the literature. Ma et al. [2008] uses the same idea in a larger study and find a similar effect. 

_Citations among authors: AuthorRank._ Another type of bibliographic network is the co-authorship graph. For each paper, insert edges among all co-authors. Thus, each paper becomes a clique in the co-authorship network. The weights on each edge are either uniform (and set to 1), based on the number of papers co-authored, or based on another weighting construction defined in that paper. All of these constructions produce an undirected network. PageRank on this network gives a practical ranking of the most important authors [Liu et al., 2005]. The teleportation is uniform with _α_ = 0 _._ 85, or can be focused on a subset of authors to generate an area-specific ranking. Their data have a few thousand authors. These graphs are constructions based on an underlying bipartite matrix **B** that relates authors and papers. More specifically, the weighted co-authorship network is the matrix **BB**<sup>_T_</sup> . Many such constructions can be related back to the matrix � **B** 0<sup>_T_</sup> **B** 0 � [Dhillon, 2001]. We are not aware of any analysis that makes a relationship between PageRank in the bipartite graph � **B** 0<sup>_T_</sup> **B** 0 � and the weighted matrix **BB**<sup>_T_</sup> . 

_Author, paper, citation networks._ Citation analysis and co-authorship analysis can, of course, be combined, and that is exactly what Fiala et al. [2008] and Jezek et al. [2008] do. Whereas Liu et al. [2005] study the co-authorship network, here, they study a particular construction that joins the bipartite author-paper network to the citation network to produce an author-citation network. This is a network where author _i_ links to author _j_ if _i_ has a paper that cites _j_ where _j_ is not a co-author on that particular paper. Using _α_ = 0 _._ 9 and uniform teleportation produces another helpful list of the most important authors. In the notation of the previous paragraph, a related construction is the network with adjacency matrix 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0017-06.png]

<!-- Start of picture text -->
B<br>A  = B T C ,<br>� 0 �<br><!-- End of picture text -->

where **B** is the bipartite author-paper matrix and **C** is the citation matrix among papers. PageRank on these networks takes into account both the co-authorship and directed citation information, and it rewards authors that have many, highly cited papers. The graphs studied have a few hundred thousand authors and author-author citations. 

**4.9. PageRank in databases and knowledge information systems: PopRank, FactRank, ObjectRank, FolkRank.** Knowledge information systems store codified forms of information, typically as a relational database. For instance, a knowledge system about movies consists of relationships between actors, characters, movies, directors, and so own. Contemporary information systems also often contain large bodies of user-generated content through tags, ratings, and such. Ratings are a sufficiently special case that we review them in a forthcoming section (Section 4.10), 

# 18 

but we will study PageRank and tags here. PageRank serves important roles as both a centrality measure and localized measure in networks derived from a knowledge system. We’ll also present slightly more detail on four interesting applications. 

_Centrality scores: PopRank, FactRank._ PageRank’s role as a centrality measure in a knowledge information system is akin to its role on the web as an importance measure. For instance, the authors of PopRank [Nie et al., 2005] consider searching through large databases of objects – think of academic papers – that have their own internal set of relationships within the knowledge system – think of co-author relationships. But these papers are also linked to by websites. PopRank uses web-importance as a teleportation vector for a PageRank vector defined on the set of object relationships. The result is a measure of object popularity biased by its web popularity. One of the challenges in using such a system is that collecting good databases of relational information is hard. FactRank helps with this process [Jain and Pantel, 2010]. It is a measure designed to evaluate the importance and accuracy of a fact network. A fact is just a sentence that connects two objects, such as “David-Gleich _wrote_ the-paper PageRank-Beyond-The-Web.” These sentences come from textual analysis of large web crawls. In a fact network, facts are connected if they involve the same set of objects. Variations on PageRank with uniform teleportation provide lists of important facts. The authors of FactRank found that weighting relationships between facts and using PageRank scores of this weighted network gave higher performance than both a baseline and standard PageRank method in the task of finding correct facts. The fact networks are undirected and have a few million nodes. 

_Localized scores: Random-walk with restart, Semi-Supervised Learning._ Prediction tasks akin to the bioinformatics usages of PageRank are standard within knowledge information systems: networks contain noisy relationships, and the task is inferring, or predicting, missing data based on these relationships. Zhou et al. [2003] used a localized PageRank computation to infer the identity of handwritten digits from only a few examples. These problems were called _semi-supervised learning on graphs_ because they model the case of finding a vector over vertices (or learning a function) based on a few values of the function (supervised). It differs from the standard supervised learning problem because the graph setup implies that only predictions on the vertices are required, instead of the general prediction problem with arbitrary future inputs. In the particular study, the graph among these images is based on a radial basis function construction. For this task _α_ = 0 _._ 99 in the pseudo-PageRank system ( **I** _− α_ **P** ) **Y**<sup>**˜**</sup> = **S** , where **S** is a binary matrix indicating _known samples Sij_ = 1 if image _i_ is known to be digit _j_ . The largest value in each row of **Y** = **D Y**<sup>**˜**</sup> gives the predicted digit for any unknown image. While these graphs were undirected, later work [Zhou et al., 2005] showed how to use PageRank with global teleportation, in concert with symmetric Laplacian structure defined on a directed graph [Chung, 2005], to enable the same methodology on a general directed graph. 

Pan et al. [2004] define a random walk with restart, which is exactly a personalized PageRank system, to infer captions for a database of images. Given a set of images labeled by captions, define a graph where each image is connected to its regions, each region is connected to other regions via a similarity function, and each image is connected to the terms in its caption. A query image is a distribution over regions, and we find terms by solving a PageRank problem with this as the teleportation vector. These graphs are weighted, undirected graphs. Curiously, the authors chose _α_ based on experimentation and found that _α_ = 0 _._ 1 or _α_ = 0 _._ 2 works best. They attribute the difference to the incredibly small diameter of their network. Subsequent work in the 

same vein showed some of the relationships with the normalized Laplacian matrix of a graph [Tong et al., 2006] and returned to a larger value of _α_ around 0 _._ 9. 

_Application 1 – Database queries: ObjectRank._ ObjectRank is an interesting type of database query [Balmin et al., 2004]. A typical query to a database will retrieve all of the rows of a specified set of tables matching a precise criteria, such as, “find all students with a GPA of 3.5 that were born in Minnesota.” These tables often have internal relationships – the database schema – that would help determine which are the most important returned results. In the ObjectRank model, a user queries the database with a textual term. The authors describe a means to turn the database objects and schema into a sub-stochastic transition matrix and define ObjectRank as the query-dependent solution of the PageRank linear system where the teleportation vector reflects textual matches. They suggest a great deal of flexibility with defining the weights of this matrix. For instance, there may be no natural direction for many of these links and the authors suggest differently weighting forward edges and backward edges – their intuition is that a paper cited by many important papers is itself important, but that citing important paper papers does not transfer any importance. They use _α_ = 0 _._ 85 and the graphs have a few million edges. 

_Application 2 – Folksonomy search: FolkRank._ A more specific situation is folksonomy search. A folksonomy is a collection of objects, users, and tags. Each entry is a triplet of these three items. A user such as myself may have tagged a picture on the flickr network with the term “sunset” if it contained a sunset, thus creating the triplet (picture,user,“sunset”). FolkRank scores [Hotho et al., 2006] are designed to measure the importance of an object, tag, or user with respect to a small set of objects, tags, or users that define a topic. (This idea is akin to topic-sensitive PageRank, Haveliwala 2002.) These scores then help reveal important objects _related_ to a given search, as well as the tags that relate them. The scores are based on localized PageRank scores from an undirected, tripartite weighted network. There is a wrinkle, however. The FolkRank scores are taken as the _difference_ between a PageRank vector computed with _α_ = 1 and _α_ = 1 _/_ 2. The graph is undirected, so the solution with _α_ = 1 is just the weighted degree distribution. Thus, FolkRank downweights items that are important for _everyone_ . 

_Application 3 – Semantic relatedness._ The Open Directory Project, or odp, is a hierarchical, categorical index of web-pages that organizes them into related groups. Bar-Yossef and Mashiach [2008] suggests a way of defining the relatedness of two categories on odp using their localized PageRank scores. The goal is to generalize the idea of the least-common ancestor to random walks to give a different sense of the distance between categories. To do so, create a graph from the directed hierarchy in the odp. Let **x** be the reverse PageRank vector that teleports back to a single category, and let **y** be the reverse PageRank vector that teleports back to another (single) category. Then the relatedness of these categories is the cosine of the angle between **x** and **y** . Let **x** be the localized PageRank vector (Note the use of reverse PageRank here so that edges go from child to parent.) They show evidence that this is a useful measure of relationship in ODP. 

_Application 4 – Logic programming._ A fundamental challenge with scaling logic programming systems like Prolog is that there is an exponential explosion of potential combinations and rules to evaluate and, unless the system is extremely well-designed, these cannot be pruned away. This limits applications to almost trivial problems. Internally, Prolog-type systems resolve, or prove, logical statements using a search procedure over an implicitly defined graph that may be infinite. At each node of the 

graph, the proof system generates all potential neighbors of the node by applying a rule set given by the logic system. Thus, given one node in the graph, the search procedure eventually visits all nodes. Localized PageRank provides a natural way to restrict the search space to only “short” and “likely” proofs [Wang et al., 2013]. Formally, they use PageRank’s random teleportation to control the expansion of the search procedure. However, there is an intuitive explanation for the random restarts in such a problem: periodically we all abandon our current line of attack in a proof and start out fresh. Their system with localized PageRank allows them to realize this behavior in a rigorous way. 

**4.10. PageRank in recommender systems: ItemRank.** A recommender system attempts to predict what its users will do based on their past behavior. Netflix and Amazon have some of the most famous recommendation systems that predict movies and products, respectively, their users will enjoy. Localized PageRank helps to score potential predictions in many research studies on recommender systems. 

_Query reformulation._ A key component of modern web-search systems is predicting future queries. Boldi et al. [2008] run localized PageRank on a query reformulationgraph that describes how users rewrite queries with _α_ = 0 _._ 85. Two queries, _q_ 1 and _q_ 2, are connected in this graph if a user searched for _q_ 1 before _q_ 2 within a close time-frame and both _q_ 1 and _q_ 2 have some non-trivial textual relationships. This graph is directed and weighted. The teleportation vector is localized on the current query, or a small set of previously used terms. PageRank has since had great success for many tasks related to query suggestion and often performs among the best methods evaluated [Song et al., 2012]. 

_Item recommendation: ItemRank._ Both Netflix and Amazon’s recommender systems are called _item recommendation_ problems. Users rate items – typically with a 5-star scale – and we wish to recommend items that a user will rate highly. The ratings matrix is an items-by-users matrix where _Rij_ is the numeric rating given to item _i_ by user _j_ . These ratings form a bipartite network between the two groups and we collapse this to a graph over items as follows. Let _G_ be a weighted graph where the weights on an edge ( _i, j_ ) are the number of users that rated both items _i_ and _j_ . (These weights are equivalent to the number of paths of length 2 between each pair of items in terms of the bipartite graph.) Let **P** be the standard weighted random walk construction on _G_ . Then the ItemRank scores [Gori and Pucci, 2007] are the solutions of: 

# ( **I** _− α_ **P** ) **S** = (1 _− α_ ) **RD**<sup>_−_</sup> **R**<sup>1</sup> 

where **DR** are column sums of the rating matrix. Each column of **S** is a set of recommendations for user _j_ , and _Sij_ is a proxy for the interest of user _j_ in item _i_ . Note that any construction of the transition matrix **P** based on correlations between items based on user ratings would work in this application as well. 

_Link prediction._ Given the current state of a network, link prediction tries to predict which edges will come into existence in the future. Liben-Nowell and Kleinberg [2006] evaluated the localized PageRank score of an unknown edge in terms of its predictive power. These PageRank values were entries in the matrix ( **I** _− α_ **P** )<sup>_−_1</sup> for edges that currently do not exist in the graph. PageRank with _α_ between 0.5 and 0.99 was not one of their best predictors, but the Katz matrix ( **I** _−α_ **A** )<sup>_−_1</sup> was one of the best with _α_ = 0 _._ 0005. Note that Katz’s matrix is, implicitly, a pseudo-PageRank problem if _α < d_ max1<sup>where</sup><sup>_d_maxisthelargestdegreeinthegraph.Theco-authorshipgraphs</sup> tested seem to have had degrees less than 2000, making this hidden pseudo-PageRank 

problem one of the best predictors of future co-authorship. More recent work using PageRank for predicting links on the Facebook social network includes a training phase to estimate weights of the matrix **P** to achieve higher prediction [Backstrom and Leskovec, 2011]. Localized PageRank is believed to be part of Twitter’s follower suggestion scheme too [Bahmani et al., 2010]. 

**4.11. PageRank in social networks: BuddyRank, TwitterRank.** PageRank serves three purposes in a social network, where the nodes are people and the edges are some type of social relationship. First, as we discussed in the previous section, it can help solve link prediction problems to find individuals that will become friends soon. Second, it serves a classic role in evaluating the centrality of the people involved to estimate their social status and power. Third, it helps evaluate the potential influence of a node on the opinions of the network. 

_Centrality: BuddyRank._ Centrality methods have a long history in social networks – see Katz [1953] and Vigna [2009] for a good discussion. The following claim is difficult to verify, but we suspect that the first use of PageRank in a large-scale social network was the BuddyRank measure employed by BuddyZoo in 2003.<sup>1</sup> BuddyZoo collected contact lists from users of the AOL Instant Messenger service and assembled them into one of the first large-scale social networks studied via graph theoretic methods. Since then, PageRank has been used to rank individuals in the Twitter network by their importance [Java, 2007] and to help characterize properties of the Twitter social network by the PageRank values of their users [Kwak et al., 2010]. These are standard applications of PageRank with global teleportation and _α ≈_ 0 _._ 85. 

_Influence._ Finding influential individuals is one of the important questions in social network analysis. This amounts to finding nodes that can spread their influence widely. More formalizations of this question result in NP-hard optimization problems [Kempe et al., 2003] and thus, heuristics and approximation algorithms abound [Kempe et al., 2003, 2005]. Using Reverse PageRank with global teleportation as a heuristic outperforms out-degree for this task, as shown by Java et al. [2006] for web-blog influence and Bar-Yossef and Mashiach [2008] for the social network LiveJournal. Reverse PageRank, instead of traditional PageRank, is the correct model to understand the _origins_ of influence – the distinction is much like the treatment of hubs and authorities in other ranking models on networks [Kleinberg, 1999; Blondel et al., 2004]. These ideas also extend to finding topical authorities in social networks by using the teleportation vector and topic-specific transition probabilities to localize the PageRank vector in TwitterRank [Weng et al., 2010]. 

**4.12. PageRank in the web, redux: HostRank, DirRank, TrustRank, BadRank, VisualRank.** At the conclusion of our survey of applications, we return to uses of PageRank on the web itself. Before we begin, let us address the elephant in the room, so to speak. Does Google still use PageRank? Google reportedly uses a basket of ranking metrics to determine the final order that results are returned. These evolve continuously and vary depending on where and when you are searching. It is unclear to what extent PageRank, or more generally, link analysis measures play a role in Google’s search ordering, and this is a closely guarded secret unlikely to be known outside of an inner-circle at Google. One the one hand, in perhaps the only large-scale published study on PageRank’s effectiveness in a search engine, Najork et al. [2007] found that it underperformed in-degree. On the other hand, PageRank is still widely believed to still play some role based on statements from Google. For instance, 

> 1 `http://web.archive.org/web/20050724231459/http://buddyzoo.com/` 

Matt Cutts, a Google engineer, wrote about how Google uses PageRank to determine crawling behavior [Cutts, 2006], and later wrote about how Google moved to a full substochastic matrix in terms of their PageRank vector [Cutts, 2009]. The latter case was designed to handle a new class of link on the web called `rel=nofollow` . This was an optional HTML parameter that would tell a crawler that the following link is not useful for relevance judgements. All the major web companies created this parameter to combat links created in the comment sections of extremely high quality pages such as the Washington Post. These links are created by users of the Washington Post, not the staff themselves, and shouldn’t constitute an endorsement on a page. Cutts described how Google’s new PageRank equation would count these `rel=nofollow` links in the _degree_ of a node when it was computing a stochastic normalization, but would remove the links when computing relevance. For instance, if my page had three true links and two `rel=nofollow` links, then my true links would have probabilities 1 _/_ 5 instead of 1 _/_ 3, and the sum of my outgoing probability would be 3 _/_ 5 instead of 1. Thus, Google’s PageRank computation is a pseudo-PageRank problem now. 

Outside of Google’s usage, PageRank is also used to evaluate the web at coarser levels of granularity through HostRank and DirRank. Reverse PageRank provides a good measure of a page’s similarity to a hub, according to both Fogaras [2003] and Bar-Yossef and Mashiach [2008]. PageRank and reverse PageRank also provide information on the “spaminess” of particular pages through metrics such as TrustRank and BadRank. PageRank-based information also helped to identify spam directly in a study by Becchetti et al. [2008]. Finally, PageRank helps identify canonical images to place on a web-search result (VisualRank). 

_Coarse PageRank: HostRank, DirRank._ Arasu et al. [2002] was an important early paper that defined HostRank, where the web is aggregated at the level of hostnames. In this case, all links to and from a hostname, such as `www.cs.purdue.edu` , become equivalent. This particular construction models a random surfer that, when visiting a page, makes a censored, or silent, transition within all pages on the same host, and then follows a random link. The HostRank scores are the sums of these modified PageRank scores on the pages within each host [Gleich and Polito, 2007]. Later work included BlockRank [Kamvar et al., 2003], which used HostRank to initialize PageRank, and DirRank [Eiron et al., 2004], which forms an aggregation at the level of _directories_ of websites. 

_Trust, Reputation, & Spam: TrustRank, BadRank._ PageRank typically provides authority scores to estimate the importance of a page on the web. As the commercial value of websites grew, it became highly profitable to create _spam_ sites that contain no new information content but attempt to capture Google search results by appearing to contain information. BadRank [Sobek, 2003] and TrustRank [Gy¨ongyi et al., 2004] emerged as new, link analysis tools to combat the problem. Essentially, these ideas solve localized, reverse PageRank problems. The results are either used directly, or as a “safe teleportation” vector for PageRank, as in TrustRank, or in concert with other techniques, as likely done in BadRank. Kolda and Procopio [2009] generalizes these models and includes the idea of adding self-links to fix the dangling nodes, like in sink preferential PageRank, but they add them everywhere, not just at dangling nodes. For spam-link applications, this way of handling dangling nodes is superior – in a modeling sense – to the alternatives. 

_Wikipedia._ Wikipedia is often used as a subset of the web for studying ranking. It is easy to download the data for the entire website, which makes building the web-graph convenient. (A crawl from a few years ago is in the sparse matrix repository, Davis and 

Hu 2010, as the matrix `Gleich/wikipedia-20070206` .) Current graphs of the English language pages have around 100,000,000 links and 10,000,000 articles. The nature of the pages on Wikipedia also makes it easy to evaluate results anecdotally. For instance, we would all raise an eyebrow and demand explanation if “Gene Golub” was the page with highest global PageRank in Wikipedia. On the other hand, this result might be expected if we solve a localized PageRank problem around the Wikipedia article for “numerical linear algebra.” Wissner-Gross [2006] used Wikipedia as a test set to build reading lists using a combination of localized and global PageRank scores. Later, Zhirov et al. [2010] computed a 2d ranking on Wikpedia by combining global PageRank and reverse PageRank. Finally, this 2d ranking showed that Frank Sinatra was one of the most important people [Eom et al., 2014]. 

_Image search: VisualRank._ PageRank also helps to identify “canonical” images to display as a visual summary of a larger set of images returned from an image search engine. In the VisualRank system, Jing and Baluja [2008] compute PageRank of an image similarity graph generated from an image search result. The graphs are small – around 1000 nodes – which reflects the standard textual query results, and they are also symmetric and weighted. They solve a global PageRank problem with uniform teleportation or high-result biased teleportation. The highest ranked images are canonical images of Mona Lisa amid a diverse collection of views. 

**5. PageRank generalizations.** Beyond the applications discussed so far, there is an extremely wide set of PageRank-like models that do not fit into the canonical definition and constructions from Section 3. These support a wide range of additional applications with mathematics that differs slightly, and some of them are formal mathematical generalizations of the PageRank vectors. For instance, in prior work, we studied PageRank with a random teleportation parameter [Constantine and Gleich, 2010]. The standard deviation of these vectors resulted in increased accuracy in detecting spam pages on the web. We now survey some of these formal generalizations. 

**5.1. Diffusions, damped sums,** **_&_ heat kernels.** Recall that the pseudoPageRank vector is the solution of (2.3), 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0023-06.png]

<!-- Start of picture text -->
( I  − α P ¯ ) y  =  f .<br><!-- End of picture text -->

Since all of the eigenvalues of **P**<sup>**¯**</sup> are bounded by 1 in magnitude, the solution **y** has an expansion in terms of the Neumann series: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0023-08.png]

<!-- Start of picture text -->
∞<br>y  = � α k  ¯ P k f .<br>k =0<br><!-- End of picture text -->

This expressions gives the pseudo-PageRank vector as a damped sum of powers of **P**<sup>**¯**</sup> where each power, **P**<sup>**¯**</sup> _k_ , has the geometrically decaying weight _αk_ . These are often called _damped diffusions_ because this equation models how the quantities in **f** probabilistically diffuse through the graph where the probability of a path of length _k_ is damped by _α_<sup>_k_</sup> . Many other sequences serve the same purpose as pointed out by a variety of authors. 

_Generalized damping._ Perhaps the most general setting for these ideas is the generalized damped PageRank vector: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0023-11.png]

<!-- Start of picture text -->
∞<br>z  = � γk P ¯ k f (5.1)<br>k =0<br><!-- End of picture text -->

where _γk_ is a non-negative _ℓ_ 1-sequence (that is,<sup>�</sup> _k_<sup>_γk< ∞_and</sup><sup>_γk≥_0).Thisreduces</sup> to PageRank if _γk_ = _α_<sup>_k_</sup> . Huberman et al. [1998] suggested using such a construction where _γk_ arises from real-world path following behaviors on the web, which they found to resemble inverse Gaussian functions. Later results from Baeza-Yates et al. [2006] proposed essentially the same formula in (5.1). They suggested a variety of interesting functions _γk_ , including some with only a finite number of non-zero terms. These authors drew their motivation from the earlier work of TotalRank [Boldi, 2005], which suggested _γk_ = _k_ +11<sup>_−_</sup> _k_ +21<sup>inordertoevaluatetheTotalRankvector:</sup> 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0024-03.png]

<!-- Start of picture text -->
z  = ( I  − α P ¯ ) − 1 (1  − α ) v  dα.<br>�01<br><!-- End of picture text -->

This integrates over all possible values of _α_ . (As an aside, this integral is well defined because a unique limiting PageRank value exists at _α_ = 1, see Section 5.2. This sidesteps a technical issue with the singular matrix at _α_ = 1.) Our work with making the value of _α_ in PageRank a random variable is really a further generalization [Constantine and Gleich, 2010]. Let **x** ( _α_ ) be a parameterized form for the PageRank vector for a fixed graph and teleportation vector. Let _A_ be a random variable supported on [0 _,_ 1] with an infinite number of finite moments, that is, _E_ [ _A_<sup>_k_</sup> ] _< ∞_ for all _k_ . Intuitively, _A_ is the probability that a random user of the web follows a link. Our idea was to use the expected value of PageRank _E_ [ **x** ( _A_ )] to produce a ranking that reflected the distribution of path-following behaviors in the random surfers. We showed: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0024-05.png]

<!-- Start of picture text -->
∞<br>E [ x ( A )] = �( E [ A k ]  − E [ A k +1 ]) P k v .<br>k =0<br><!-- End of picture text -->

This results in a family of sequences of _γk_ that depend on the random variable _A_ . Recent work by Kollias et al. [2013] shows how to evaluate these generalized damped vectors as a polynomial combination of PageRank vectors in the sense of (2.2). 

_Heat kernels & matrix exponentials._ Another specific case of generalized damping arises from the matrix exponential, or heat kernel: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0024-08.png]

<!-- Start of picture text -->
∞ β k<br>z  =  e β  ¯P f = � k ! ¯P k f .<br>k =0<br><!-- End of picture text -->

Such functions arose in a wide variety of domains that would be tangential to review here [Estrada, 2000; Miller et al., 2001; Kondor and Lafferty, 2002; Farahat et al., 2006; Chung, 2007; Kunegis and Lommatzsch, 2009; Estrada and Higham, 2010]. In terms of a specific relationship with PageRank, Yang et al. [2007] noted that the pseudo-PageRank vector itself was a single-term approximation to these heat kernel diffusions. Consider 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0024-10.png]

<!-- Start of picture text -->
z  =  e β  ¯P f ⇔ e −β  ¯P z  =  f ⇔ ( I  − β P ¯  +  . . . ) z  =  f .<br><!-- End of picture text -->

If we truncate the heat kernel expansion after just the first two terms ( **I** _− β_ **P** ), then we arise at the pseudo-PageRank vector. (A similar result holds for the formal PageRank vector too.) 

**5.2. PageRank limits** **_&_ eigenvector centrality.** In the definition of PageRank used in this paper, we assume that _α <_ 1. PageRank, however, has a unique well-defined limit as _α →_ 1 [Serra-Capizzano, 2005; Boldi et al., 2005, 2009b]. This 

is easy to prove using the Jordan canonical form for the case of PageRank (2.2), but extensions to pseudo-PageRank are slightly more nuanced. As in the previous section, let **x** ( _α_ ) be the PageRank vector as a function of _α_ for a fixed stochastic **P** : ( **I** _− α_ **P** ) **x** ( _α_ ) = (1 _− α_ ) **v** . Let **XJX**<sup>_−_1</sup> be the Jordan canonical form of **P** . Because **P** is stochastic, it’s eigenvalues on the unit circle are all semi-simple [Meyer, 2000, page 696]. Thus: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0025-03.png]

<!-- Start of picture text -->
J  = D 1 ,<br>� I J 2 �<br><!-- End of picture text -->

where **D** 1 is a diagonal matrix of the eigenvalues on the unit circle and **J** 2 is a Jordan block for all eigenvalues with _|λ| <_ 1. We now substitute this into the PageRank equation: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0025-05.png]

<!-- Start of picture text -->
( I  − α P ) x ( α ) = (1  − α ) v  ⇔ ( I  − α J ) − 1 ˆx ( α ) = (1  − α ) ˆv .<br>X � − �� 1 x (� α ) X ���� − 1 v<br><!-- End of picture text -->

Using the structure of **J** decouples these equations: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0025-07.png]

<!-- Start of picture text -->
ˆv 0<br>I − α D 1 ˆx ( α )1 = (1  − α ) ˆv 1 .<br>�� I I � � I J 2 �� � ˆxˆx (( αα ))02 � � ˆv 2 �<br><!-- End of picture text -->

As _α →_ 1, both **ˆx** ( _α_ )1 and **ˆx** ( _α_ )2 go to 0 because these linear systems remain nonsingular. Also, note that **ˆx** ( _α_ )0 = **ˆv** 1 for all _α̸_ = 1, so this point is a removable singularity. Thus, **ˆx** can be uniquely defined at _α_ = 1, and hence, so can **x** . Vigna [2005] uses the structure of this limit to argue that taking _α →_ 1 in practical applications is not useful unless the underlying graph is strongly connected, and they propose a new PageRank construction to ensure this property. Subsequent work by Vigna [2009] does a nice job of showing how limiting cases of PageRank vectors converge to traditional eigenvector centrality measures from bibliometrics [Pinski and Narin, 1976] and social network analysis [Katz, 1953]. 

The pseudo-PageRank problem does not have nice limiting properties in our formulation. Let **y** ( _α_ ) be a parametric form for the solution of the pseudo-PageRank system ( **I** _− α_ **P**<sup>**¯**</sup> ) **y** = **f** . As _α →_ 1, then **y** _→∞_ , unless the non-zero support of **f** lies outside of a recurrent class, in which case **y** _→_ 0. Boldi et al. [2005] defines the PseudoRank system as: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0025-10.png]

<!-- Start of picture text -->
( I  − α P ¯ ) y  = (1  − α ) f<br><!-- End of picture text -->

instead. This system always has a non-infinite limit as _α →_ 1. It could, however, have zero as a limit if **P**<sup>**¯**</sup> has all eigenvalues less than 1. 

**5.3. Over-teleportation, negative teleportation,** **_&_ the Fiedler vector.** The next generalization of PageRank is to values of _α >_ 1. These arose in our prior work to understand the convergence of quadrature formulas for approximating the expected value of PageRank with random teleportation parameters [Constantine and Gleich, 2010]. Mahoney et al. [2012] subsequently showed an amazing relationship among (i) the Fiedler vector of a graph [Fiedler, 1973; Anderson and Morley, 1985; Pothen et al., 1990], (ii) a particular generalization of the PageRank vector, which we call MOV, and (iii) values of _α >_ 1. 

_The Fiedler vector._ In contrast to the remainder of this paper, the constructions and statements in this section are specific to connected, undirected graphs with symmetric adjacency matrices. The conductance of a set of vertices in a graph is defined as the number of edges leaving that set, divided by the sum of the degrees of the vertices within the set. Conductance and its relatives are often used as numeric quality scores for graph partitioning in parallel processing [Pothen et al., 1990] and for community detection in graphs [Schaeffer, 2007]. It is NP-hard to find the set of smallest conductance, but Fiedler’s vector reveals information about the presence of small conductance sets in a graph through the Cheeger inequality [Chung, 1992]. Let _G_ be a connected, undirected graph with symmetric adjacency matrix **A** and diagonal degree matrix **D** . The Fiedler vector is the generalized eigenvector of ( **D** _−_ **A** ) **q** = _λ∗_ **Dq** , with the smallest positive eigenvalue _λ∗ >_ 0. All of the generalized eigenvalues are non-negative, the smallest is 0, and the largest is bounded above by 1. Cheeger’s inequality bounds the relationship between _λ∗_ and the set of smallest conductance in the graph. 

_MOV._ The MOV vector is defined as the pseudo-inverse solution **r** in the consistent linear system of equations: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0026-04.png]

<!-- Start of picture text -->
[( D  − A )  − γ D ] r  =  ρ ( γ ) Ds , (5.2)<br><!-- End of picture text -->

where _γ < λ∗_ , **s** is a “seed” vector such that **s**<sup>_T_</sup> **De** = 0, and _ρ_ ( _γ_ ) is a scaling constant such that **r** has a fixed norm. When _γ_ = 0, this system is singular but consistent, and thus, we take the pseudo-inverse solution. Note that this is equivalent to the pseudo-PageRank problem: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0026-06.png]

<!-- Start of picture text -->
( I  − α P ) z  =  αρ ( γ ) ˆ f<br><!-- End of picture text -->

where _α_ = 1 _−_ <u>1</u> _γ_<sup>,</sup><sup>**z**=</sup><sup>**Dr**,and</sup><sup>**ˆf**=</sup><sup>**Ds**.Thepropertiesof</sup><sup>**s**inMOVimplythat</sup> **ˆf** _T_ **e** = 0, and thus, **ˆf** must have negative elements, which generalizes the standard pseudo-PageRank. 

In a small surprise, allowing **f** to take on negative values results in no additional modeling power in the case of symmetric **A** . To establish this result, we first observe that: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0026-09.png]

<!-- Start of picture text -->
( I  − α AD − 1 ) 1 −σα d  =  σ d .<br><!-- End of picture text -->

This preliminary fact shows that the pseudo-PageRank vector of an undirected graph with teleportation according to the degree vector **d** simply results in a rescaling. We can use this property to shift any **f** with negative values in a controlled manner: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0026-11.png]

<!-- Start of picture text -->
( I  − α P ) (� z  + ��1 −σα d � ) =  α � ˆ f +� f �  σ d � ,<br>y<br><!-- End of picture text -->

where _σ_ is chosen such that **f** _≥_ 0 element-wise. Solving these shifted pseudo-PageRank systems, then, effectively computes the solution **z** with a well-understood bias term _θ_ **d** . This is easy to remove afterwards: **z** = **y** _−_ 1 _−σα_<sup>**d**,atwhichpointwecannormalize</sup><sup>**z**</sup> to account for _ρ_ ( _γ_ ) if desired. 

_Values of α >_ 1 _._ While this generalization with negative entries in **f** gives no additional mathematical power, it does permit a seamless limit from PageRank vectors to the Fiedler vector. Let _α∗_ = 1 _−_ <u>1</u> _λ∗_<sup>_>_1.Theformalresultisthatthe</sup> limit lim _α→α∗ ρ_ (1 _α_ )<sup>**z**(</sup><sup>_α_)=</sup><sup>**q**,theFiedlervector.Notethatfortheconstructionof</sup> 

**P** = **AD**<sup>_−_1</sup> on an undirected, connected graph, we have that **P**<sup>_k_</sup> _→_ **e**<sup>_T_</sup> <u>1</u> **d**<sup>**de**</sup><sup>_T_as</sup> _k →∞_ . Thus, when _α_ = 1, the MOV solution **z** is equivalent to the solution of ( **I** _−_ ( **P** _−_ **e**<sup>_T_</sup> <u>1</u> **d**<sup>**de**</sup><sup>_T_))</sup><sup>**z**=</sup><sup>**f**becausetherighthandsideof</sup><sup>**f**isorthogonaltotheleft</sup> eigenvector **e**<sup>_T_</sup> . As all of the eigenvalues of ( **P** _−_ **e**<sup>_T_</sup> <u>1</u> **d**<sup>**de**</sup><sup>_T_)aredistinctfrom1,thisis</sup> a non-singular system. And this fact allows the limit construction to pass through _α_ = 1 seamlessly. If we additionally assume that **f**<sup>_T_</sup> **q** _̸_ = 0, then 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0027-03.png]

<!-- Start of picture text -->
1<br>lim<br>α→α∗ ρ ( α ) z ( α ) =  q ,<br><!-- End of picture text -->

and the limiting value of PageRank with over-teleportation is the Fiedler vector. The analysis in Mahoney et al. [2012], then, interpolates many of the arguments in Vigna [2009] beyond _α_ = 1 to yield important relationships between spectral graph theory and PageRank vectors. 

**5.4. Complex-valued teleportation parameters and a time-dependent generalization.** Again, let **x** ( _α_ ) be the PageRank vector (in the sense of (2.2)) as a function of _α_ for a fixed graph and teleportation vector. Mathematically, the PageRank vector is a rational function of _α_ . This simple insight produces a host of possibilities, one of which is evaluating the derivative of the PageRank vector [Boldi et al., 2005; Golub and Greif, 2006; Gleich et al., 2007]. Another is that PageRank with complexvalued _α_ is a reasonable mathematical generalization [Horn and Serra-Capizzano, 2007]. Let _α ∈_ C with _|α| <_ 1, then **x** ( _α_ ) has some interesting properties and usages. In Constantine and Gleich [2010], we needed to bound _∥_ **x** ( _α_ ) _∥_ 1 when _α_ was complex. If _α_ is real and 0 _< α <_ 1, then _∥_ **x** ( _α_ ) _∥_ 1 = 1 independent of the choice of _α_ . However, if _α_ is complex we have: _∥_ **x** _∥_ 1 _≤_<sup>_<u>|</u>_</sup> 1<sup>1</sup> _−|_<sup>_−α_</sup> _α_<sup>_<u>|</u>_</sup> _|_<sup>_._Later,inGleichandRossi[2014],wefoundthat</sup> complex values of _α_ arise in computing closed form solutions to PageRank dynamical systems where the teleportation vector is a function of time, but the graph remains fixed. Specifically, the PageRank vector with complex teleportation arises in the steady-state time-dependent solution of 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0027-06.png]

<!-- Start of picture text -->
x ′ ( t ) = (1  − α ) v ( t )  − ( I  − α P ) x ( t ) ,<br><!-- End of picture text -->

when **v** ( _t_ ) oscillates between a fixed set of vectors. Thus, PageRank with complex teleportation is both an interesting mathematical problem and has practical applications in a time-dependent generalization of PageRank. 

**5.5. Censored node constructions.** The final generalized PageRank construction we wish to discuss is, in fact, a PageRank system hiding inside a Markov chain construction with a different type of teleportation. In order to motivate the particular form of this construction, we first review an alternative derivation of the PageRank vector. 

A censored node in a Markov chain is one that exhibits a virtual influence on the chain in the sense that walks proceed through it as if it were not present. Let us illustrate this idea by crafting teleportation behavior into a Markov chain in a different way and computing the PageRank vector itself by censoring that Markov chain. Suppose that we want to find the stationary distribution of a walk where, if a surfer wants to teleport, they first transition to a teleport state, and then move from the teleport state according to the teleportation distribution. The transition matrix of the Markov chain is: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0027-10.png]

<!-- Start of picture text -->
α P v<br>P ′ = �(1  − α ) e T 0� .<br><!-- End of picture text -->

And the stationary distribution of this Markov chain is: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0028-03.png]

<!-- Start of picture text -->
α P v<br>= , e T x ′ +  γ = 1 .<br>�(1  − α ) e T 0�� x γ′ � � x γ′ �<br><!-- End of picture text -->

Censoring the final teleportation state amounts to modeling its influence on the stationary distribution, but leaving it with no final contribution. Put more formally, the stationary distribution of the censored chain is just **x**<sup>_′_</sup> renormalized to be a probability distribution: **x** = **x**<sup>_′_</sup> _/_ **e**<sup>_T_</sup> **x**<sup>_′_</sup> . In other words, censoring that state models pretending that it wasn’t there when determining the stationary distribution, but the transitions through it still took place; this is equivalent to the standard teleporting behavior. The vector **x** is also the PageRank vector of _α,_ **P** _,_ **v** , which follows from 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0028-05.png]

<!-- Start of picture text -->
x  = 1 − γ α x ′ = 1 − γ α [ α Px ′ +  γ v ] =  α Px  + (1  − α ) v .<br><!-- End of picture text -->

Tomlin [2003], Eiron et al. [2004] and Lee et al. [2007, written in 2003] were some of the first to observe this property in the context of PageRank; although censoring Markov chains goes back much further. 

There is a more general class of PageRank-style methods that craft transitions akin to non-uniform teleportation through a censored node construction. Consider, for example, adding a teleportation node _c_ that connects to all nodes of a network as in Figure 5.1. This construction gives rise to an implicit PageRank problem with _<u>dmax</u> α_ = _dmax_ +1<sup>aswenowshow.Let</sup> 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0028-08.png]

<!-- Start of picture text -->
A ′ = e<br>v T 0<br>� A �<br><!-- End of picture text -->

be the adjacency matrix for the modified graph, where **v** is the teleportation destination vector. A uniform random walk on this adjacency structure has a single recurrent class, and thus, a unique stationary distribution [Berman and Plemmons, 1994, Theorem 3.23]. The stationary distribution satisfies: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0028-10.png]

<!-- Start of picture text -->
P ′ x  =  x ⇔ A T ( D  +  I ) − 1 v / e T v = .<br>� e ( D  +  I ) − 1 0 �� x γ′ � � x γ′ �<br><!-- End of picture text -->

Let **P**<sup>**¯**</sup> _′_ = **A** _T_ ( **D** + **I** ) _−_ 1. The censored distribution **x** = **x** _′/_ **e** _T_ **x** _′_ is a normalized solution of the linear system: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0028-12.png]

<!-- Start of picture text -->
( I  − P ¯ ′ ) x  =  v . (5.3)<br><!-- End of picture text -->

Note that **c**<sup>_T_</sup> = **e**<sup>_T_</sup> _−_ **e**<sup>_T_</sup><sup>**¯**</sup> **P** _′ >_ 0, and so all columns are substochastic. This means that all of the nodes “leak probability” in a semi-formal sense. Scaling **P**<sup>**¯**</sup> _′_ by 1 _−c_ <u>1max</u><sup>_>_1</sup> adjusts the probabilities such that there is at least one column that is stochastic. Consequently, we can write **P**<sup>**¯**</sup> _′_ = _α_ **¯P** where _α_ = (1 _− c_ max) and **¯P** = 1 _−c_ <u>1max</u><sup>**¯P**</sup> _′_ . By substituting this form into (5.3), we have that **x** is the normalized solution of a pseudo-PageRank problem where _α_ = 1 _−c_ <u>1max</u><sup>.Assumingthat</sup><sup>**A**isanunweighted</sup> graph, then _α_ = _d_ max _<u>d</u>_ <u>max+1</u><sup>.</sup> 

This idea frequently reappears; for instance, Bini et al. [2010], L¨u et al. [2011] and Schlote et al. [2012] all use it in different contexts. 

In a different context, this same type of analysis shows that the Colley matrix for ranking sports teams is a diagonally perturbed, generalized pseudo-PageRank 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0029-02.png]

<!-- Start of picture text -->
3<br>2 0 1 / 3 0 0 0 0 1<br>0 0 0 1 / 4 0 0  1 / 3<br>4 5 ¯P  = 00 10 / 3 00 10 / 4 00 00 c  = 11 // 24<br>1 6 0 0 1 / 2 1 / 4 0 1 / 2 1 / 2<br>0 0 0 0 1 / 2 0  1 / 2<br>c<br><!-- End of picture text -->

(a) A directed graph with a (b) The substochastic matrix and correction vector for the Markov censored node _c_ chain construction after node _c_ is censored. 

Fig. 5.1. _In this teleportation construction we add a node c to the original graph as in subfigure (a). The probability of transitioning to c, or teleporting after we censor node c, then depends on the degree of each node. A random surfer teleports from node_ 2 _with probability_ 1 _/_ 3 _and from node_ 4 _with probability_ 1 _/_ 4 _. This construction yields a substochastic matrix_ **P**<sup>**¯**</sup> _where all the elements of the correction vector c are positive. This means it’s equivalent to a PageRank construction with α_ = 1 _−_ min **c** _, or α_ = 3 _/_ 4 _for this problem._ 

system [Colley, 2002; Langville and Meyer, 2012]. Let the symmetric, weighted graph _G_ represent the network of times team _i_ played team _j_ . And let **f** be a vector of the accumulated scores differences over all of those games. It could have negative entries, rendering it outside of our traditional framework, however, as we saw in Section 5.3, this is a technical detail that is avoidable. The vector of Colley scores **r** is the solution of: 

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0029-06.png]

<!-- Start of picture text -->
( D  + 2 I  − A ) r  =  f .<br><!-- End of picture text -->

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0029-07.png]

<!-- Start of picture text -->
Let y  = ( D  + 2 I ) − 1 r . Then,<br><!-- End of picture text -->

[Gambar: paper/images/PageRank_Beyond_the_Web/PageRank_Beyond_the_Web.pdf-0029-08.png]

<!-- Start of picture text -->
( I  − α P ¯ ) y  =  f<br><!-- End of picture text -->

where _α_ = _d_ max _<u>d</u>_ <u>max+2</u><sup>.ThisanalysisestablishesaformalrelationshipbetweenMarkov</sup> style ranking metrics [Langville and Meyer, 2012] and the least-squares style ranking metrics employed by Colley. It also enables us to use fast PageRank solvers for these Colley systems. 

**6. Discussion** **_&_ a positive outlook on PageRank’s wide usage.** PageRank has gone from being used to evaluate the importance of web pages to a much broader set of applications. The method is easy to understand, is robust and reliable, and converges quickly. Most applications solve PageRank problems of only a modest size, with fewer than 100,000,000 vertices; this regime permits a much wider variety of algorithmic possibilities than those that must only work on the web. 

We have avoided the discussion of PageRank algorithms entirely in this manuscript because, by and large, simple iterations suffice for fast convergence in this regime. Values of _α_ tend to be less than 0 _._ 99, which requires fewer than 2000 iterations to converge to machine precision. Nevertheless, there is ample opportunity to accelerate PageRank computations in this regime as there are ideas that involve computing _multiple_ PageRank vectors for a single task. One example is PerturbationRank [Du et al., 2008], which uses the perturbation induced in a PageRank vector by removing a node to compute a new ranking of all nodes. Thus, innovations in PageRank algorithms are still relevant, but must be made within the context of these small-scale uses. 

There are also a great number of PageRank-like ideas outside of our specific canon. For instance, none of the following models fit our PageRank framework: 

- **BrowseRank** Liu et al. [2008] define a continuous time Markov chain to model a random surfer that _remains_ on a specified node for some period of time before transitioning away. This model handles sites like Facebook, where users spend significant time interacting within a single page. 

- **Voting** Boldi et al. [2009a] and Boldi et al. [2011] define a voting model on a social network inspired by computing Katz or PageRank on a random network where each node picks _a single outlink_ . 

- **SimRank** This problem is another way to use PageRank-like ideas to evaluate similarity between the nodes of a graph (like the IsoRank problem) [Jeh and Widom, 2002]. SimRank, however, involves solving a linear system on a _row sub-stochastic matrix_ . 

- **Food webs** The food web is a network where species are linked by the feeding relationships. Allesina and Pascual [2009] point out a few modifications to PageRank to make it more appropriate. First, they use teleportation to model a constant loss of nutrients from higher-level species and reinject these nutrients through primary producers (such as bacteria). Second, they note that the flow of importance ought to be reversed so that species _i_ points to species _j_ if _i_ is important for _j_ ’s survival. The result is an eigenvector computation on a fully stochastic matrix. 

- **Opinion dynamics** Models of opinion formation on social network posit strikingly similar dynamics to a PageRank iteration [Friedkin and Johnsen, 1990, 1999]. The essential difference is that a node’s opinion is the average of its in-links, instead of propagating its value to its out-links. Like SimRank, this results in a row sub-stochastic iteration. 

The details and implications of these models are fascinating, and this manuscript would double in size if we were to treat them. 

In most successful studies, PageRank is used as a type of baseline measure. Its widespread success above extremely simple baselines suggests that its modified random walk is a generally useful alternative worth investigating. In this sense, it resembles a form of regularization. And this is how we feel that PageRank should be used. Note that studies must use care when determining the type of PageRank construction – weighted, reverse, Dirichlet, etc. – as this can make a large difference in the quality of the results. Consider, for instance, the use of weighted PageRank in Jiang [2009]. In their application, they wanted to model where people move, and it makes good sense that businesses would locate in places with many connections and therefore, that people would preferentially move to these same locations. Given the generality of the idea and its intuitive appeal, we anticipate continued widespread use of the PageRank idea over the next 20 years in new and exciting applications as network data continues to proliferate.
