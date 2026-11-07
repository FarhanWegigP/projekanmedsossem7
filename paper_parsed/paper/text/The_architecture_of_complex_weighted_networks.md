---
sumber: paper/The architecture of complex weighted networks.pdf
doi: -
---

Alain Barrat<sup>1</sup> , Marc Barth´el´emy<sup>2</sup> , Romualdo Pastor-Satorras<sup>3</sup> , and Alessandro Vespignani<sup>1</sup> 

> 1 Laboratoire de Physique Th´eorique (UMR du CNRS 8627), Batiment 210, Universit´e de Paris-Sud 91405 Orsay, France 

> 2CEA-Centre d’Etudes de Bruy`eres-le-Chˆatel, D´epartement de Physique Th´eorique et Appliqu´ee BP12, 91680 Bruy`eres-Le-Chˆatel, France 

> 3Departament de F´isica i Enginyeria Nuclear Universitat Polit`ecnica de Catalunya, Campus Nord 08034 Barcelona, Spain 

(Dated: November 26, 2024) 

Networked structures arise in a wide array of different contexts such as technological and transportation infrastructures, social phenomena, and biological systems. These highly interconnected systems have recently been the focus of a great deal of attention that has uncovered and characterized their topological complexity. Along with a complex topological structure, real networks display a large heterogeneity in the capacity and intensity of the connections. These features, however, have mainly not been considered in past studies where links are usually represented as binary states, i.e. either present or absent. Here, we study the scientific collaboration network and the world-wide air-transportation network, which are representative examples of social and large infrastructure systems, respectively. In both cases it is possible to assign to each edge of the graph a weight proportional to the intensity or capacity of the connections among the various elements of the network. We define new appropriate metrics combining weighted and topological observables that enable us to characterize the complex statistical properties and heterogeneity of the actual strength of edges and vertices. This information allows us to investigate for the first time the correlations among weighted quantities and the underlying topological structure of the network. These results provide a better description of the hierarchies and organizational principles at the basis of the architecture of weighted networks. 

# I. INTRODUCTION 

A large number of natural and man-made systems are structured in the form of networks. Typical examples include large communication systems (the Internet, the telephone network, the World-Wide-Web), transportation infrastructures (railroad and airline routes), biological systems (gene and/or protein interaction networks), and a variety of social interaction structures. [1, 2, 3, 4]. The macroscopic properties of these networks have been the subject of an intense scientific activity that has highlighted the emergence of a number of significant topological features. Specifically, many of these networks show the small-world property [5], which implies that the network has an average topological distance between the various nodes increasing very slowly with the number of nodes (logarithmically or even slower), despite showing a large degree of local interconnectedness typical of more ordered lattices. Additionally, several of these networks are characterized by a statistical abundance of “hubs” with a very large number of connections k compared to the average degree value ⟨k⟩. The empirical evidence collected from real data indicates that this distinctive feature finds its statistical characterization in the presence of scale-free degree distributions P (k), i.e., showing a power-law behavior P (k) ∼ k<sup>−γ</sup> for a significant range of values of k [2, 3]. These topological features turn out to be extremely relevant since they have a strong impact in assessing such networks’ physical properties as their robustness or vulnerability [6, 7, 8, 9]. 

While these findings alone might provide possibilities for threats analysis and policy decisions, yet networks are not only specified by their topology but also by the dy- 

namics of information or traffic flow taking place on the structure. In particular, the heterogeneity in the intensity of connections may be very important in the understanding of social systems. Analogously, the amount of traffic characterizing the connections of communication systems or the quantity of traffic in large transport infrastructures is fundamental for a full description of these networks. 

Motivated by these observations, we undertake in this paper the statistical analysis of complex networks whose edges have assigned a given weight (the flow or the intensity) and thus can be generally described in terms of weighted graphs [10, 11]. Working with two typical examples of this kind of networks, we introduce some new metrics that combine in a natural way both the topology of the connections and the weight assigned to them. These quantities provide a general characterization of the heterogenous statistical properties of weights and identify alternative definitions of centrality, local cohesiveness, and affinity. By appropriate measurements it is also possible to exploit the correlation between the weights and the topological structure of the graph, unveiling the complex architecture shown by real weighted networks. 

# II. WEIGHTED NETWORKS DATA 

In order to proceed to the general analysis of complex weighted networks we consider two specific examples for which it is possible to have a full characterization of the links among the elements of the systems, the world-wide 

airport transportation network and the scientist collaboration network. 

World-wide Airport Network (WAN): We analyze the International Air Transportation Association (IATA) [25] database containing the world list of airports pairs connected by direct flights and the number of available seats on any given connection for the year 2002. The resulting air-transportation graph comprises N = 3880 vertices denoting airports and E = 18810 edges accounting for the presence of a direct flight connection. The average degree of the network is ⟨k⟩ = 2E/N = 9.70, while the maximal degree is 318. The topology of the graph exhibits both small-world and scale-free properties as already observed in different dataset analyses [12, 13]. In particular, the average shortest path length, measured as the average number of edges separating any two nodes in the network, shows the value ⟨ℓ⟩ = 4.37, very small compared to the network size N . The degree distribution, on the other hand, takes the form P (k) = k<sup>−γ</sup> f (k/kx), where γ ≃ 2.0 and f (k/kx) is an exponential cut-off function, that finds its origin in physical constraints on the maximum number of connections that a single airport can handle [4, 13]. The airport connection graph is therefore a clear example of heterogeneous network showing scale-free properties on a definite range of degree values. 

Scientific Collaboration Network (SCN): We consider the network of scientists who have authored manuscripts submitted to the e-print archive relative to condensed matter physics (http://xxx.lanl.gov/archive/cond-mat) between 1995 and 1998. Scientists are identified with nodes and an edge exists between two scientists if they have co-authored at least one paper. The resulting connected network has N = 12722 nodes, with an average degree (i.e. average number of collaborators) ⟨k⟩ = 6.28 and maximal degree 97. The topological properties of this network and other similar networks of scientific collaborations have been studied in Ref. [14, 15]. 

The properties of a graph can be expressed via its adjacency matrix aij, whose elements take the value 1 if an edge connects the vertex i to the vertex j and 0 otherwise. The data contained in the previous datasets permit to go beyond this topological representation by defining a weighted graph [10] that assigns a weight or value characterizing each connecting link. In the case of the WAN the weight wij of an edge linking airports i and j represents the number of available seats in flights between these two airports. The inspection of the weights shows that the average numbers of seats in both directions are identical wij = wji for an overwhelming majority of edges. In the following we will thus work with the symmetric undirected graph and avoid the complication deriving from flow imbalances. We show an example of the resulting weighted graph in Fig. 1. Noticeably, the above definition of weights is a straightforward and an objective measure of the traffic flow on top of the network. 

For the SCN we follow the definition of weight introduced in Ref. [14]: The intensity wij of the interaction 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0002-06.png]

FIG. 1: Pictorial representation of the weighted graph obtained from the airport network data. Major US airports are connected by edges denoting the presence of a non-stop flight in both directions whose weights represent the number of avaliable seats (million/year). 

between two collaborators i and j is defined as 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0002-09.png]

<!-- Start of picture text -->
wij = � δi pδ j p (1)<br>np − 1 ,<br>p<br><!-- End of picture text -->

where the index p runs over all papers, np is the number of authors of the paper p, and δi<sup>pis1ifauthorihas</sup> contributed to paper p, and 0 otherwise. While any definition of the intensity of a connection in social networks is depending on the particular elements chosen to be relevant, the above definition seems to be rather objective and representative of the scientific interaction: It is large for collaborators having many papers in common but the contribution to the weight introduced by any given paper is inversely proportional to the number of authors. 

# III. CENTRALITY AND WEIGHTS 

In order to take into account the information provided by the weighted graph, we shall identify the appropriate quantities characterizing it structure and organization at the statistical level. The statistical analysis of weights wij between pairs of vertices indicates the presence of right skewed distributions, already signaling a high level of heterogeneity in the system for both the WAN and the SCN as also reported in Refs. [12, 14]. It has been observed, however, that the individual edge weights do not provide a general picture of the network’s complexity [11]. A more significative measure of the network properties in terms of the actual weights is obtained by looking at the vertex strength si, defined as 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0002-13.png]

<!-- Start of picture text -->
N<br>si = � aijwij . (2)<br>j=1<br><!-- End of picture text -->

This quantity measures the strength of vertices in terms of the total weight of their connections. In the case of the WAN the vertex strength simply accounts for the total traffic handled by each airport. For the SCN, on the other hand, the strength is a measure of scientific productivity since it is equal to the total number of publications of any given scientist. This quantity is a natural measure of the importance or centrality of a vertex i in the network. 

The identification of the most central nodes in the system is a major issue in networks characterization [16]. The most intuitive topological measure of centrality is given by the degree—more connected nodes are more central. However, more is not necessarily better. Indeed, by considering solely the degree of a node we overlook that nodes with small degree may be crucial for connecting different regions of the network by acting as bridges. In order to quantitatively account for the role of such nodes it has been introduced the concept of betweenness centrality [14, 16, 17], that is defined as the number of shortest paths between pairs of vertices that pass through a given vertex [18]. Central nodes are therefore part of more shortest paths within the network than peripheral nodes. Moreover, the betweenness centrality is often used in transport networks to provide an estimate of the traffic handled by the vertices, assuming that the number of shortest paths is a zero-th order approximation to the frequency of use of a given node [26]. The above definition of centrality relies only on topological elements. It is therefore intuitive to consider the alternative definition of centrality constructed by looking at the strength si of the vertices as a more appropriate definition of the importance of a vertex in weighted networks. For instance, in the case of the WAN this quantity provides the actual traffic going through the vertex i, and it is natural to study how it compares and correlates with the topological measures of centrality. 

The probability distribution P (s) that a vertex has strength s is heavy tailed in both networks and the functional behavior exhibits similarities with the degree distribution P (k) (see Fig. 2). A precise functional description of the heavy-tailed distributions may be very important in understanding the network evolution and will be deferred to future analysis. This behavior is not unexpected since it is plausible that the strength si increases with the vertex degree ki, and thus the slow decaying tail of P (s) stems directly from the very slow decay of the degree distribution. In order to shed more light on the relation between the vertices’ strength and degree, we investigate the dependence of si on ki. We find that the average strength s(k) of vertices with degree k increases with the degree as 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0003-04.png]

<!-- Start of picture text -->
s(k) ∼ k β . (3)<br><!-- End of picture text -->

In the absence of correlations between the weight of edges and the degree of vertices, Eq. (2) implies that s(k) = ⟨w⟩k, where ⟨w⟩ = (2E)<sup>−1 �</sup> i,j<sup>aijwijistheav-</sup> erage weight in the network. The strength of a vertex is then simply proportional to its degree, yielding an ex- 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0003-06.png]

<!-- Start of picture text -->
10 0<br>A)<br>10- 2<br>10 0<br>10- 2<br>10- 4 10- 4<br>10- 6 100 101 102<br>k (number of collaborators)<br>100 101 102<br>s (number of papers)<br>10- 4 B)<br>10- 6<br>10 0<br>10- 8 10- 2<br>10- 4<br>10-1 0 10- 6 100 101 102<br>k (non-stop connections)<br>101 102 103 104 105 106 107 108<br>s (airport traffic)<br>P(s)<br>P(k)<br>P(s)<br>P(k)<br><!-- End of picture text -->

FIG. 2: A Degree and strength distribution in the scientific collaboration network. The degree k corresponds to the number of co-authors of each scientist and the strength represent its total number of publications. The distributions are heavy-tailed even if it is not possible to distinguish a definite functional form. B The same distributions for the world-wide airport network. The degree is the number of non-stop connections to other airports and the strength is the total number of passengers handled by any given airport. In this case, the degree distribution can be approximated by the power-law behavior P (k) ∼ k<sup>−γ</sup> with γ = 1.8 ± 0.2. The strength distribution has a heavy-tail extending over more than four orders of magnitude. 

ponent β = 1, and the two quantities provide therefore the same information on the system. In Fig. 3 we report the behavior obtained for both the real weighted networks and their randomized versions, generated by a random re-distribution of the actual weights on the existing topology of the network. For the SCN the curves are very similar and well fitted by the uncorrelated approximation s(k) = ⟨w⟩k. Strikingly, this is not the case of the WAN. Fig. 3B clearly shows a very different behavior for the real data set and its randomized version. In particular, the power-law fit for the real data gives an “anomalous” exponent βWAN = 1.5 ± 0.1. This implies that the strength of vertices grows faster than their degree, i.e. the weight of edges belonging to highly connected vertices tends to have a value higher than the one corresponding to a random assignment of weights. This denotes a strong correlation between the weight and the topological properties in the WAN, where the larger is an airport, the more traffic it can handle. 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0004-01.png]

<!-- Start of picture text -->
102<br>Real data<br>Randomized weights<br>s = k  < w ><br>101<br>100 A)<br>100 101 102<br>k (number of collaborators)<br>k <w><br>Randomized weights<br>k1.5<br>Real data<br>106<br>104 B)<br>100 101 102<br>k (non-stop connections)<br> s (number of papers)<br>s (airport traffic)<br><!-- End of picture text -->

FIG. 3: Average strength s(k) as function of the degree k of nodes. A In the scientific collaboration network the real data are very similar to those obtained in a randomized weighted network. Only at very large k values it is possible to observe a slight departure from the expected linear behavior. B In the world airport network real data follow a power-law behavior with exponent β = 1.5 ± 0.1. This denotes anomalous correlations between the traffic handled by an airport and the number of its connections. 

The fingerprint of these correlations is also observed in the dependence of the weight wij on the degrees of the end point nodes ki and kj. As we can see in Fig. 4, for the WAN the behavior of the average weight as a function of the end points degrees can be well approximated by a power-law dependence 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0004-04.png]

<!-- Start of picture text -->
⟨wij ⟩∼ (kikj ) θ (4)<br><!-- End of picture text -->

with an exponent θ = 0.5 ± 0.1. This exponent can be related to the β exponent by noticing that s(k) ∼ k(kkj)<sup>θ</sup> , resulting in β = 1 + θ, if the topological correlations between the degree of connected vertices can be neglected. This is indeed the case of the WAN where the above scaling relation is well satisfied by the numerical values provided by the independent measurements of the exponents. In the SCN, instead, ⟨wij ⟩ is almost constant for over two decades confirming a general lack of correlations between the weights and the vertices degree. 

Analogously, a study of the average value s(b) of the strength for vertices with betweenness b shows that the functional behavior can be approximated by a scaling form s(b) ∼ b<sup>δ</sup> with δSCN ≃ 0.5 and δWAN ≃ 0.8 for the SCN and the WAN, respectively. As before, the comparison between the behavior of the real data and the randomized case shows more pronounced differences in the case of the WAN. In both networks, the strength grows 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0004-07.png]

<!-- Start of picture text -->
106<br>WAN<br>SCN<br>(kikj)0.5<br><wi, j><br>104<br>10102 0 101 102 103 104 105<br>ki kj<br><!-- End of picture text -->

FIG. 4: Average weight as a function of the degree end points. The full line corresponds to a power-law behavior ⟨wi,j⟩∼ (kikj)<sup>θ</sup> , with exponent θ = 0.5 ± 0.1. In the case of the scientific collaboration network it is possible to observe an almost flat behavior for roughly three orders of magnitude. 

with the betweenness faster than in the randomized case, specially in the WAN. This is another clear signature of the correlations between weighted properties and the network topology. 

# IV. STRUCTURAL ORGANIZATION OF WEIGHTED NETWORKS 

Along with the general vertices hierarchy imposed by the strength distribution—the larger the more central— complex networks show an architecture imposed by the structural and administrative organization of these systems. For instance, topical areas and national research structures give rise to well defined groups or communities in the SCN. In the WAN, on the other hand, different hierarchies correspond to domestic or regional airport groups and intra-continental transport systems; political or economical factors can as well impose additional constraints to the network structure [13]. In order to uncover these structures, some topological quantities are customarily studied. The clustering coefficient measures the local group cohesiveness and is defined for any vertex i as the fraction of connected neighbors of i [5]. The average clustering coefficient C = N<sup>−1 �</sup> i<sup>cithusexpresses</sup> the statistical level of cohesiveness measuring the global density of interconnected vertices’ triples in the network. Further information can be gathered by inspecting the average clustering coefficient C(k) restricted to classes of vertices with degree k. Often, C(k) exhibits a highly nontrivial behavior with a power-law decay as a function of k, signaling a hierarchy in which low degree vertices belong generally to well interconnected communities (high clustering coefficient), while hubs connect many vertices that are not directly connected (small clustering coefficient) [19, 20]. Another quantity used to probe the networks’ architecture is the behavior of the average degree of nearest neighbors, knn(k), for vertices of degree k [21]. This last quantity is related to the correlations between the degree of connected vertices [22] since it can be ex- 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0005-01.png]

<!-- Start of picture text -->
w=5<br>w=1<br>C = 0.5     C  = 0.25w K    = 1.8     K    = 3.2w<br>nn nn<br><!-- End of picture text -->

FIG. 5: Examples of local configurations whose topological and weighted quantities are different. In both cases the central vertex (filled) has a very strong link with only one of its neighbors. The weighted clustering and average nearest neighbors degree capture more precisely the effective level of cohesiveness and affinity due to the actual interaction strength. 

pressed as knn(k) =<sup>�</sup> k<sup>`′`k′P(k′|k),whereP(k′|k)isthe</sup> conditional probability that a given vertex with degree k is connected to a vertex of degree k<sup>′</sup> . In the absence of degree correlations, P (k<sup>′</sup> |k) does not depend on k and neither does the average nearest neighbors’ degree; i.e. knn(k) = const. [21]. In the presence of correlations, the behavior of knn(k) identifies two general classes of networks. If knn(k) is an increasing function of k, vertices with high degree have a larger probability to be connected with large degree vertices. This property is referred in physics and social sciences as assortative mixing [23]. On the contrary, a decreasing behavior of knn(k) defines disassortative mixing, in the sense that high degree vertices have a majority of neighbors with low degree, while the opposite holds for low degree vertices. 

The above quantities provide clear signatures of a structural organization of networks in which different degree classes show different properties in the local connectivity structure. However, they are defined solely on topological grounds and the inclusion of weights and their correlations might change consistently our view of the hierarchical and structural organization of the network (see Fig. 5). This can be easily understood with the simple example of a network in which the weights of all edges forming triples of interconnected vertices are extremely small. Even for a large clustering coefficient, it is clear that these triples have a minor role in the network dynamics and organization, and that the clustering properties are definitely overestimated by a simple topological analysis. Similarly, high degree vertices could be connected to a majority of low degree vertices while concentrating the largest fraction of their strength only on the vertices with high degree. In this case the topological information would point out to disassortative properties while the network could be considered assortative in an effective way, since the more relevant edges in term of weights are linking high degree vertices. 

In order to solve the previous incongruities we introduce new metrics that combine the topological information with the weight distribution of the network. First, 

we consider the weighted clustering coefficient defined as 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0005-07.png]

<!-- Start of picture text -->
1 (wij + wih)<br>c w i = si(ki − 1) � 2 aijaihajh. (5)<br>j,h<br><!-- End of picture text -->

This is a measure of the local cohesiveness that takes into account the importance of the clustered structure on the basis of the amount of traffic or interaction intensity actually found on the local triples. Indeed, c<sup>w</sup> i is counting for each triple formed in the neighborhood of the vertex i the weight of the two participating edges of the vertex i. In this way we are not just considering the number of closed triangles in the neighborhood of a vertex but also their total relative weight with respect to the vertex’ strength. The normalization factor si(ki − 1) account for the weight of each edge times the maximum possible number of triangles it may participate, and it ensures that 0 ≤ c<sup>w</sup> i<sup>≤1.Consistently,thecw</sup> i<sup>definition</sup> recovers the topological clustering coefficient in the case that wij = const. Next we define C<sup>w</sup> and C<sup>w</sup> (k) as the weighted clustering coefficient averaged over all vertices of the network and over all vertices with degree k, respectively. This quantities provide global information on the correlation between weights and topology, specially by comparing them with their topological analogs. In the case of a large randomized network (lack of correlations) it is easy to see that C<sup>w</sup> = C and C<sup>w</sup> (k) = C(k). In real weighted networks, however, we can face two opposite cases. If C<sup>w</sup> > C, we are in presence of a network in which the interconnected triples are more likely formed by the edges with larger weights. On the contrary, C<sup>w</sup> < C signals a network in which the topological clustering is generated by edges with low weight. In this case it is obvious that the clustering has a minor effect in the organization of the network since the largest part of the interactions (traffic, frequency of the relations, etc.) is occurring on edges not belonging to interconnected triples. The same may happen for C<sup>w</sup> (k), for which it is also possible to analyze the variations with respect to the degree class k. 

Along with the weighted clustering coefficient, we introduce the weighted average nearest neighbors degree, defined as 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0005-10.png]

<!-- Start of picture text -->
N<br>knn,i w = 1 � aijwij kj. (6)<br>si<br>j=1<br><!-- End of picture text -->

In this case, we perform a local weighted average of the nearest neighbor degree according to the normalized weight of the connecting edges, wij /si. This definition implies that knn,i<sup>w>knn,iiftheedgeswiththelarger</sup> weights are pointing to the neighbors with larger degree and knn,i<sup>w<knn,iintheoppositecase.Thek</sup> nn,i<sup>wthus</sup> measures the effective affinity to connect with high or low degree neighbors according to the magnitude of the actual interactions. As well, the behavior of the function knn<sup>w(k)markstheweightedassortativeordisassortative</sup> properties considering the actual interactions among the system’s elements. 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0006-01.png]

<!-- Start of picture text -->
C(k)<br>100 Cw(k)<br>10-1 A)<br>100 101 102<br>k (number of collaborators)<br>knnw<br>knn<br>101<br>B)<br>100 101 102<br>k (number of collaborators)<br>w(k)<br>C(k), C<br>w(k)<br>(k), kknn<br><!-- End of picture text -->

FIG. 6: Topological and weighted quantities for the SCN. A The weighted clustering separates form the topological one around k ≥ 10. This marks a difference for authors with larger number of collaborators. B The assortative behavior is enhanced in the weighted definition of the average nearest neighbors degree. 

[Gambar: paper/images/The_architecture_of_complex_weighted_networks/The_architecture_of_complex_weighted_networks.pdf-0006-03.png]

<!-- Start of picture text -->
100<br>C(k)<br>Cw(k)<br>A)<br>10-1100 101 102<br>k  (non-stop connections)<br>2<br>10 w<br>knn<br>knn<br>B)<br>100 101 102<br>k  (non-stop connections)<br>w(k)<br>C(k), C<br>w(k)<br>(k), kknn<br><!-- End of picture text -->

FIG. 7: Topological and weighted quantities for the WAN. A The weighted clustering coefficient is larger than the topological one in the whole degree spectrum. B knn(k) is reaching a plateau for k > 10 denoting the absence of marked topological correlations. On the contrary knn<sup>w(k)exhibitsamoredefinite</sup> assortative behavior. 

As a general test, we inspect the results obtained for both the SCN and the WAN by comparing the regular topological quantities with those obtained with the weighted definition introduced here. The topological measurements tell us that the SCN has a continuously decaying spectrum C(k) (see Fig. 6a). This implies that hubs present a much lower clustered neighborhood than low degree vertices. This effect can be interpreted as the evidence that authors with few collaborators usually work within a well defined research group in which all the scientists collaborate together (high clustering). Authors with a large degree, however, collaborate with different groups and communities which on their turn do not have often collaborations, thus creating a lower clustering coefficient. Furthermore, the SCN exhibits an assortative behavior in agreement with the general evidence that social networks are usually denoted by a strong assortative character [23] (see Fig. 6b). The analysis of weighted quantities confirms this topological picture, providing further information on the network architecture. The weighted clustering coefficient is very close to the topological one (C<sup>w</sup> /C ≃ 1). This fact states in a quantitative way that group collaborations tend on average to be stable and determine the average intensity of the interactions in the network. In addition, the inspection of C<sup>w</sup> (k) (see Fig. 6a) shows generally that for k ≥ 10 the weighted clustering coefficient is larger than the topological one. This implies that high degree authors (i.e. with many collaborators) tend to publish more papers with interconnected groups of co-authors. This is eventually a signature that influential scientists form stable research groups where the largest part of their production is obtained. Finally, the assortative properties find a clearcut confirmation in the weighted analysis with a knn<sup>w(k) strikingly growing as a power-law as a function of</sup> k. 

A different picture is found in the WAN, where the weighted analysis provides a richer and somehow different scenario. This network also shows a decaying C(k), consequence of the role of large airports that provide nonstop connections to very far destinations on an international and intercontinental scale. These destinations are usually not interconnected among them, giving rise to a low clustering coefficient for the hubs. We find, however, that C<sup>w</sup> /C ≃ 1.1, indicating an accumulation of traffic on interconnected groups of vertices. The weighted clustering coefficient C<sup>w</sup> (k) also has a different behavior in that its variation is much more limited in the whole spectrum of k. This implies that high degree airports have a progressive tendency to form interconnected groups with high traffic links, thus balancing the reduced topological clustering. Since high traffic is associated to hubs, we have a network in which high degree nodes tend to form cliques with nodes with equal or higher degree, the so-called rich-club phenomenon [24]. An interesting evidence emerges also from the comparison of knn(k) and knn<sup>w(k).Indeed,thetopologicalknn(k)doesshowanas-</sup> sortative behavior only at small degrees. For k > 10, 

knn(k) approaches a constant value, a fact revealing an uncorrelated structure in which vertices with very different degrees have a very similar neighborhood. The analysis of the weighted knn<sup>w(k),however, exhibitsapro-</sup> nounced assortative behavior in the whole k spectrum, providing a different picture in which high degree airports have a larger affinity for other large airports where the major part of the traffic is directed. 

weights and topology provide a complementary perspective on the structural organization of the network that might be undetected by quantities based only on topological information. Our study thus offer a quantitative and general approach to understand the complex architecture of real weighted networks. 

# Acknowledgments 

# V. CONCLUSIONS 

We have shown that a more complete view of complex networks is provided by the study of the interactions defining the links of these systems. The weights characterizing the various connections exhibit complex statistical features with highly varying distributions and power-law behavior. In particular we have considered the specific examples of the scientific collaboration and world-wide airport networks where it is possible to appreciate the importance of the correlations between weights and topology in the characterization of real networks properties. Indeed, the analysis of the weighted quantities and the study of the correlations between 

- [1] Barab´asi, A.-L & Albert, R. (1999) Science 286, 509. 

- [2] Albert, R. & Barab´asi, A.-L. (2002) Rev. Mod. Phys. 74, 47–97. 

- [3] Dorogovtsev, S. N. & Mendes, J. F. F. (2003) Evolution of networks: From biological nets to the Internet and WWW. (Oxford University Press, Oxford). 

- [4] Amaral, L. A. N., Scala, A., Barth´elemy, M, & Stanley, H. E. (2000) Proc. Natl. Acad. Sci. USA 97, 11149– 11152. 

- [5] Watts, D. J. & Strogatz, S. H. (1998) Nature 393, 440– 442. 

- [6] Cohen, R., Erez, K., ben Avraham, D., & Havlin, S. (2000) Phys. Rev. Lett. 85, 4626–4628. 

- [7] Callaway, D. S., Newman, M. E. J., Strogatz, S. H., & Watts, D. J. (2000) Phys. Rev. Lett. 85, 5468–5471. 

- [8] Albert, R., Jeong, H., & Barab´asi, A.-L. (2000) Nature 406, 378–382. 

- [9] Pastor-Satorras, R. & Vespignani, A. (2001) Phys. Rev. Lett. 86, 3200–3203. 

- [10] Clark, J. & Holton, D. A. (1998) A first look at graph theory. (World Scientific, Singapore). 

- [11] Yook, S. H., Jeong, H., Barab´asi, A.-L., & Tu, Y. (2001) Phys. Rev. Lett. 86, 5835–5838. 

- [12] Li, W. & Cai, X. (2003) Statistical analysis of airport network of china. e-print cond-mat/0309236. 

- [13] Guimer`a, R., Mossa, S., Turtschi, A., & Amaral, L. A. N. (2003). submitted. 

- [14] Newman, M. E. J. (2001) Phys. Rev. E 64, 016131; (2001) Phys. Rev. E 64, 016132. 

We thank IATA for making the airline commercial flight database available to us. We also thank M.E.J. Newman for conceding us the possibility of using the scientific collaboration network data (see http://wwwpersonal.umich.edu/∼mejn/collaboration/). We are grateful to L. A. N. Amaral and R. Guimer`a for the many discussions and sharing of results during the various stages of this work. A.B., R.P.-S. and A.V. are partially funded by the European Commission - Fet Open Project COSIN IST-200133555. R.P.-S. acknowledges financial support from the Ministerio de Ciencia y Tecnolog´ıa (Spain) and from the Departament d’Universitats, Recerca i Societat de la Informaci´o, Generalitat de Catalunya (Spain). 

- [15] Barab´asi A. L., Jeong H., N´eda Z., Ravasz E., Schubert A. & Vicsek T. (2001) Physica A 299, 559. 

- [16] Freeman, L. C. (1977) Sociometry 40, 35–41. 

- [17] Goh, K.-I., Kahng, B. & Kim D. (2001) Phys. Rev. Lett. 87, 278701. 

- [18] More precisely, if Dhj is the total number of shortest paths from h to j and Dhj (i) is the number of these shortest paths that pass through the vertex i, the betweenness of the vertex i is defined as bi =<sup>�</sup> Dhj (i)/Dhj , where the sum runs over all h, j pairs with j̸ = h̸ = i. An efficient algorithm to compute betweenness centrality is reported Brandes, U. (2001) Journal of Math. Sociology 25, 163–177. 

- [19] V´azquez, A., Pastor-Satorras, R., & Vespignani, A. (2002) Phys. Rev. E 65, 066130. 

- [20] Ravasz, E. & Barab´asi, A.-L. (2003) Phys. Rev. E 67, 026112. 

- [21] Pastor-Satorras, R., V´azquez, A., & Vespignani, A. (2001) Phys. Rev. Lett. 87, 258701. 

- [22] Maslov, S. & Sneppen, K. (2001) Science 296 910. 

- [23] Newman, M. E. J. (2002) Phys. Rev. Lett. 89, 208701. [24] Zhou, S. & Mondragon, R. J. (2003) The missing links in the BGP-based AS connectivity maps. e-print cs.NI/0303028. 

- [25] http://www.iata.org. 

- [26] For the airport network, the analysis of the betweenness centrality and its correlation with the degree has been discussed in Ref. [13].
