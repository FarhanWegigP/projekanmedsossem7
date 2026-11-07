---
sumber: paper/Community detection in networks - A user guide.pdf
doi: -
---

## Santo Fortunato<sup>_∗_</sup> 

_Center for Complex Networks and Systems Research, School of Informatics and Computing and Indiana University Network Science Institute (IUNI), Indiana University, Bloomington, USA and Department of Computer Science, Aalto University School of Science, P.O. Box 15400, FI-00076_ 

## Darko Hric 

_Department of Computer Science, Aalto University School of Science, P.O. Box 15400, FI-00076_ 

### (Dated: November 4, 2016) 

Community detection in networks is one of the most popular topics of modern network science. Communities, or clusters, are usually groups of vertices having higher probability of being connected to each other than to members of other groups, though other patterns are possible. Identifying communities is an ill-defined problem. There are no universal protocols on the fundamental ingredients, like the definition of community itself, nor on other crucial issues, like the validation of algorithms and the comparison of their performances. This has generated a number of confusions and misconceptions, which undermine the progress in the field. We offer a guided tour through the main aspects of the problem. We also point out strengths and weaknesses of popular methods, and give directions to their use. 

PACS numbers: 89.75.Fb, 89.75.Hc 

### **Contents** 

### **I. INTRODUCTION** 

|**I. Int**|**roduction**|1|
|---|---|---|
|**II. W**|**hat are communities?**|3|
|A.|Variables|3|
|B.|Classic view|5|
|C.|Modern view|7|
|**III. Va**|**lidation**|9|
|A.|Artificial benchmarks|9|
|B.|Partition similarity measures|12|
|C.|Detectability|15|
|D.|Structure versus metadata|17|
|E.|Community structure in real networks|19|
|**IV. M**|**ethods**|22|
|A.|How many clusters?|22|
|B.|Consensus clustering|24|
|C.|Spectral methods|25|
|D.|Overlapping communities: Vertex or Edge clustering?|25|
|E.|Methods based on statistical inference|27|
|F.|Methods based on optimisation|27|
|G.|Methods based on dynamics|31|
|H.|Dynamic clustering|34|
|I.|Significance|35|
|J.|Which method then?|37|
|**V. So**|**ftware**|38|
|**VI. Ou**|**tlook**|39|
|**Ac**|**knowledgments**|40|
|**Re**|**ferences**|40|

The science of networks is a modern discipline spanning the natural, social and computer sciences, as well as engineering (Barrat _et al._ , 2008; Caldarelli, 2007; Cohen and Havlin, 2010; Dorogovtsev and Mendes, 2013; Estrada, 2011; Estrada and Knight, 2015; Newman, 2010). Networks, or graphs, consist of _vertices_ and _edges_ . An edge typically connects a pair of vertices<sup>1</sup> . Networks occur in an huge variety of contexts. Facebook, for instance, is a large social network, where more than one billion people are connected via virtual acquaintanceships. Another famous example is the Internet, the physical network of computers, routers and modems which are linked via cables or wireless signals (Fig. 1). Many other examples come from biology, physics, economics, engineering, computer science, ecology, marketing, social and political sciences, etc.. 

Most networks of interest display _community structure_ , i. e., their vertices are organised into groups, called _communities_ , _clusters_ or _modules_ . In Fig. 2 we show a collaboration network of scientists working at the Santa Fe Institute (SFI) in Santa Fe, New Mexico. Vertices are scientists, edges join coauthors. Edges are concentrated within groups of vertices representing scientists working on the same research topic, where collaborations are more natural. Likewise, communities could represent proteins with similar function in protein-protein interaction networks, groups of friends in social networks, websites on 

> _∗_ Electronic address: santo@indiana.edu 

> 1 There may be connections between three vertices or more. In this case one speaks of _hyperedges_ and the network is a _hypergraph_ . 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0002-01.png]

FIG. 1 Internet network. Reprinted figure with permission from www.opte.org. 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0002-03.png]

<!-- Start of picture text -->
Agent-based<br>Models<br>Mathematical<br>Ecology<br>Statistical Physics<br>Structure of RNA<br><!-- End of picture text -->

FIG. 2 Collaboration network of scientists working at the Santa Fe Institute (SFI). Edges connect scientists that have coauthored at least one paper. Symbols indicate the research areas of the scientists. Naturally, there are more edges between scholars working on the same area than between scholars working in different areas. Reprinted figure with permission from (Girvan and Newman, 2002). _⃝_ c 2002, by the National Academy of Sciences, USA. 

similar topics on the Web graph, and so on. 

Identifying communities may offer insight on how the network is organised. It allows us to focus on regions having some degree of autonomy within the graph. It helps to classify the vertices, based on their role with respect to 

the communities they belong to. For instance we can distinguish vertices totally embedded within their clusters from vertices at the boundary of the clusters, which may act as brokers between the modules and, in that case, could play a major role both in holding the modules together and in the dynamics of spreading processes across the network. 

Community detection in networks, also called _graph_ or _network clustering_ , is an ill-defined problem though. There is no universal definition of the objects that one should be looking for. Consequently, there are no clearcut guidelines on how to assess the performance of different algorithms and how to compare them with each other. On the one hand, such ambiguity leaves a lot of freedom to propose diverse approaches to the problem, which often depend on the specific research question and (or) the particular system at study. On the other hand, it has introduced a lot of noise into the field, slowing down progress. In particular, it has favoured the diffusion of questionable concepts and convictions, on which a large number of methods are based. 

This work presents a critical analysis of the problem of community detection, intended to practitioners but accessible to readers with basic notions of network science. It is not meant to be an exhaustive survey. The focus is on the general aspects of the problem, especially in the light of recent findings. Also, we discuss some popular classes of algorithms and give advice on their usage. More info on network clustering can be found in several review articles (Chakraborty _et al._ , 2016; Coscia _et al._ , 2011; Fortunato, 2010; Malliaros and Vazirgiannis, 2013; Newman, 2012; Parthasarathy _et al._ , 2011; Porter _et al._ , 2009; Schaeffer, 2007; Xie _et al._ , 2013). 

The contents are organised in three main sections. Section II deals with the concept of community, describing its evolution from the classic subgraph-based notions to the modern statistical interpretation. Next we discuss the critical issue of validation (Section III), emphasising the role of artificial benchmarks, the importance of the choice of partition similarity scores, the conditions under which clusters are detectable, the usefulness of metadata and the structural peculiarities of communities in real networks. Section IV hosts a critical discussion of some popular clustering approaches. It also tackles important general methodological aspects, such as the determination of the number of clusters, which is a necessary input for several techniques, the possibility to generate robust solutions by combining multiple partitions, the main approaches to discover dynamic communities, as well as the assessment of the significance of clusterings. In Section V we indicate where to find useful software. The concluding remarks of Section VI close the work. 

### **II. WHAT ARE COMMUNITIES?** 

### **A. Variables** 

We start with a subgraph _C_ of a graph _G_ . The number of vertices and edges are _n_ , _m_ for _G_ and _nC_ , _mC_ for _C_ , respectively. The adjacency matrix of _G_ is _A_ , its element _Aij_ equals 1 if vertices _i_ and _j_ are neighbours, otherwise it equals 0. We assume that the subgraph is connected because communities usually are<sup>2</sup> . Other types of group structures do not require connectedness (Section II.C). The subgraph is schematically illustrated in Fig. 3. Its 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0003-04.png]

FIG. 3 Schematic picture of a connected subgraph. 

vertices are enclosed by the dashed contour. The magenta dots are the external vertices connected to the subgraph, while the black ones are the remaining vertices of the network. The blue lines indicate the edges connecting the subgraph to the rest of the network. 

The _internal_ and _external_ degree _ki_<sup>_int_</sup> and _ki_<sup>_ext_</sup> of a vertex _i_ of the network with respect to subgraph _C_ are the number of edges connecting _i_ to vertices of _C_ and to the rest of the graph, respectively. Both definitions can be expressed in compact form via the adjacency matrix _A_ : _ki_<sup>_int_</sup> =<sup>�</sup> _j∈C_<sup>_Aij_and</sup><sup>_k_</sup> _i_<sup>_ext_</sup> =<sup>�</sup> _j /∈C_<sup>_Aij_,where</sup> the sums run over all vertices _j_ inside and outside _C_ , respectively. Naturally, the degree _ki_ of _i_ is the sum of _ki_<sup>_int_</sup> and _ki_<sup>_ext_</sup> : _ki_ =<sup>�</sup> _j_<sup>_Aij_.If</sup><sup>_k_</sup> _i_<sup>_ext_</sup> = 0 and _ki_<sup>_int_</sup> _>_ 0 _i_ has neighbours only within _C_ and is an _internal vertex_ of _C_ (dark green dots in the figure). If _ki_<sup>_ext_</sup> _>_ 0 and _ki_<sup>_int_</sup> _>_ 0 _i_ has neighbours outside _C_ and is a _boundary vertex_ of _C_ (bright green dots in the figure). If _ki_<sup>_int_</sup> = 0, instead, the vertex is disjoint from _C_ . The _embeddedness ξi_ is the ratio between the internal degree and the degree of vertex _i_ : _ξi_ = _ki_<sup>_int_</sup> _/ki_ . The larger _ξi_ , the stronger 

> 2 The variables defined in this section hold for any subgraph, connected or not. 

the relationship between the vertex and its community. The _mixing parameter µi_ is the ratio between the external degree and the degree of vertex _i_ : _µi_ = _ki_<sup>_ext_</sup> _/ki_ . By definition, _µi_ = 1 _− ξi_ . 

Now we present a number of variables related to the subgraph as a whole. We distinguish them in three classes. 

The first class comprises measures based on internal connectedness, i. e., on how cohesive the subgraph is. The main variables are: 

- _Internal degree kC_<sup>_int_.Thesumoftheinternalde-</sup> grees of the vertices of _C_ . It equals twice the number _mC_ of internal edges, as each edge contributes two units of degree. In matrix form, _kC_<sup>_int_</sup> =<sup>�</sup> _i,j∈C_<sup>_Aij_.</sup> 

- _Average internal degree kC_<sup>_avg_-</sup><sup>_int_</sup> . Average degree of vertices of _C_ , considering only internal edges: _kC_<sup>_avg−int_</sup> = _kC_<sup>_int/nC_.</sup> 

- _Internal edge density δC_<sup>_int_.Theratiobetweenthe</sup> number of internal edges of _C_ and the number of all possible internal edges: 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0003-15.png]

<!-- Start of picture text -->
δC int = nC ( nkC int C − 1) . (1)<br><!-- End of picture text -->

We remark that _nC_ ( _nC −_ 1) _/_ 2 is the maximum number of internal edges that a simple graph with _nC_ vertices may have<sup>3</sup> . 

The second class includes measures based on external connectedness, i. e., on how embedded the subgraph is in the network or, equivalently, how separated the subgraph is from it. The main variables are: 

- _External degree_ , or _cut_ , _kC_<sup>_ext_.The sum of the exter-</sup> nal degrees of the vertices of _C_ . It gives the number of external edges of the subgraph (blue lines in Fig. 3). In matrix form, _kC_<sup>_ext_</sup> =<sup>�</sup> _i∈C,j /∈C_<sup>_Aij_.</sup> 

- _Average external degree_ , or _expansion_ , _kC_<sup>_avg_-</sup><sup>_ext_</sup> . Average degree of vertices of _C_ , considering only external edges: _kC_<sup>_avg−ext_</sup> = _kC_<sup>_ext/nC_.</sup> 

- _External edge density_ , or _cut ratio_ , _δC_<sup>_ext_.Theratio</sup> between the number of external edges of _C_ and the number of all possible external edges: 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0003-21.png]

<!-- Start of picture text -->
δC ext = nC ( nkC ext  − nC ) . (2)<br><!-- End of picture text -->

Finally, we have hybrid measures, combining internal and external connectedness. Notable examples are: 

- 3 A simple graph has at most one edge running between any pair of vertices and no self-loops, i. e., no edges connecting a vertex to itself. 

||efinition|_j∈C Wij_|_j /∈C Wij_|�<br>_j Wij_|_wint_<br>_i_<br>_wi_|_wext_<br>_i_<br>_wi_|the weight matrix, respectively.|**ks**|l<br>Definition|�<br>_i,j∈C Wij_|_t_<br>_wint_<br>_C_<br>_nC_|_wint_<br>_C_<br>¯<br>_wnC_(_nC−_1)|�<br>_i∈C,j /∈C Wij_|_t_<br>_wext_<br>_C_<br>_nC_|_wext_<br>_C_<br>¯<br>_wnC_(_n−nC_)|�<br>_i∈C,j Wij_|_wC_<br>_nC_|_wext_<br>_C_<br>_wC_|e weight matrix, respectively, _nC_ the number of|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**orks**|ymbol<br>Di|_wint_<br>_i_<br>�|_wext_<br>_i_<br>�|_wi_|_ξw_<br>_i_|_µw_<br>_i_|ency and|**networ**|Symbo|_wint_<br>_C_|_wavg_-_in_<br>_C_|_δint_<br>_w,C_|_wext_<br>_C_|_wavg_-_ex_<br>_C_|_δext_<br>_w,C_|_wC_|_wavg_<br>_C_|_Cw,C_|y and th<br>edges.|
|**Weighted netw**|Name<br>S|Internal strength|External strength|Strength|eighted embeddedness|ighted mixing parameter|ks. _A_ and _W_ are the adjac|**Weighted **|Name|Internal strength|Average internal strength|Internal weight density|External strength|Average external strength|External weight density|Total strength|Average strength|Weighted conductance|and _W_ are the adjacenc<br>age weight of the network|
|**rks**|Definition|�<br>_j∈C Aij_|�<br>_j /∈C Aij_|�<br>_j Aij_|_kint_<br>_i_<br>_ki_<br>W|_kext_<br>_i_<br>_ki_<br>We|eighted networ|**rks**|Definition|�<br>_i,j∈C Aij_|_kint_<br>_C_<br>_nC_|_kint_<br>_C_<br>_nC_(_nC−_1)|�<br>_i∈C,j /∈C Aij_|_kext_<br>_C_<br>_nC_|_kext_<br>_C_<br>_nC_(_n−nC_)|�<br>_i∈C,j Aij_|_kC_<br>_nC_|_kext_<br>_C_<br>_kC_|ed networks. _A_<br>ph, ¯_w_ the aver|
|**d netwo**|Symbol|_kint_<br>_i_|_kext_<br>_i_|_ki_|_ξi_|_µi_|d and w|**d netwo**|Symbol|_kint_<br>_C_|_kavg_-_int_<br>_C_|_δint_<br>_C_|_kext_<br>_C_|_kavg_-_ext_<br>_C_|_δext_<br>_C_|_kC_|_kavg_<br>_C_|_CC_|d weight<br>f the gra|
|**Unweighte**|Name<br>|Internal degree|External degree|Degree|Embeddedness|Mixing parameter|TABLE I Basic vertex community variables, for unweighte|**Unweighte**|Name|Internal degree<br>al|Average internal degree<br>tern|In<br>Internal edge density|External degree<br>al|Average external degree<br>xtern|E<br>External edge density|Total degree<br>l|Average degree<br>Tota|Conductance|TABLE II Basic community variables, for unweighted an<br>vertices of the community, _n_ the total number of vertices o|

- _Total degree_ , or _volume_ , _kC_ . The sum of the degrees of the vertices of _C_ . Naturally, _kC_ = _kC_<sup>_int_</sup> + _kC_<sup>_ext_.</sup> In matrix form, _kC_ =<sup>�</sup> _i∈C,j_<sup>_Aij_.</sup> 

- _Average degree kC_<sup>_avg_.Averagedegreeofverticesof</sup> _C_ : _kC_<sup>_avg_</sup> = _kC/nC_ . 

- _Conductance CC_ . The ratio between the external degree and the total degree of _C_ : 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0005-04.png]

<!-- Start of picture text -->
C<br>CC = kext . (3)<br>kC<br><!-- End of picture text -->

All definitions we have given hold for the case of undirected and unweighted networks. The extension to weighted graphs is straightforward, as it suffices to replace the “number of edges” with the sum of the weights carried by every edge. For instance, the internal degree _kv_<sup>_int_</sup> of a vertex _v_ becomes the _internal strength wv_<sup>_int_,</sup> which is the sum of the weights of the edges joining _v_ with the vertices of subgraph _C_ . For the internal and external edge densities of Eqs. (1) and (2) one would have to replace the numerators with their weighted counterparts and multiply the denominators by the average edge weight _w_ ¯ =<sup>�</sup> _ij_<sup>_Wij/_2</sup><sup>_m_, where</sup><sup>_Wij_is the element of the</sup> _weight matrix_ , indicating the weight of the edge joining vertices _i_ and _j_ ( _Wij_ = 0 if _i_ and _j_ are disconnected) and _m_ the total number of graph edges. In Tables I and II we list all variables we have presented along with their extensions to the case of weighted networks. In directed networks one would have to distinguish between incoming and outgoing edges. Extensions of the metrics are fairly simple to implement, though their usefulness is unclear. 

### **B. Classic view** 

Figure 4 shows how scholars usually envision community structure. The network has three clusters and in each cluster the density of edges is comparatively higher than the density of edges between the clusters. This can be summarised by saying that communities are dense subgraphs which are well separated from each other. This view has been challenged, recently (Jeub _et al._ , 2015; Leskovec _et al._ , 2009), as we shall see in Section III.E. Communities may overlap as well, sharing some of the vertices. For instance, in social networks individuals can belong to different circles at the same time, like family, friends, work colleagues. Figure 5 shows an example of a network with overlapping communities. Communities are typically supposed to be overlapping at their boundaries, as in the figure. Recent results reveal a different picture, though (Yang and Leskovec, 2014) (Section III.E). A subdivision of a network into overlapping communities is called _cover_ and one speaks of _soft clustering_ , as opposed to _hard clustering_ , which deals with divisions into non-overlapping groups, called _partitions_ . The generic term _clustering_ can be used to indicate both types of subdivisions. Covers can be _crisp_ , when shared 

vertices belong to their communities with equal strength, or _fuzzy_ , when the strength of their membership can be different in different clusters<sup>4</sup> . 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0005-09.png]

FIG. 4 Classic view of community structure. Schematic picture of a network with three communities. 

The oldest definitions of community-like objects were proposed by social network analysts and focused on the internal cohesion among vertices of a subgraph (Moody and White, 2003; Scott, 2000; Wasserman and Faust, 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0005-12.png]

FIG. 5 Overlapping communities. A network is divided in four communities, enclosed by the dashed contours. Three of them share boundary vertices, indicated by the blue dots. 

> 4 In the literature the word fuzzy is often used to describe both situations. 

1994). The most popular concept is that of _clique_ (Luce and Perry, 1949). A clique is a _complete graph_ , that is, a subgraph such that each of its vertices is connected to all the others. It is also a maximal subgraph, meaning that it is not included in a larger complete subgraph. In modern network science it is common to call clique any complete graph, not necessarily maximal. Triangles are the simplest cliques. Finding cliques is an **NP** -complete problem (Bomze _et al._ , 1999); a popular technique is the Bron–Kerbosch method (Bron and Kerbosch, 1973). 

The notion of cliques, albeit useful, cannot be considered a good candidate for a community definition. While a clique has the largest possible internal edge density, as all internal edges are present, communities are not complete graphs, in general. Moreover, all vertices have identical role in a clique, while in real network communities some vertices are more important than others, due to their heterogeneous linking patterns. Therefore, in social network analysis the notion has been relaxed, generating the related concepts of _n-cliques_ (Alba, 1973; Luce, 1950), _n-clans_ and _n-clubs_ (Mokken, 1979). Other definitions are based on the idea that a vertex must be adjacent to some minimum number of other vertices in the subgraph. A _k-plex_ is a maximal subgraph in which each vertex is adjacent to all other vertices of the subgraph except at most _k_ of them (Seidman and Foster, 1978). Details on the above definitions can be found in specialised books (Scott, 2000; Wasserman and Faust, 1994). 

For a proper community definition, one should take into account both the internal cohesion of the candidate subgraph and its separation from the rest of the network. A simple idea that has received a great popularity is that a community is a subgraph such that “the number of internal edges is larger than the number of external edges”<sup>5</sup> . This idea has inspired the following definitions. An _LS-set_ (Luccio and Sami, 1969), or _strong community_ (Radicchi _et al._ , 2004), is a subgraph such that the internal degree of each vertex is greater than its external degree. A relaxed condition is that the internal degree of the subgraph exceeds its external degree [ _weak community_ (Radicchi _et al._ , 2004)]<sup>6</sup> . A strong community is also a weak community, while the converse is not generally true. 

A drawback of these definitions is that one separates the subgraph at study from the rest of the network, which is taken as a single object. But the latter can be in turn divided into communities. If a subgraph _C_ is a proper community, it makes sense that each of its vertices is 

> 5 Here we focus on the case of unweighted graphs, extensions of all definitions to the weighted case are immediate. 

> 6 The definition of weak community is the natural implementation of the na¨ıve expectation that there must be more edges inside than outside. However, for a subgraph _C_ to be a weak community it is not necessary that the number of internal edges _mC_ exceeds that of external edges _kC_<sup>_ext_.</sup> Since the internal degree _kC_<sup>_int_</sup> = 2 _mC_ (Section II.A) the actual condition is 2 _mC > kC_<sup>_ext_.</sup> 

more strongly attached to the vertices of _C_ than to the vertices of any other subgraph. This concept, proposed by Hu et al. (Hu _et al._ , 2008), is more in line (though not entirely) with the modern idea of community that we discuss in the following section. It has generated two alternative definitions of strong and weak community. A subgraph _C_ is a strong community if the internal degree of any vertex within _C_ exceeds the internal degree of the vertex within any other subgraph, i. e., the number of edges joining the vertex to those of the subgraph; likewise, a community is weak if its internal degree exceeds the (total) internal degree of its vertices within every other community. A strong (weak) community `a la Radicchi et al. is a strong (weak) community also in the sense of Hu et al.. The opposite is not true, in general (Fig. 6). In particular, a subgraph can be a strong community in the sense of Hu et al. even though all of its vertices have internal degree smaller than their respective external degree. 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0006-08.png]

FIG. 6 Strong and weak communities. The four subgraphs enclosed in the contours are weak communities according to the definitions of Radicchi et al. (Radicchi _et al._ , 2004) and Hu et al. (Hu _et al._ , 2008). They are also strong communities according to Hu et al., as the internal degree of each vertex exceeds the number of edges joining the vertex with the vertices of every other subgraph. However, three of the subgraphs are not strong communities according to Radicchi et al., as some vertices (indicated in blue) have external degree larger than their internal degree (the internal and external edges of these vertices are coloured in yellow and magenta, respectively). 

The above definitions of communities use _extensive_ variables: their value tends to be the larger, the bigger the community (e. g., the internal and external degrees). But there are also variables discounting community size. An example is the internal cluster density _δint_ ( _C_ ) of Eq. (1). One could assume that a subgraph _C_ with _k_ vertices is a cluster if _δint_ ( _C_ ) is larger than a threshold _ξ_ . Setting the size of the subgraph is necessary because otherwise any clique would be among the best possible 

communities, including trivial two-cliques (simple edges) or triangles. 

### **C. Modern view** 

As we have seen in the previous section, traditional definitions of community rely on counting edges (internal, external), in various ways. But what one should be really focusing on is the _probability_ that vertices share edges with a subgraph. The existence of communities implies that vertices interact more strongly with the other members of their community than they do with vertices of the other communities. Consequently, there is a preferential linking pattern between vertices of the same group. This is the reason why edge densities end up being higher within communities than between them. We can formulate that by saying that vertices of the same community have a higher probability to form edges with their partners than with the other vertices. 

Let us suppose that we estimated the edge probabilities between all pairs of vertices, somehow. We can define the groups by means of those probabilities. It is a scenario similar to the classic one we have seen in Section II.B, where we add and compare probabilities, instead of edges. Natural definitions of strong and weak community are: 

- A _strong community_ is a subgraph each of whose vertices has a higher probability to be linked to every vertex of the subgraph than to any other vertex of the graph. 

- A _weak community_ is a subgraph such that the average edge probability of each vertex with the other members of the group exceeds the average edge probability of the vertex with the vertices of any other group<sup>7</sup> . 

The difference between the two definitions is that, in the concept of strong community, the inequality between edge probabilities holds at the level of every pair of vertices, while in the concept of weak community the inequality holds only for averages over groups. Therefore, a strong community is also a weak community, but the opposite is not true, in general. 

Now we can see why the former definitions of strong and weak community (Hu _et al._ , 2008; Radicchi _et al._ , 2004) are not satisfactory. Suppose to have a network with two subgraphs _A_ and _B_ of very different sizes, say with _nA_ and _nB ≫ nA_ vertices (Fig. 7). The network is generated by a model where the edge probability is 

> 7 Since we are comparing average probabilities, which come with a standard error, the definition of weak community should not rely on the simple numeric inequality between the averages, but on the statistical significance of their difference. Significance will be discussed in Section IV.I. 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0007-10.png]

<!-- Start of picture text -->
A B<br>po<br>pin<br>pin<br>po<br><!-- End of picture text -->

FIG. 7 Problems of the classic notions of strong and weak communities. A network is generated by the illustrated model, with two subgraphs _A_ and _B_ and edge probabilities _pin_ between vertices of the subgraphs and _pout < pin_ between vertices of _A_ and _B_ . The red circle is a representative vertex of subgraph _A_ , the smaller blue circle represents the rest of the vertices of _A_ . The subgraphs are both strong and weak communities in the probabilistic sense, but they may be neither strong nor weak communities according to the classic definitions by Radicchi et al. (Radicchi _et al._ , 2004) and Hu et al. (Hu _et al._ , 2008), if _B_ is sufficiently larger than _A_ . 

_pin_ between vertices of the same group and _pout < pin_ for vertices of different groups. The two subgraphs are communities both in the strong and in the weak sense, according to the probability-based definitions above. The expected internal degree of a vertex of _A_ is _kA_<sup>_int_</sup> = _pinnA_ : since there are _nA_ possible internal neighbours<sup>8</sup> . Likewise, the expected external degree of a vertex of _A_ is _kA_<sup>_ext_</sup> = _poutnB_ . The expected internal and external degrees of _A_ are _KA_<sup>_int_</sup> = _pinn_<sup>2</sup> _A_<sup>and</sup><sup>_K_</sup> _A_<sup>_ext_</sup> = _poutnAnB_ . For any two values of _pin_ and _pout < pin_ one can always choose _nB_ sufficiently larger than _nA_ that _kA_<sup>_int_</sup> _< kA_<sup>_ext_,</sup> which also implies that _KA_<sup>_int_</sup> _< KA_<sup>_ext_.</sup> In this setting the subgraphs are neither strong nor weak communities, according to the definitions proposed by Radicchi et al. and Hu et al.. 

How can we compute the edge probabilities between vertices? This is still an ill-defined problem, unless one has a model stating how edges are formed. One can make many hypotheses on the process of edge formation. For instance, if we take social networks, we can assume that the probability that two individuals know each other is a decreasing function of their geographical distance, on average (Liben-Nowell _et al._ , 2005). Each set of assump- 

> 8 The number of possible community neighbours should actually be _nA −_ 1, but for simplicity one allows for the formation of selfedges, from a vertex to itself. Results obtained with and without self-edges are basically undistinguishable, when community sizes are much larger than one. We shall stick to this setup throughout the paper. 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0008-01.png]

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0008-02.png]

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0008-03.png]

<!-- Start of picture text -->
(a) Community structure (b) Disassortative structure<br>(c) Core-periphery structure (d) Random graph<br><!-- End of picture text -->

FIG. 8 Stochastic block model. We show the schematic adjacency matrices of network realisations produced by the model for special choices of the edge probabilities, along with one representative realisation for each case. For simplicity we show the case of two blocks of equal size. Darker blocks indicate higher edge probabilities and consequently a larger density of edges inside the block. Figure 8a illustrates community (or assortative) structure: the probabilities (link densities) are much higher inside the diagonal blocks than elsewhere. Figure 8b shows the opposite situation (disassortative structure). Figure 8c illustrates a core-periphery structure. Figure 8d shows a random graph `a la Erd˝os and R´enyi: all edge probabilities are identical, inside and between the blocks, so there are no actual groups. Adapted figure with permission from (Jeub _et al._ , 2015). _⃝_ c 2015, by the American Physical Society. 

tions defines a model. For our purposes, eligible models should take into account the possible presence of groups of vertices, that behave similarly. 

The most famous model of networks with group structure is the _stochastic block model_ (SBM) (Fienberg and Wasserman, 1981; Holland _et al._ , 1983; Snijders and Nowicki, 1997). Suppose we have a network with _n_ vertices, divided in _q_ groups. The group of vertex _i_ is indicated with the integer label _gi_ = 1 _,_ 2 _, . . . , q_ . The idea of the model is very simple: the probability _P_ ( _i ↔ j_ ) that vertices _i_ and _j_ are connected depends exclusively on their group memberships: _P_ ( _i ↔ j_ ) = _pgigj_ . Therefore, it is identical for any _i_ and _j_ in the same groups. The probabilities _pgigj_ form a _q × q_ symmetric matrix<sup>9</sup> , called the _stochastic block matrix_ . The diagonal elements _pkk_ ( _k_ = 1 _,_ 2 _, . . . , q_ ) of the stochastic block matrix are the probabilities that vertices of block _k_ are neighbours, 

> 9 For directed graphs, the matrix is in general asymmetric. The extension of the stochastic block model to directed graphs is straightforward. Here we focus on undirected graphs. 

whereas the off-diagonal elements give the edge probabilities between different blocks<sup>10</sup> . 

For _pkk > plm, ∀k, l, m_ = 1 _,_ 2 _, . . . , q_ , with _l̸_ = _m_ , we recover community structure, as the probabilities that vertices of the same group are connected exceed the probabilities that vertices of different groups are joined (Fig. 8a). It is also called _assortative structure_ , as it privileges bonds between vertices of the same group. The model is very versatile, though, and can generate various types of group structure. For _pkk < plm, ∀k, l, m_ = 1 _,_ 2 _, . . . , q_ , with _l̸_ = _m_ , we have _disassortative structure_ , as edges are more likely between the blocks than inside them (Fig. 8b). In the special case in which _pkk_ = 0 _, ∀k_ = 1 _,_ 2 _, . . . , q_ we recover _multipartite struc-_ 

> 10 In another definition of SBM the number of edges _ers_ between blocks _r_ and _s_ is fixed ( _r, s_ = 1 _,_ 2 _, . . . , q_ ), instead of the edge probabilities. If _ers ≫_ 1 _, ∀ r, s_ = 1 _,_ 2 _, . . . , q_ the two models are fully equivalent if the edge probabilities _prs_ are chosen such that the expected number of edges running between _r_ and _s_ coincides with _ers_ . 

_ture_ , as there are edges only between the blocks. If _q_ = 2, _p_ 11 _≫ p_ 12 _≫ p_ 22, we have _core-periphery structure_ : the vertices of the first block (core) are relatively well-connected amongst themselves as well as to a peripheral set of vertices that interact very little amongst themselves (Fig. 8c). If all probabilities are equal, _pij_ = _p_ , _∀i, j_ , we recover the classic random graph `a la Erd˝os and R´enyi (Erd¨os and R´enyi, 1959; Erd¨os and R´enyi, 1960) (Fig. 8d). Here any two vertices have identical probability of being connected, hence there is no group structure. This has become a fundamental axiom in community detection, and has inspired some popular techniques like, e. g., modularity optimisation (Newman, 2004b; Newman and Girvan, 2004) (Section IV.F). Random graphs of this type are also useful in the validation of clustering algorithms (Section III.A). 

Alternative community definitions are based on the interplay between network topology and dynamics. Diffusion is the most used dynamics. Random walks are the simplest diffusion processes. A simple random walk is a path such that the vertex reached at step _t_ is a random neighbour of the vertex reached at step _t −_ 1. A random walker would be spending a long time within communities, due to the supposedly low number of routes taking out of them (Delvenne _et al._ , 2010; Rosvall and Bergstrom, 2008; Rosvall _et al._ , 2014). The evolution of random walks does not depend solely on the number or density of edges, in general, but also on the structure and distribution of paths formed by consecutive edges, as paths are the routes that walkers can follow. This means that random walk dynamics relies on _higher-order structures_ than simple edges, in general. Such relationship is even more pronounced when one considers Markov dynamics of second order or higher, in which the probability of reaching a vertex at step _t_ + 1 of the walk does not depend only on where the walker sits at step _t_ , but also on where it was at step _t −_ 1 and possibly earlier (Persson _et al._ , 2016; Rosvall _et al._ , 2014). Indeed, one could formulate the network clustering problem by focusing on higher order structures, like _motifs_ (e. g., triangles) (Arenas _et al._ , 2008a; Benson _et al._ , 2016; Serrour _et al._ , 2011). The advantage is that one can preserve more complex features of the network and its communities, which typically get lost when one uses network models solely based on edge probabilities, like SBMs<sup>11</sup> . The drawback is that calculations become more involved and lengthy. 

Is a definition of community really necessary? Actually not, most techniques to detect communities in networks do not require a precise definition of community. The problem can be attacked from many angles. For instance, one can remove the edges separating the clusters from each other, that can be identified via some partic- 

> 11 Since edges are usually placed independently of each other in SBMs, higher order structures like triangles are usually underrepresented in the model graphs with respect to the actual graph at study. 

ular feature (Girvan and Newman, 2002; Radicchi _et al._ , 2004). But defining clusters beforehand is a useful starting point, that allows one to check the reliability of the final results. 

### **III. VALIDATION** 

In this section we will discuss the crucial issue of validation of clustering algorithms. Validation usually means checking how precisely algorithms can recover the communities in benchmark networks, whose community structure is known. Benchmarks can be computergenerated, according to some model, or actual networks, whose group structure is supposed to be known via nontopological features (metadata). The lack of a universal definition of communities makes the search for benchmarks rather arbitrary, in principle. Nevertheless, the best known artificial benchmarks are based on the modern definition of clusters presented in Section II.C. 

We shall present some popular artificial benchmarks and show that partition similarity measures have to be handled with care. We will see under which conditions communities are detectable by methods, and expose the interplay between topological information and metadata. We will conclude by presenting some recent results on signatures of community structure extracted from real networks. 

### **A. Artificial benchmarks** 

The principle underneath stochastic block models (Section II.C) has inspired many popular benchmark graphs with group structure. Community structure is recovered in the case in which the probability for two vertices to be joined is larger for vertices of the same group than for vertices of different groups (Fig. 8a). For simplicity, let us suppose that there are only two values of the edge probability, _pin_ and _pout < pin_ , for edges within and between communities, respectively. Furthermore, we assume that all communities have identical size _nc_ , so _qnc_ = _n_ , where _q_ is the number of communities. In this version, the model coincides with the _planted l-partition model_ , introduced in the context of graph partitioning<sup>12</sup> (Bui _et al._ , 1987; Condon and Karp, 2001; Dyer and Frieze, 1989). The expected internal and external degrees of a vertex are _⟨kin⟩_ = _pinnc_ and _⟨kout⟩_ = _poutnc_ ( _q −_ 1), 

> 12 Graph partitioning means dividing a graph in subgraphs, such to minimise the number of edges joining the subgraphs to each other. It is related to community detection, as it aims at finding the minimum separation between the parts. However, it usually does not consider how cohesive the parts are (number or density of internal edges), except when special measures are used, like conductance [Eq. (3)]. 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0010-01.png]

FIG. 9 Benchmark of Girvan and Newman. The three networks correspond to realisations of the model for _⟨kout⟩_ = 1 (a), _⟨kout⟩_ = 5 (b) and _⟨kout⟩_ = 8 (c). In (c) the four groups are hardly distinguishable by eye and methods fail to assign many vertices to their groups. Reprinted figure with permission from Ref. (Guimer`a and Amaral, 2005). _⃝_ c 2005, by the Nature Publishing Group. 

respectively, yielding an expected (total) vertex degree _⟨k⟩_ = _⟨kin⟩_ + _⟨kout⟩_ = _pinnc_ + _poutnc_ ( _q −_ 1). 

Girvan and Newman (Girvan and Newman, 2002) set _q_ = 4, _nc_ = 32 (for a total number of vertices _n_ = 128) and fixed the average total degree _⟨k⟩_ to 16. This implies that _pin_ + 3 _pout_ = 1 _/_ 2 and _pin_ and _pout_ are not independent parameters. The benchmark by Girvan and Newman is still the most popular in the literature (Fig. 9). 

Performance plots of clustering algorithms typically have, on the horizontal axis, the expected external degree _⟨kout⟩_ . For low values of _⟨kout⟩_ communities are well separated<sup>13</sup> and most algorithms do a good job at detecting them. By increasing _⟨kout⟩_ , the performance declines. Still, one expects to do better than by assigning memberships to the vertices at random, as long as _pin > pout_ , which means for _⟨kout⟩ <_ 12. In Section III.C we will see that the actual threshold is lower, due to random fluctuations. 

The benchmark by Girvan and Newman, however, is not a good proxy of real networks with community structure. For one thing, all vertices have equal degree, whereas the degree distribution of real networks is usually highly heterogeneous (Albert _et al._ , 1999). In addition, most clustering techniques find skewed distributions of community sizes (Clauset _et al._ , 2004; Danon _et al._ , 2007; Lancichinetti _et al._ , 2010; Newman, 2004a; Palla _et al._ , 2005; Radicchi _et al._ , 2004). For this reason, Lancichinetti, Fortunato and Radicchi proposed the _LFR benchmark_ , having power-law distributions of degree and community size (Lancichinetti _et al._ , 2008) (Fig. 10). 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0010-07.png]

FIG. 10 LFR benchmark. Vertex degree and community size are power-law distributed, to account for the heterogeneity observed in real networks with community structure. 

are set equal to a constant _µ_ , which estimates the quality of the partition<sup>14</sup> . LFR benchmark networks are built 

The mixing parameters _µi_ of the vertices (Section II.A) 

> 13 They are also more cohesive internally, since _⟨kin⟩_ is higher, to keep the total degree constant. 

> 14 The parameter _µ_ is actually only the average of the mixing parameter over all vertices. In fact, since degrees are integer, it is impossible to tune them such to have exactly the same value of _µ_ for each vertex, and keep the constraint on the degree distribution at the same time. 

by joining stubs at random, once one has established which stubs are internal and which ones are external with respect to the community of the vertex attached to the stubs. In this respect, it is basically a configuration model (Bollob´as, 1980; Molloy and Reed, 1995) with built-in communities. 

Clearly, when _µ_ is low, clusters are better separated from each other, and easier to detect. When _µ_ grows, performance starts to decline. But for which range of _µ_ can we expect a performance better than random guessing? Let us suppose that the group structure is detectable for _µ ∈_ [0 _, µc_ ]. The upper limit _µc_ should be such that the network is random for _µ_ = _µc_ . The network is random when stubs are combined at random, without distinguishing between internal and external stubs, which yields the standard configuration model. There the expected number of edges between two vertices with degrees _ki_ and _kj_ is _kikj/_ (2 _m_ ), _m_ being the total number of network edges. Let us focus on a generic vertex _i_ , belonging to community _C_ . We denote with _KC_ and _K_ ˜ _C_ the sum of the degrees of the vertices inside and outside _C_ , respectively. Clearly _KC_ + _K_<sup>˜</sup> _C_ = 2 _m_ . In a random graph built with the configuration model, vertex = _i_ would have an expected internal degree<sup>15</sup> _ki_<sup>_int_-</sup><sup>_rand_</sup> _ki_ ( _KC − ki_ ) _/_ (2 _m_ ) _≈ kiKC/_ (2 _m_ ) and an expected external degree _ki_<sup>_ext_-</sup><sup>_rand_</sup> = _kiK_<sup>˜</sup> _C/_ (2 _m_ ). Since, by construction, _ki_<sup>_int_</sup> = (1 _− µ_ ) _ki_ and _ki_<sup>_ext_</sup> = _µki_ , the community _C_ is not real when _ki_<sup>_ext_</sup> = _ki_<sup>_ext_-</sup><sup>_rand_</sup> and _ki_<sup>_int_</sup> = _ki_<sup>_int_-</sup><sup>_rand_</sup> , which implies _µ_ = _µC_ = _K_<sup>˜</sup> _C/_ (2 _m_ ) = 1 _− KC/_ (2 _m_ ). We see that _KC_ depends on the community _C_ : the larger the community, the lower the threshold is. Therefore, not all clusters are detectable at the same time, in general. For this to happen, _µ_ must be lower than the minimum of _µC_ over all communities: _µ ≤ µc_ = min _C µC_ . If communities are all much smaller than the network as a whole, _KC/_ (2 _m_ ) _≈_ 0 and _µc_ could get very close to the upper limit 1 of the variable _µ_ . However, it is possible that the actual threshold is lower than _µc_ , due to the perturbations of the group structure induced by random fluctuations (Section III.C). Anyway, in most cases the threshold is going to be quite a bit higher than 1 _/_ 2, the value which is mistakenly considered as the threshold by some scholars. 

The LFR benchmark turns out to be a special version of the recently introduced degree-corrected stochastic block model (Karrer and Newman, 2011), with the degree and the block size distributed according to truncated power laws<sup>16</sup> . 

The LFR benchmark has been extended to directed 

> 15 The approximation is justified when the community is large enough that _KC ≫ ki_ . 

> 16 In fact, the correspondence is exact for a slightly different parametrisation of the benchmark, introduced in (Peixoto, 2014). In this version of the model, instead of the mixing parameter _µ_ , which is local, a global parameter _c_ is used, estimating how strong the community structure is. 

and weighted networks with overlapping communities (Lancichinetti and Fortunato, 2009). The extensions to directed and weighted graphs are rather straightforward. Overlaps are obtained by assigning each vertex to a number of clusters and distributing its internal edges equally among them<sup>17</sup> . Recently, another benchmark with overlapping communities has been introduced by Ball, Karrer and Newman (Ball _et al._ , 2011). It consists of two clusters _A_ and _B_ , with overlap _C_ . Vertices in the non-overlapping subsets _A − C_ and _B − C_ set edges only between each other, while vertices in _C_ are connected to vertices of both _A_ and _B_ . The expected degree of all vertices is set equal to _⟨k⟩_ . The authors considered various settings, by tuning _⟨k⟩_ , the size of the overlap and the sizes of _A_ and _B_ , which may be uneven. However, the fact that all vertices have equal degree (on average) makes the model less realistic and flexible than the LFR benchmark. 

Following the increasing availability of evolving timestamped network data sets, the analysis and modelling of temporal networks have received a lot of attention lately (Holme and Saram¨aki, 2012). In particular, scholars have started to deal with the problem of detecting evolving communities (Section IV.H). A benchmark designed to model dynamic communities was proposed by Granell et al. (Granell _et al._ , 2015). It is based on the planted _l_ -partition model, just like the benchmark of Girvan and Newman, where _pin_ and _pout < pin_ are the edge probabilities within communities and between communities, respectively. Communities may grow and shrink (Fig. 11a), they may merge with each other or split into smaller clusters (Fig. 11b), or do all of the above (Fig. 11c). The dynamics unfold such that at each time the subgraphs are proper communities in the probabilistic sense discussed in Section II.C. In the mergesplit dynamics, clusters actually merge before the intercommunity edge probability _pout_ reaches the value _pin_ of the intra-community edge probability, due to random fluctuations (Section III.C). 

In Section II.C we have shown why random graphs cannot have a meaningful group structure<sup>18</sup> . That means that they can be employed as _null benchmarks_ , to test whether algorithms are capable to recognise the absence of groups. Many methods find non-trivial communities in such random networks, so they fail the test. We strongly encourage doing this type of exam on new algorithms (Lancichinetti and Fortunato, 2009). 

> 17 A better way to do it would be taking into account the size of the communities the vertex is assigned to, and divide the edges proportionally to the (total) degrees of the communities. 

> 18 Here we refer to random graphs where the edge probabilities do not depend on their membership in groups. Examples are Erd˝os and R´enyi random graphs, the configuration model, etc.. 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0012-01.png]

<!-- Start of picture text -->
(a) Grow / Shrink<br>t=0 t=τ/4 t=τ/2 t=3τ/4 t=τ<br>(b) Merge / Split<br>t=0 t=τ/2 t=τ<br>(c) Mixed<br>t=0 t=τ/4 t=τ/2 t=3τ/4 t=τ<br><!-- End of picture text -->

FIG. 11 Dynamic benchmark. (a) Grow-Shrink benchmark. Starting from two communities of equal size, vertices move from one cluster to the other and back. (b) Merge-Split benchmark. It starts with two communities, edges are added until there is one community with uniform link density (merge), then the process is reversed, leading to a fragmentation into two equal-sized clusters. (c) Mixed benchmark. There are four communities: the upper pair undergoes the grow-shrink dynamics of (a), the lower pair the merge-split dynamics of (b). All processes are periodic with period _τ_ . Reprinted figure with permission from (Granell _et al._ , 2015). _⃝_ c 2015, by the American Physical Society. 

### **B. Partition similarity measures** 

The accuracy of clustering techniques depends on their ability to detect the clusters of networks, whose community structure is known. That means that the partition detected by the method(s) has to match closely the planted partition of the network. How can the similarity of partitions be computed? This is an important problem, with no unique solution. In this section we discuss some issues about partition similarity measures. More information can be found in (Meil˘a, 2007), (Fortunato, 2010) and (Traud _et al._ , 2011). 

Let us consider two partitions _X_ = ( _X_ 1 _, X_ 2 _, ..., XqX_ ) and _Y_ = ( _Y_ 1 _, Y_ 2 _, ..., YqY_ ) of a network _G_ , with _qX_ and _qY_ clusters, respectively. Let _n_ be the total number of vertices, _n_<sup>_X_</sup> _i_<sup>and</sup><sup>_nY_</sup> _j_<sup>the number of vertices in clusters</sup><sup>_Xi_</sup> and _Yj_ and _nij_ the number of vertices shared by clusters _Xi_ and _Yj_ : _nij_ = _|Xi_ � _Yj|_ . The _qX × qY_ matrix _NXY_ whose entries are the overlaps _nij_ is called _confusion ma-_ 

_trix_ , _association matrix_ or _contingency table_ . 

Most similarity measures can be divided in three categories: measures based on _pair counting_ , _cluster matching_ and _information theory_ . 

Pair counting means computing the number of pairs of vertices which are classified in the same (different) clusters in the two partitions. Let _a_ 11 indicate the number of pairs of vertices which are in the same community in both partitions, _a_ 01 ( _a_ 10) the number of pairs of elements which are in the same community in _X_ ( _Y_ ) and in different communities in _Y_ ( _X_ ) and _a_ 00 the number of pairs of vertices that are in different communities in both partitions. Several measures can be defined by combining the above numbers in various ways. A famous example is the _Rand index_ (Rand, 1971) 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0012-09.png]

<!-- Start of picture text -->
a 11 +  a 00<br>R ( X , Y ) = , (4)<br>a 11 +  a 01 +  a 10 +  a 00<br><!-- End of picture text -->

which is the ratio of the number of vertex pairs correctly classified in both partitions (i. e. either in the same or in different clusters), by the total number of pairs. Another notable option is the _Jaccard index_ (Ben-Hur _et al._ , 2001), 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0012-11.png]

<!-- Start of picture text -->
a 11<br>J ( X , Y ) = , (5)<br>a 11 +  a 01 +  a 10<br><!-- End of picture text -->

which is the ratio of the number of vertex pairs classified in the same cluster in both partitions, by the number of vertex pairs classified in the same cluster in at least one partition. The Jaccard index varies over a broader range than the Rand index, due to the dominance of _a_ 00 in _R_ ( _X , Y_ ), which typically confines the Rand index to a small interval slightly below 1. Both measures lie between 0 and 1. 

If we denote with _XC_ and _YC_ the sets of vertex pairs with are members of the same community in partitions _X_ and _Y_ , respectively, the Jaccard index is just the ratio between the intersection and the union of _XC_ and _YC_ . Such concept can be used as well to determine the similarity between two clusters _A_ and _B_ 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0012-14.png]

<!-- Start of picture text -->
JAB = |A � B| (6)<br>|A � B| .<br><!-- End of picture text -->

The score _JAB_ is also called Jaccard index and is the most general definition of the score, for any two sets _A_ and _B_ (Jaccard, 1901). Measuring the similarity between communities is very important to determine, given different partitions, which cluster of a partition corresponds to which cluster(s) of the other(s). For instance, the cluster _Yj_ of _Y_ corresponding to cluster _Xi_ of _Y_ is the one maximising the similarity between _Xi_ and _Yj_ , e. g., _JXiYj_ . This strategy is also used to track down the evolution of communities in temporal networks (Lancichinetti and Fortunato, 2012; Palla _et al._ , 2007). 

The Rand and the Jaccard indices, as defined in Eqs. (5) and (6), have the disturbing feature that they do not take values in the entire range [0 _,_ 1]. For this reason, 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0013-01.png]

<!-- Start of picture text -->
C C' C''<br><!-- End of picture text -->

FIG. 12 Partition similarity measures based on cluster matching. There are three partitions in three clusters: _C_ , _C_<sup>_′_</sup> and _C_<sup>_′′_</sup> . The clusters include all elements of columns 1 _−_ 2, 3 _−_ 4 and 5 _−_ 6, which for _C_ are labelled in black, grey and white, respectively. Partition _C_<sup>_′_</sup> is obtained from _C_ by reassigning the same fraction of elements from one cluster to the next, while _C_<sup>_′′_</sup> is derived from _C_ by reassigning the same fraction of elements from each cluster equally between the other clusters. From cluster matching scores one concludes that _C_<sup>_′_</sup> and _C_<sup>_′′_</sup> are equally similar to _C_ , while intuition suggests that _C_<sup>_′_</sup> is closer to _C_ than _C_<sup>_′′_</sup> . Adapted figure with permission from (Meil˘a, 2007). _⃝_ c 2007, by Elsevier. 

adjusted versions of both indices exist, in that a baseline is introduced, yielding the expected values of the score for all pairs of partitions _X_<sup>˜</sup> and _Y_<sup>˜</sup> obtained by randomly assigning vertices to clusters such that _X_<sup>˜</sup> and _Y_<sup>˜</sup> have the same number of clusters and the same size for all clusters of _X_ and _Y_ , respectively (Hubert and Arabie, 1985). The baseline is subtracted from the unadjusted version, and the result is divided by the range of this difference, yielding 1 for identical partitions and 0 as expected value for independent partitions. But there are problems with these definitions as well. The null model used to compute the baseline relies on the assumption that the communities of the independent partitions have the same number of vertices as in the partitions whose similarity is to be compared. But such assumption usually does not hold, in practical instances, as algorithms sometimes need the number of communities as input, but they never impose any constraint on the cluster sizes. Adjusted indices have also the disadvantage of nonlocality (Meil˘a, 2005): the similarity between partitions differing only in one region of the network depends on how the remainder of the network is subdivided. Moreover, the adjusted scores can take negative values, when the unadjusted similarity lies below the baseline. 

A better option is to use _standardised indices_ (Brennan and Light, 1974): for a given score _Si_ the value of the null model term _µi_ is computed along with its standard deviation _σi_ over many different randomisations of the partitions _X_ and _Y_ . By computing the _z_ -score 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0013-05.png]

<!-- Start of picture text -->
zi = Si − µi , (7)<br>σi<br><!-- End of picture text -->

we can see how non-random the measured similarity score is, and assess its significance. It can be shown that the _z_ - scores for the Jaccard, Rand and Adjusted Rand indices coincide (Traud _et al._ , 2011), so the measures are sta- 

tistically equivalent. Since the actual values _Si_ of these indices differ for the same pair of partitions, in general, we conclude that the magnitudes of the scores may give a wrong perception about the effective similarity. 

Cluster matching aims at establishing a correspondence between pairs of clusters of different partitions based on the size of their overlap. A popular measure is the _fraction of correctly detected vertices_ , introduced by Girvan and Newman (Girvan and Newman, 2002). A vertex is correctly classified if it is in the same cluster as at least half of the other vertices in its cluster in the planted partition. If the detected partition has clusters given by the merger of two or more groups of the planted partition, all vertices of those clusters are considered incorrectly classified. The number of correctly classified vertices is then divided by the number _n_ of vertices of the graph, yielding a number between 0 and 1. The recipe to label vertices as correctly or incorrectly classified is somewhat arbitrary. The fraction of correctly detected vertices is similar to 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0013-09.png]

<!-- Start of picture text -->
H ( X , Y ) = n 1 � nkk′, (8)<br>k ′ =match( k )<br><!-- End of picture text -->

where _k_<sup>_′_</sup> is the index of the best match _Yk′_ of cluster _Xk_ (Meil˘a and Heckerman, 2001). A common problem of this type of measures is that partitions whose clusters have the same overlap would have the same similarity, regardless of what happens to the parts of the communities which are unmatched. The situation is illustrated schematically in Fig. 12. Partitions _C_<sup>_′_</sup> and _C_<sup>_′′_</sup> are obtained from _C_ by reassigning the same fraction of their elements to the other clusters. Their overlaps with _C_ are identical and so are the corresponding similarity scores. However, in partition _C_<sup>_′′_</sup> the unmatched parts of the clusters are more scrambled than in _C_<sup>_′_</sup> , which should be re- 

flected in a lower similarity score. 

Similarity can be also estimated by computing, given a partition, the additional amount of information that one needs to have to infer the other partition. If partitions are similar, little information is needed to go from one to the other. Such extra information can be used as a measure of dissimilarity. To evaluate the Shannon information content (Mackay, 2003) of a partition, we start from the community assignments _{xi}_ and _{yi}_ , where _xi_ and _yi_ indicate the cluster labels of vertex _i_ in partition _X_ and _Y_ , respectively. The labels _x_ and _y_ are the values of two random variables _X_ and _Y_ , with joint distribution _P_ ( _x, y_ ) = _P_ ( _X_ = _x, Y_ = _y_ ) = _nxy/n_ , so that _P_ ( _x_ ) = _P_ ( _X_ = _x_ ) = _n_<sup>_X_</sup> _x_<sup>_/n_and</sup><sup>_P_(</sup><sup>_y_)=</sup><sup>_P_(</sup><sup>_Y_=</sup> _y_ ) = _n_<sup>_Y_</sup> _y_<sup>_/n_.</sup> The _mutual information I_ ( _X, Y_ ) of two random variables is _I_ ( _X, Y_ ) = _H_ ( _X_ ) _− H_ ( _X|Y_ ), where _H_ ( _X_ ) = _−_<sup>�</sup> _x_<sup>_P_(</sup><sup>_x_) log</sup><sup>_P_(</sup><sup>_x_)istheShannonentropyof</sup> _X_ and _H_ ( _X|Y_ ) = _−_<sup>�</sup> _x,y_<sup>_P_(</sup><sup>_x, y_) log</sup><sup>_P_(</sup><sup>_x|y_) is the condi-</sup> tional entropy of _X_ given _Y_ . The mutual information is not ideal as a similarity measure: for a given partition _X_ , all partitions derived from _X_ by splitting (some of) its clusters would all have the same mutual information with _X_ , even though they could be very different from each other. In this case the mutual information equals the entropy _H_ ( _X_ ), because the conditional entropy is zero. It is then necessary to introduce an explicit dependence on the other partition, that persists even in those special cases. This has been achieved by introducing the _normalized mutual information_ (NMI), obtained by dividing the mutual information by the arithmetic average<sup>19</sup> of the entropies of _X_ and _Y_ (Fred and Jain, 2003) 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0014-03.png]

<!-- Start of picture text -->
2 I ( X, Y )<br>Inorm ( X , Y ) = (9)<br>H ( X ) +  H ( Y  ) .<br><!-- End of picture text -->

The NMI equals 1 if and only if the partitions are identical, whereas it has an expected value of 0 if they are independent. Since the first thorough comparative analysis of clustering algorithms (Danon _et al._ , 2005), the NMI has been regularly used to compute the similarity of partitions in the literature. However, the measure is sensitive to the number of clusters _qY_ of the detected partition, and may attain larger values the larger _qY_ , even though more refined partitions are not necessarily closer to the planted one. This may give wrong perceptions about the relative performance of algorithms (Zhang, 2015). 

A more promising measure, proposed by Meil˘a (Meil˘a, 2007) is the _variation of information_ (VI) 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0014-06.png]

<!-- Start of picture text -->
V  ( X , Y ) =  H ( X|Y  ) +  H ( Y |X ) . (10)<br><!-- End of picture text -->

The VI defines a metric in the space of partitions as it has the properties of distance (non-negativity, symmetry 

> 19 Strehl and Ghosh introduced an earlier definition of NMI, where the mutual information is divided by the geometric average of the entropies (Strehl and Ghosh, 2002). Alternatively, one could normalise by the larger of the entropies _H_ ( _X_ ) and _H_ ( _Y_ ) (Esquivel and Rosvall, 2012; McDaid _et al._ , 2011). 

and triangle inequality). It is a local measure: the VI of partitions differing only in a small portion of a graph depends on the differences of the clusters in that region, and not on how the rest of the graph is subdivided. The maximum value of the VI is log _n_ , which implies that the scores of an algorithm on graphs of different sizes cannot be compared with each other, in principle. One could divide _V_ ( _X , Y_ ) by log _n_ (Karrer _et al._ , 2008), to force the score to be in the range [0 _,_ 1], but the actual span of values of the measure depends on the number of clusters of the partitions. In fact, if the maximum number of communities is _q_<sup>_⋆_</sup> , with _q_<sup>_⋆_</sup> _≤_<sup>_~~√~~_</sup> _<u>n</u>_ <u>,</u> _V_ ( _X , Y_ ) _≤_ 2 log _q_<sup>_⋆_</sup> . Consequently, in those cases where it is reasonable to set an upper bound on the number of clusters of the partitions, the similarities between planted and detected partitions on different graphs become comparable, and it is possible to assess both the performance of an algorithm and to compare algorithms across different benchmark graphs. We stress, however, that the measure may not be suitable when the partitions to be compared are very dissimilar from each other (Traud _et al._ , 2011) and that it shows unintuitive behaviour in particular instances (Delling _et al._ , 2006). 

So far we discussed of comparing partitions. What about covers? Extensions of the measures we have presented to the case of overlapping communities are usually not straightforward. The _Omega index_ (Collins and Dent, 1988) is an extension of the Adjusted Rand index (Hubert and Arabie, 1985). Let _X_ and _Y_ be covers of the same graph to be compared. We denote with _ajj_ the number of pairs of vertices occurring together in exactly _j_ communities in both covers. It is a natural generalisation of the variables _a_ 00 and _a_ 11 we have seen above, where _j_ can also be larger than 1 since a pair of vertices can now belong simultaneously to multiple communities. The variable 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0014-11.png]

<!-- Start of picture text -->
2<br>o ( X , Y ) = � ajj (11)<br>n ( n − 1)<br>j<br><!-- End of picture text -->

is the fraction of pairs of vertices belonging to the same number of communities in both covers (including the case _j_ = 0, which refers to the pairs not being in any community together). The Omega index is defined as 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0014-13.png]

<!-- Start of picture text -->
Ω( X , Y ) = o ( X , Y )  − oe ( X , Y ) , (12)<br>1  − oe ( X , Y )<br><!-- End of picture text -->

where _oe_ ( _X , Y_ ) is the expected value of _o_ ( _X , Y_ ) according to the null model discussed earlier, in which vertex labels are randomly reshuffled such to generate covers with the same number and size of the communities. 

The NMI has also been extended to covers by Lancichinetti, Fortunato and Kert´esz (Lancichinetti _et al._ , 2009). The definition is non-trivial: the community assignments of a cover are expressed by a vectorial random variable, as each vertex may belong to multiple clusters at the same time. The measure overestimates the similarity of two covers, in special situations, where intuition suggests much lower values. The problem can be 

solved by using an alternative normalisation, as shown in (McDaid _et al._ , 2011). Unfortunately neither the definition by Lancichinetti, Fortunato and Kert´esz nor the one by McDaid, Greene and Hurley are proper extensions of the NMI, as they do not coincide with the classic definition of Eq. (9) when partitions in non-overlapping clusters are compared. However, the differences are typically small, and one can rely on them in practice. Esquivel and Rosvall have proposed an actual extension (Esquivel and Rosvall, 2012). Following the comparative analysis performed in (Lancichinetti and Fortunato, 2009), the NMI by Lancichinetti, Fortunato and Kert´esz has been regularly used in the literature, also in the case of regular partitions, without overlapping communities<sup>20</sup> . 

If covers are fuzzy (Section II.B), the similarity measures above cannot be used, as they do not take into account the degree of membership of vertices in the communities they belong to. A suitable option is the _Fuzzy Rand index_ (H¨ullermeier and Rifqi, 2009), which is an extension of the Adjusted Rand index. Both the Fuzzy Rand index and the Omega index coincide with the Adjusted Rand index when communities do not overlap. 

For temporal networks, a na¨ıve approach would be comparing partitions (or covers) corresponding to configurations of the system in the same time window, and to see how this score varies across different time windows. However, this does not tell if the clusters are evolving in the same way, as there would be no connection between clusterings at different times. A sensible approach is comparing sequences of clusterings, by building a confusion matrix that takes into account multiple snapshots. This strategy allows one to define dynamic versions of various indices, like the NMI and the VI (Granell _et al._ , 2015). 

In conclusion, while there is no clear-cut criterion to establish which similarity measure is best, we recommend to use measures based on information theory. In particular, the VI seems to have more potential than others, for the reasons we explained, modulo the caveats in Refs. (Delling _et al._ , 2006; Traud _et al._ , 2011). There are currently no extensions of the VI to handle the comparison of covers, but it would not be difficult to engineer one, e. g., by following a similar procedure as in (Lancichinetti _et al._ , 2009; McDaid _et al._ , 2011), though this might cost the sacrifice of some of its nice features. 

One should keep in mind that the choice of one similarity index or another is a sensitive one, and warped conclusions may be drawn when different measures are adopted. In Fig. 13 we show the accuracy of two algorithms on the LFR benchmark (Section III.A): _Ganxis_ , a method based on label propagation (Xie and Szymanski, 2012) and _LinkCommunities_ , a method based on grouping edges instead of vertices (Ahn _et al._ , 2010) (Section IV.D). The accuracy is estimated with the NMI 

> 20 Recently the NMI has been extended to handle the comparison of hierarchical partitions as well (Perotti _et al._ , 2015). 

by Lancichinetti, Fortunato and Kert´esz (Lancichinetti _et al._ , 2009) (left diagram) and with the Omega index [Eq. (12)] (right diagram). From the left plot one would think that Ganxis clearly outperforms LinkCommunities, whereas from the right plot Ganxis still prevails for _µ_ until about 0 _._ 5 (though the curves are closer to each other than in the NMI plot) and LinkCommunities is better for larger values of _µ_ . 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0015-08.png]

<!-- Start of picture text -->
1.0 1.0<br>Ganxis<br>0.8 0.8 LinkCommunities<br>0.6 0.6<br>0.4 0.4<br>0.2 0.2<br>0.0 0.0<br>0.2 0.4 0.6 0.8 0.2 0.4 0.6 0.8<br>Mixing parameter µ Mixing parameter µ<br>NMI<br>Omega<br><!-- End of picture text -->

FIG. 13 Importance of choice of partition similarity measures. The plots show the comparison between the planted partition of LFR benchmark graphs and the ones found by two algorithms: _Ganxis_ and _LinkCommunities_ . In the left diagram similarity was computed with the NMI, in the right one with the Omega index. The performances of the algorithms appear much closer when the Omega index is used. The LFR benchmark graphs used in the analysis have 1 000 vertices, average degree 15, maximum degree 50, exponents 2 and 1 for the degree and community size distributions and range [10 _,_ 50] for the community size. 

### **C. Detectability** 

In validation procedures one assumes that, if the network has clusters, there must be a way to identify them. Therefore, if we do not manage, we have to blame the specific clustering method(s) adopted. But are we certain that clusters are always detectable? 

Most networks of interest are _sparse_ , i. e., their average degree is much smaller than the number of vertices. This means that the number of edges of the graph is much smaller than the number of possible edges _n_ ( _n −_ 1) _/_ 2. A more precise way to formulate this is by saying that a graph is sparse when, in the limit of infinite size, the average degree of the graph remains finite. A number of analytical calculations can be carried out by using network sparsity. Many algorithms for community detection only work on sparse graphs. 

On the other hand, sparsity can also give troubles. Due to the very low density of edges, small amounts of noise could perturb considerably the structure of the system. For instance, random fluctuations in sparse graphs could trick algorithms into finding groups that do not really exist (Section IV.I). Likewise, they could make actual groups undetectable. Let us consider the simplest version of the assortative stochastic block model, which matches the planted partition model (Section III.A). There are _q_ communities of the same size _n/q_ , and only two values for 

the edge probability: _pin_ for pairs of vertices in the same group and _pout_ for pairs of vertices in different groups. Since the graphs are sparse, _pin_ and _pout_ vanish in the limit of infinite graph size. So we shall use the expected internal and external degrees _⟨kin⟩_ = _npin/q_ and _⟨kout⟩_ = _npout_ ( _q −_ 1) _/q_ , which stay constant in that limit. By construction, the groups are communities so long as _pin > pout_ or, equivalently, for _⟨kin⟩ > ⟨kout⟩/_ ( _q −_ 1). But that does not mean that they are always detectable. 

In principle, dealing with the issue of detectability involves examining all conceivable clustering techniques, which is clearly impossible. Fortunately, it is not necessary, because we know what model has generated the communities of the graphs we are considering. The most effective technique to infer the groups is then fitting the stochastic block model on the data ( _a posteriori block modelling_ ). This can be done via the maximum likelihood method (Gelman _et al._ , 2014). In recent work (Decelle _et al._ , 2011), Decelle et al. have shown that, in the limit of infinite graph size, the partition obtained this way is correlated with the planted partition whenever 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0016-03.png]

<!-- Start of picture text -->
⟨kin⟩− ⟨kout⟩ � ⟨kin⟩ +  ⟨kout⟩, (13)<br>q − 1 ><br><!-- End of picture text -->

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0016-04.png]

<!-- Start of picture text -->
1.00<br>0.75<br>Louvain<br>0.50 OSLOM<br>Infomap<br>0.25<br>0.00<br>0 2 4 6 8 10 12 14<br>Average external degree  < kout ><br>detected vertices<br>Fraction of correctly<br><!-- End of picture text -->

FIG. 14 Detectability of communities. Performances of three popular algorithms on the benchmark by Girvan and Newman. The dotted vertical line at _⟨kout⟩_ = 8 indicates the threshold corresponding to the concept of strong community ´a la Radicchi et al., the dashed line at _⟨kout⟩_ = 12 the threshold according to the probability-based definition of strong community we have given in Section II.C. The baseline of random assignment is 1 _/_ 4 (horizontal dashed line). All algorithms do not do better than random assignment already before _⟨kout⟩_ = 12. The theoretical detectability limit is at _⟨kout⟩_ = 9, in the limit of groups of infinite size. 

which implies 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0016-07.png]

<!-- Start of picture text -->
⟨kin⟩ > ⟨kout⟩ 1 + 1 + 4 q⟨kout⟩ . (14)<br>q − 1 + 2 1 � � q − 1 �<br><!-- End of picture text -->

So, given a value of _⟨kout⟩_ , when _⟨kin⟩_ is in the range � _<u>⟨kqout−</u>_ 1 _<u>⟩</u>_<sup>_,_</sup><sup>_<u>⟨k</u>_</sup> _q_<sup>_out_</sup> _−_ 1<sup>_<u>⟩</u>_+</sup><sup><u>1</u></sup> 2 �1 + ~~�~~ 1 +<sup>4</sup><sup>_<u>q</u>_</sup> _q_<sup>_<u>⟨k</u>_</sup> _−_<sup>_out_</sup> 1<sup>_<u>⟩</u>_</sup> <u>��</u> the probability _pc_ of classifying a vertex correctly is not larger than the probability 1 _/q_ of assigning the vertex to a randomly chosen group, although the groups are communities, according to the model. We stress that this result only holds when the graphs are sparse: if _pin_ and _pout_ remain non-zero in the large-n limit (dense graph), the classic detectability threshold _pin > pout_ is correct. 

A fortiori, no clustering technique can detect the clusters better than random assignment when the inference of the model parameters fails to do so. If communities are searched via the spectral optimisation of NewmanGirvan’s modularity (Newman, 2006), one obtains the same threshold of Eq. (14) (Nadakuditi and Newman, 2012), provided the network is not too sparse. 

For the benchmark of Girvan and Newman (Section III.A) (Girvan and Newman, 2002) it has long been unclear where the actual detectability limit sits. GirvanNewman benchmark graphs are not infinite, their size being set to 128, so there is no proper detectability transition, but rather a smooth crossover from a regime in which clusters are frequently detectable to a regime where they are frequently undetectable. For this reason there cannot be a sharp threshold separating the two regimes. Still it is useful to have an idea of where the pattern changes. In the following we shall still use the 

term threshold to refer to the crossover point. In the beginning, scholars thought that clusters are detectable as long as they satisfy the definition of strong community by Radicchi et al. (Radicchi _et al._ , 2004) (Section II.B), i. e., as long as the expected internal degree exceeds the expected external degree, yielding a threshold _⟨kin⟩_ = _⟨kout⟩_ (Girvan and Newman, 2002). Since the expected total degree of a vertex is set to 16, communities are detectable as long as _⟨kout⟩ < kd_<sup>_strong_</sup> = 8. It soon became obvious that the actual threshold should be the one of the “modern” definition of community we have presented in Section II.C, according to which the condition<sup>21</sup> is _pin > pout_ , that is _⟨kout⟩ < kd_<sup>_standard_</sup> = 12. However, numerical calculations reveal that algorithms tend to fail long before that limit. From Eq. (14) we see that for the case of four infinite clusters and total expected degree _⟨ktot⟩_ = 16, the theoretical detectability limit is _kd_<sup>_theor_</sup> = 9. In Fig. 14 we see the performance on the benchmark of three well-known algorithms: Louvain (Blondel _et al._ , 2008), a greedy optimisation technique of Newman–Girvan modularity (Newman and Girvan, 2004) (Section IV.F); Infomap, which is based on random walk dynamics (Rosvall and Bergstrom, 2008) (Section IV.G); OSLOM, that searches for clusters via a local optimisation of a significance score (Lancichinetti _et al._ , 2011). The accuracy is estimated via the fraction of correctly detected vertices (Section III.B). The 

> 21 In the setting of the Girvan-Newman benchmark, where edge probabilities are identical for all vertices, the strong and weak definitions we presented in Section II.C coincide. 

three thresholds _kd_<sup>_strong_</sup> , _kd_<sup>_standard_</sup> and _kd_<sup>_theor_</sup> are represented by vertical lines. The performance of all methods becomes comparable with random assignment well before _kd_<sup>_standard_</sup> . The theoretical limit _kd_<sup>_theor_</sup> appears to be compatible with the performance curves. 

Graph sparsity is a necessary condition for clusters to become undetectable, but it is not sufficient. The symmetry of the model we have considered plays a major role too. Clusters have equal size and vertices have equal degree. This helps to “confuse” algorithms. If communities have unequal sizes and the degree of vertices are correlated with the size of their communities, so that vertices have larger degree, the bigger their clusters, community detection becomes easier, as the degrees can be used as proxy for group membership. In this case, the nontrivial detectability limit disappears when there are four clusters or fewer, while it persists up to a given extent of group size inequality when there are more than four clusters (Zhang _et al._ , 2016). Other types of block structure, like core-periphery, do not suffer from detectability issues (Zhang _et al._ , 2015). 

LFR benchmark graphs are more complex models than the one studied in (Zhang _et al._ , 2016) and it is not clear whether there is a non-trivial detectability limit, though it is unlikely, due to the big heterogeneity in the distribution of vertex degree and community size. 

### **D. Structure versus metadata** 

Another standard way to test clustering techniques is using real networks with known community structure. Knowledge about the memberships of the vertices typically comes from _metadata_ , i. e., non-structural information. If vertices are annotated communities are assumed to be groups of vertices with identical tags. Examples are user groups in social networks like LiveJournal and product categories for co-purchasing networks of products of online retailers such as Amazon. 

In Fig. 15 we show the most popular of such benchmark graphs, Zachary karate club network (Zachary, 1977). It consists of 34 vertices, the members of a karate club in the United States, who were observed over a period of three years. Edges connect individuals interacting outside the activities of the club. Eventually a conflict between the club president (vertex 34) and the instructor (vertex 1) led to the fission of the club in two separate groups, whose members supported the instructor and the president, respectively (indicated by the colours). Indeed, the groups make sense topologically: vertices 1 and 34 are hubs, and most members are directly connected to either of them. 

Most algorithms of community detection have been tested on this network, as well as others, e. g., the American college football network (Evans, 2010; Girvan and Newman, 2002) or Lusseau’s network of bottlenose dolphins (Lusseau, 2003). The idea is that the method doing the best job at recovering groups with identical annotations would also be the most reliable in applications. 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0017-08.png]

<!-- Start of picture text -->
23 10<br>16<br>13<br>20<br>19 31 4<br>14<br>15 34 22<br>5<br>21 9 2 6<br>33 3 1 17<br>27 29 7<br>30 11<br>24 28 32 18 12<br>8<br>26<br>25<br><!-- End of picture text -->

FIG. 15 Zachary karate club network. Symbols of different colours indicate the two groups generated by the fission of the network, following the disagreement between the club’s instructor (vertex 1) and its president (34). 

Such idea, however, is based on a questionable principle, i. e., that the groups corresponding to the metadata are also communities in the topological sense we have discussed in Section II. Communities exist because their vertices are supposed to be similar to each other, in some way. The similarity among the vertices is then revealed topologically through the higher edge probability among pairs of members of the same group than between pairs of members of different groups, whose similarity is lower. Hence, when one is provided with annotations or other sources of information that allows to classify vertices based on their similarity, one expects that such similarity-based classes are also the best communities that structure-based algorithms may detect. 

Indeed, for some small networks like Zachary’s karate club this seems to be the case. But for quite some time scholars could not test this hypothesis, due to the limited number of suitable data sets. Over the past few years this has finally become possible, due to the availability of several large network data sets with annotated vertices (Hric _et al._ , 2014; Yang and Leskovec, 2012a, 2013, 2014). It turns out that the alignment between the communities found by standard clustering algorithms and the annotated groups is not good, in general. In Fig. 16 we show the similarity between the topological partitions found by different methods and the annotated partitions, for several social, information and technological networks (Hric _et al._ , 2014). The heights of the vertical bars are the values of the normalised mutual information (NMI) (Lancichinetti _et al._ , 2009). Groups of contiguous bars represent the scores for a given data set. To the left of the vertical dashed line we see the results for classic benchmarks, like LFR graphs (Section III.A) (Lancichinetti _et al._ , 2008), Zachary karate club, etc., and the scores are generally good. But for the large data sets to the right of the line the scores are rather low, signalling a significant mismatch between topological and annotated communities. For Amazon co-purchasing network (Yang and Leskovec, 2012b), in which vertices are products and edges are set between products often purchased by the same customer(s), the similarity is quite a 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0018-01.png]

<!-- Start of picture text -->
1.0<br>CD algorithms<br>CliquePerc<br>Conclude<br>0.8 Copra<br>Demon<br>Ganxis<br>GreedyCliqueExp<br>0.6 Infomap<br>InfomapSingle<br>LinkCommunities<br>Louvain<br>0.4 Oslom<br>0.2<br>0.0<br>lfr karate footballpolbooks polblogs dpd as-caida fb100 pgp anobii dblp amazon flickr orkutlj-backstromlj-mislove<br>NMI<br><!-- End of picture text -->

FIG. 16 Mismatch between structural communities and metadata groups. The vertical axis reports the similarity between communities detected via several clustering methods and groups of vertices with identical attributes for several networks, estimated via the NMI. Scores are grouped by data sets on the horizontal axis. The vertical dashed line separates small classic data sets from large ones, recently compiled. The low scores obtained for the latter indicate that the correspondence between structural and annotated communities is poor. Reprinted figure with permission from (Hric _et al._ , 2014). _⃝_ c 2014, by the American Physical Society. 

bit higher than for the other networks. This is because the classification of Amazon products is hierarchical (e. g., `Books/Fiction/Fantasy` ), so there are different levels of annotated communities, and the reported scores refer to the one which is most similar to the structural ones detected by the algorithms, while the other levels would give lower similarity scores. Low similarity at the partition level does not rule out that some communities of the structural partition significantly overlap with their annotated counterparts, but precision and recall scores show that this is not the case. Results depend more on the network than on the specific method adopted, none of which appears to be particularly good on any (large) data set. 

So the hypothesis that structural and annotated clusters are aligned is not warranted, in general. There can be multiple reasons for that. The attributes could be too general or too specific, yielding communities which are too large or too small to be interesting. Moreover, while the best partition of the network delivered by an algorithm can be poorly correlated with the metadata, there may be alternative topological divisions that also belong to a set of valid solutions, according to the algorithm<sup>22</sup> , but happen to be better correlated with the 

## annotations (Newman and Clauset, 2016). 

The fact that structural and annotated communities may not be strongly correlated has important consequences. Scholars have been regularly testing their algorithms on small annotated graphs, like Zachary’s karate club, by tuning parameters such to obtain the best possible performance on them. This is not justified, in general, as it makes sense only when there is a strong correspondence, which is a priori unknown. Also, forcing an alignment with annotations on one data set does not guarantee that there is going to be a good alignment with the annotations of a different network. Besides, one of the reasons why people use clustering algorithms is to provide an improved classification of the vertices, by using structure. If one obtained the same thing, why bother? 

The right thing to do is using structure _along with_ the annotations, instead of insisting on matching them. This way the information coming from structure and metadata can be combined and we can obtain more accurate partitions, if there is any correspondence between them. Recent approaches explicitly assume that the metadata (or a portion thereof) are either exactly or approximately correlated with the best topological partition (Bothorel 

> 22 For instance, for clustering methods based on optimisation, there are many partitions corresponding to values of the quality func- 

tion very close to the searched optimum (Good _et al._ , 2010). The algorithm will return one (or some) of them, but the others are comparably good solutions. 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0019-01.png]

<!-- Start of picture text -->
Metadata, T<br>Data, A<br><!-- End of picture text -->

FIG. 17 Data-metadata stochastic block model by Hric et al.. One layer consists of the network itself, with its vertices and edges. The other layer is composed of the graph vertices and vertices representing the annotations, the edges indicating which vertices are associated to which tag. The presence of network vertices on both layers induces a coupling between them. Reprinted figure with permission from (Hric _et al._ , 2016). _⃝_ c 2016, by the American Physical Society. 

_et al._ , 2015; Leng _et al._ , 2013; Moore _et al._ , 2011; Peel, 2015; Yang _et al._ , 2013). A better approach is not assuming a priori that the metadata correlate with the structural communities. The goal is quantifying the relationship between metadata and community and use it to improve the results. If there is no correlation, the metadata would be ignored, leaving us with the partition derived from structure alone. 

Methods along these lines have been developed, using stochastic block models. Newman and Clauset (Newman and Clauset, 2016) have proposed a model in which vertices are initially assigned to clusters based on metadata, and then edges are placed between vertices according to the degree-corrected stochastic block model (Karrer and Newman, 2011). Hric et al. have designed a similar model (Hric _et al._ , 2016), in which the interplay between structure and metadata is represented by a multilayer network (Fig. 17). The generative model is an extension of the hierarchical stochastic block model (SBM) (Peixoto, 2014) with degree-correction for the case with edge layers (Peixoto, 2015a). Here the metadata is not supposed to correspond simply to a partition of the vertices. The majority of data sets contain rich metadata, with vertices being annotated multiple times, and often few vertices possess the exact same annotations and can be thus associated to the same group. In addition, while the number of communities is required as input by the method of Newman and Clauset, here it is inferred from the data. Finally, it is also possible to assess the metadata in its power to predict the network structure, not only their correlation with latent parti- 

tions. This way it is possible to predict _missing vertices_ of the network, i. e., to infer the connections of a vertex from its annotations only. We stress that neither method requires that all vertices are annotated. 

Applications of the method by Hric et al. (Hric _et al._ , 2016) reveal that in many data sets there are statistically significant correlations between the annotations and the network structure, while in some cases the metadata seems to be largely uncorrelated with structural clusters. We conclude that network metadata should not be used indiscriminately as ground truth for community detection methods. Even when the metadata is strongly predictive of the network structure, the agreement between the annotations and the network division tends to be complex, and very different from the one-to-one mapping that is more commonly assumed. Moreover, data sets usually contain considerable noise in their annotations, and some metadata tags are essentially random, with no relationship to structure. 

### **E. Community structure in real networks** 

Artificial benchmark graphs are certainly very useful to assess the performance of clustering algorithms. However, one could always question whether the model of community structure they propose is reliable. How can we assess this? In order to characterise “real” communities we have to find them first. But that can only be done via some algorithm, and different algorithms search for different types of objects, in general. Still, one may hope that general properties of communities can be consistently uncovered across different methods and data sets, while other features are more closely tied to the specific method(s) used to detect the clusters and (or) the specific data set at study (or classes thereof). 

A seemingly robust feature of communities in real networks is the heterogeneity of their size distribution. Most clustering techniques find skewed distributions of cluster sizes in many networks. So, there appears to be no characteristic size for a community: small communities usually coexist with large ones. This feature is rather independent of the type of network (Fig. 18). It may signal a hierarchy among communities, with small clusters included in large ones. Methods unable to distinguish between hierarchical levels might find “blended” partitions, consisting of communities of different levels and hence of very different sizes. The LFR benchmark was the first graph model to take explicitly into account the heterogeneity of community sizes (Section III.A). 

Another interesting question is how the quality of communities depends on their size. Leskovec et al. (Leskovec _et al._ , 2009) carried out a systematic analysis of clusters in many large networks, including traditional and on-line social networks, technological, information networks and web graphs. Instead of considering partitions, they focused on individual communities, which are derived by optimising conductance (Section II.A) around seed ver- 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0020-01.png]

<!-- Start of picture text -->
Communication Internet Information<br>10-2 10-2 10-2<br>10-4 10-4 10-4<br>1010-6-8 Wiki TalkEmail 1010-6-8 AS-caidaAS-dimes 1010-6-8 web-GArxivAmazonweb-BS<br>10-10 100 101 102 103 104 105 100 101 102 103 104 100 101 102 103<br>Biological Social<br>Dmela Live J<br>10-1 YeastHuman 10-2 EpinionLast FM s<br>10-2 10-4 Slashdot<br>10-3 10-6<br>10-4 10-8<br>10-5100 101 102 10-10 100 101 102 103 104 105<br>Module Size s<br>P(s)<br>P(s)<br><!-- End of picture text -->

FIG. 18 Distribution of community sizes in real networks. The clusters were detected with Infomap (Rosvall and Bergstrom, 2008), but other methods yield qualitatively similar results. Various classes of networks are considered. All distributions are broad, spanning several orders of magnitude. Reprinted figure with permission from (Lancichinetti _et al._ , 2010). 

tices. We remind that the conductance of a cluster is the ratio between the number of external edges and the total degree of the cluster. Minimising conductance effectively combines the two main community demands, i. e., good separation from the rest of the graph (low numerator) and large number of internal edges (high denominator). The measure is also relatively insensitive to the size of the clusters, as both the numerator and the denominator are typically proportional to the number of vertices of the community<sup>23</sup> . Therefore one could use it to compare the quality of clusters of different sizes. For any given size _k_ Leskovec et al. identified the subgraph with _k_ vertices with the lowest conductance. This way, for each network one can draw the _network community profile_ (NCP), showing the minimum conductance as a function of community size. The NCPs of all networks studied by Leskovec et al. have a characteristic shape: they go downwards till _k ∼_ 100 vertices, and then they rise monotonically for larger subgraphs [Fig. 19 (left)]. Alternative shapes have been recently found for other data sets (Jeub _et al._ , 2015). 

For networks characterised by NCPs like the one in Fig. 19 (left) the most pronounced communities are fairly small in size. Such small clusters are weakly connected to the rest of the network, often by a single edge (in this case they are called _whiskers_ ), and form the _periphery_ 

> 23 This is exactly true when the ratio between the external and the total degree (mixing parameter) is the same for all community vertices. 

of the graph. Large clusters have comparatively lower quality and melt into a big _core_ . Large communities can often be split in parts with lower conductance, so they can be considered conglomerates of smaller communities. A schematic picture of the resulting network structure is shown in Fig. 19 (right). The shape of the NCP is fairly independent of the specific technique adopted to identify the subgraphs with minimum conductance. The different shapes of the NCPs encountered in data suggest that core-periphery is not the only model of group structure of real networks (Jeub _et al._ , 2015). 

The NCP is a signature that can be used to select generative mechanisms of community structure. Indeed, many standard models typically yield NCP sloping steadily downwards, at odds with the ones encountered in many social and information networks. Stochastic block models (Section II.C) are sufficiently versatile that they can reproduce the NCP shape of Fig. 19 (left), by suitably tuning the parameters. In the standard LFR benchmark (Section III.A) the mixing parameters are tightly concentrated about a value _µ_ by construction, hence all clusters have approximately conductance _µ_ , yielding a roughly flat NCP<sup>24</sup> (Jeub _et al._ , 2015). However, the model can be easily modified by making _µ_ community-dependent and a large variety of NCPs are attainable, including the one of Fig. 19 (left). 

The main problem of working with NCPs is that they are based on extreme statistics, as one systematically reports the minimum conductance for a given cluster size. How representative is this extremal subgraph of the population of subgraphs with the same size? There may be just a few clusters of a given size with low conductance. It may happen that many subgraphs have conductance near the minimum corresponding to their size(s), which would then be representative. Alternatively most subgraphs might have much larger conductance than the minimum but low enough that they can be still considered communities. In this case one should conclude that communities of that size are not of very high quality, on average. The above scenarios might lead to different conclusions about the actual community structure of the system. In general, even if one could produce a version of the NCP where the trend refers to representative samples of communities of equal size (whatever that means), the actual values of the conductance are as important as the shape of the curve. If conductance is sufficiently low for all cluster sizes, it means that there are good communities of any size. The fact that small clusters could be of higher quality does not undermine the role of large clusters. The observation that large clusters consist of smaller clusters of higher quality may just be evidence of hierarchical structure in the network, which is a trade- 

> 24 If all vertices of a subgraph have mixing parameter equal to _µ_ , it can be easily shown that the conductance of the subgraph is exactly equal to _µ_ . 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0021-01.png]

FIG. 19 Core-periphery structure of real networks. (Left) Schematic shape of the network community profile (NCP), showing how the minimum conductance of subgraphs of size _k_ varies with _k_ . This pattern is very common in large social and information networks. The “best” communities in terms of conductance have a size of about 100 vertices (minimum of the curve), whereas communities of larger sizes have lower quality. The curve labeled _Rewired network_ is the NCP of a randomised version of the network, where edges are randomly rewired by keeping the degree distribution; the one labeled _Bag of whiskers_ gives the minimum conductance scores of communities composed of disconnected pieces. (Right) Scheme of the core-periphery structure in large social and information networks associated to the NCP above. Most vertices are in a central core, where large communities are blended together, whereas the best communities, which are rather small, are weakly connected to the core. Reprinted figure with permission from Ref. (Leskovec _et al._ , 2009). _⃝_ c 2009, by Taylor and Francis. 

mark of many complex systems (Simon, 1962). In that case high levels of the hierarchy are not less important than low ones, a priori. In fact, the actual relative importance of communities should not only come from the sheer value of specific metrics, like conductance, but also from their statistical significance (Section IV.I). 

That notwithstanding, we strongly encourage analyses like the one by Leskovec et al., as they provide a statistical characterisation of community structure, in a way that is only weakly algorithm-dependent. One has to define operationally what a cluster is, but in a simple intuitive way that allows us to draw conclusions about the structure of the graph. In principle one could do the same by analysing the clusters delivered by any algorithm, but there would be two important drawbacks. First, the clusters may not be easy to interpret, as most clustering algorithms usually do not require a clear-cut definition of community. Second, one would have to handle a partition of the network in communities, instead of probing locally the group structure of the network. Therefore, for a given vertex one would have only one cluster (or a handful, if communities overlap), while a local exploration allows to analyse a whole population of candidate subgraphs, which gives more information. The local subgraphs recovered this way do not need to be strongly matching the clusters delivered by any algorithm, but they provide useful signatures that allow to restrict the set of possible model explanations for the network’s group structure. Such investigation can be replicated on any model graph to check whether the results match (e. g., whether the NCPs coincide). 

Another approach to infer properties of clusters of real networks is using annotations. While we have shown that annotated clusters do not necessarily coincide with structural ones (Section III.D), general features can be still derived, provided they are consistently found across different data sets and annotations. A recent analysis by Yang and Leskovec has questioned the common picture of networks with overlapping communities (Yang and Leskovec, 2014). Scholars usually assume that clusters overlap at their boundaries, hence edge density should be larger in the non-overlapping parts (Fig. 5). Instead, by analysing the overlaps of annotated clusters in large social and information networks, Yang and Leskovec found that the probability that two vertices are connected is larger in the overlaps, and grows with the number of communities sharing that pair of vertices. In addition, _connector vertices_ , i. e., vertices with the largest number of neighbours within a community, are more likely to be found in the overlaps. These findings suggest that the overlaps may play an important role in the community structure of networks. In Fig. 20 we compare the conventional view with the one resulting from the analysis. The _Community-Affiliation Graph Model_ (AGM) (Yang and Leskovec, 2014) and the _Cluster Affiliation Model for Big Networks_ (BIGCLAM) (Yang and Leskovec, 2013) are clustering techniques based on generative models of networks featuring communities with dense overlaps. The models are based on the principle that vertices are more likely to be neighbours the more the communities sharing them, in line with the empirical finding of (Yang and Leskovec, 2014). 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0022-01.png]

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0022-02.png]

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0022-03.png]

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0022-04.png]

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0022-05.png]

<!-- Start of picture text -->
(a) No overlaps (b) Sparse overlaps<br>(c) Dense overlaps (d) Adjacency matrix of (c)<br><!-- End of picture text -->

FIG. 20 Stylised views of community structure. In (a) and (b) we show the conventional pictures of non-overlapping and overlapping clusters, respectively. Under the network diagrams we see the corresponding adjacency matrices. The overlaps have a lower edge density than the rest of the communities. The analysis by Yang and Leskovec suggests that a more realistic model could be the one shown in (c, d), where the overlaps are denser than the non-overlapping parts. Reprinted figure with permission from (Yang and Leskovec, 2014). _⃝_ c 2014, by the Association for Computing Machinery, Inc. 

Actual overlapping communities exist in many contexts. However, it is unclear whether soft clustering is statistically founded. A recent analysis aiming at identifying suitable stochastic block models to describe real network data indicate that in many cases hard partitions ought to be preferred, as they give simpler descriptions of the group structure of the data than soft partitions (Peixoto, 2015b). This could be due to the fact that the underlying models are based on placing edges independently of each other, neglecting higher order structures between vertices, like motifs. By adopting approaches that take into account higher-order structures things may change and community overlaps might become a statistically robust feature. The pervasive overlaps found by Yang and Leskovec in annotated data can be found if higher order effects are considered (Persson _et al._ , 2016; Rosvall _et al._ , 2014), without ad hoc hypotheses. 

### **IV. METHODS** 

There are many algorithms to detect communities in graphs. They can be grouped in categories, based on different criteria, like the actual operational method (Fortunato, 2010), or the underlying concept of community (Coscia _et al._ , 2011). In most applications, however, just a few popular algorithms are employed. In this section we present a critical analysis of these methods. We show the advantages of knowing the number of clusters before-hand and how it is possible to derive robust solutions from partitions delivered by stochastic clustering techniques. We discuss approaches to the problem of detecting communities in evolving networks and how to assess the significance of the detected clustering. We conclude by suggesting the methods that currently appear to be most promising. 

### **A. How many clusters?** 

In general, the only preliminary information available to any algorithm is the structure of the network, i. e., which pairs of vertices are connected to each other and which are not (possibly including weights). Any insight about community structure is supposed to be given as output of the procedure. Naturally, it would be valuable to have some information on the unknown division of the network beforehand, as one could reduce considerably the huge space of possible solutions, and increase the chance of successfully identifying the communities. 

Among all the possible pre-detection inputs, the number _q_ of clusters plays a prominent role. Many popular classes of algorithms require the specification of _q_ before they run, like methods imported from data clustering or parametric statistical inference approaches (Section IV.E). Other methods are capable to infer _q_ as they can choose among partitions into different numbers of communities. But even such methods could benefit from a preliminary knowledge of _q_ (Darst _et al._ , 2014). In Fig. 21 we report standard accuracy plots of two algorithms on the planted partition model (Section III.A) with two clusters of equal size. The algorithms are modularity optimisation via simulated annealing (Guimer`a and Amaral, 2005) and the Absolute Potts Model (APM) (Ronhovde and Nussinov, 2010) (Section IV.G). There are two performance curves for each method: one comes from the standard application of the method, without constraints; the other is obtained by forcing the method to explore only the subset of partitions with the correct number of clusters _q_ = 2. 

We see that the accuracy improves considerably when _q_ is known. This is particularly striking in the case of modularity optimisation, which is known to have a limited resolution, preventing the method from identifying the correct scale of the communities, even when the latter are very pronounced (Fortunato and Barth´elemy, 2007; Good _et al._ , 2010) (Section IV.F). Knowing _q_ and con- 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0023-01.png]

<!-- Start of picture text -->
1.0<br>0.8<br>0.6<br>0.4<br>Mod<br>Mod+q<br>0.2 APM<br>APM+q<br>0.0<br>0 1 2 3 4 5 6 7 8<br>Average external degree  < kout ><br>detected vertices<br>Fraction of correctly<br><!-- End of picture text -->

FIG. 21 Knowing the number of clusters beforehand improves community detection. The diagram shows the performance on the planted partition model of two methods: modularity optimisation via simulated annealing (Guimer`a and Amaral, 2005) and the Absolute Potts Model (APM) (Ronhovde and Nussinov, 2010). Networks have 400 vertices, which are grouped in two equal-sized communities. The accuracy is measured via the fraction of correctly detected vertices (Section III.B). The horizontal line indicates the accuracy of random guessing, the dashed vertical line the theoretical detectability limit (Section III.C). For each algorithm we show two curves, referring to the results of the method in the absence of any information on the number of clusters, and when such information is fed into the model as initial input. In both cases, knowing the number of clusters beforehand leads to a much better performance. 

straining the optimisation of the measure to partitions with fixed _q_ , the problem can be alleviated (Nadakuditi and Newman, 2012). 

But how do we know how many clusters there are? Here we briefly discuss some heuristic techniques, for statistically principled methods we defer the reader to Section IV.E. It has been recently shown that in the planted partition model _q_ can be correctly inferred all the way up to the detectability limit from the spectra of two matrices: the _non-backtracking matrix_ **B** (Krzakala _et al._ , 2013) and the _flow matrix_ **F** (Newman, 2013). They are 2 _m ×_ 2 _m_ matrices, where _m_ is the number of edges of the graph. Each edge is considered in both directions, yielding 2 _m_ directed edges and indicated with the notation _i → j_ , meaning that the edge goes from vertex _i_ to vertex _j_ . Their elements read 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0023-05.png]

<!-- Start of picture text -->
Bi→j,r→s =  δis (1  − δjr ) (15)<br><!-- End of picture text -->

and 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0023-07.png]

<!-- Start of picture text -->
Fi→j,r→s = δis (1  − δjr ) . (16)<br>ki − 1<br><!-- End of picture text -->

In Eq. (16) _ki_ is the degree of vertex _i_ . So the elements of **F** are basically the elements of **B** , normalised by vertex degrees. This is done to account for the heterogeneous degree distributions observed in most real networks. Both matrices have non-zero elements only for 

each pair of edges forming a directed path from the first vertex of one edge to the second of the other edge. To do that, edges have to be incident at one vertex. As a matter of fact, the non-backtracking matrix **B** is just the adjacency matrix of the (directed) edges of the graph. 

The name of the matrix **B** is due to a connection with the properties of non-backtracking walks. A _nonbacktracking walk_ (Angel _et al._ , 2015) is a path across the edges of a graph that is allowed to return to a vertex visited previously only after at least two other vertices have been visited; immediate returns like 1 _→_ 2 _→_ 1 are forbidden. The elements of the _k_ -th power of **B** yield the number of non-backtracking walks of length _k_ from a (directed) edge of the graph to another and the trace of the power matrix the number of closed non-backtracking walks of length _k_ starting from any given (directed) edge. 

A remarkable property of both matrices is that on networks with homogeneous groups (i. e., of similar size and internal edge density) most eigenvalues, which are generally complex, are enclosed by a circle centred at the origin, and that the number of eigenvalues lying outside of the circle is a good proxy of the number of communities of the network (Krzakala _et al._ , 2013; Newman, 2013). For **B** the circle’s radius is given by the square root<sup>_~~√~~_</sup> _<u>c</u>_ of the leading eigenvalue _c_ , which may diverge for networks with heterogeneous degree distributions (e. g., power laws); for **F** it equals ~~�~~ _⟨k/_ ( _k −_ 1) _⟩/⟨k⟩_ , which is never greater than 1. 

Unfortunately, computing the eigenvalues of the nonbacktracking or the flow matrix is lengthy. Both are 2 _m×_ 2 _m_ matrices. The adjacency matrix **A** has _n×n_ elements, so **B** and **F** are larger by a factor of _⟨k⟩_<sup>2</sup> , where _⟨k⟩_ is the average degree of the network. An approximate but reliable computation of the spectra requires a time which scales superlinearly (approximately quadratic) with the network size _n_ . So the problem is intractable for graphs with number of edges of the order of millions or higher. Also, if communities have diverse sizes and edge densities, as it happens in most networks encountered in applications, the bulk of eigenvalues may not have a circular shape, and it may become problematic to identify eigenvalues falling outside of the bulk. 

Besides, non-backtracking walks must contain cycles, hence trees<sup>25</sup> dangling off the graph do not affect the spectrum of **B** , which remains unchanged if all dangling trees are removed. This is a disturbing feature, as treelike regions of the graph may play a role in the network’s community structure, and most methods would find different partitions if trees are kept or removed<sup>26</sup> . The spectrum of the flow matrix, instead, changes when dangling trees are kept or removed (Newman, 2013). In 

> 25 We remind that trees are connected acyclic graphs. 

> 26 Singh and Humphries showed that the problem can be solved via _reluctant backtracking walks_ , in which the walker has a small but non-zero probability of returning to the vertex immediately (Singh and Humphries, 2015). 

the limiting case in which the network itself is a tree, all eigenvalues of **B** and **F** are zero and even if there were a community structure one gets no relevant information. 

The number of clusters can also be deduced by studying how the eigenvectors of graph matrices rotate when the adjacency matrix of the graph is subjected to random perturbations (Sarkar _et al._ , 2016). On stochastic block models this approach infers the correct value of _q_ up to a threshold preceding the detectability limit. The method is also computationally expensive. 

In general, if one can identify a set (range) of promising _q_ -values, from preliminary information or via calculations like the ones described above or in Section IV.E, it is better to run constrained versions of clustering methods, searching for solutions only among partitions with those numbers of communities, than letting the methods discover _q_ by themselves, which may lead to solutions of lower quality. 

### **B. Consensus clustering** 

Many clustering techniques are stochastic in character and do not deliver a unique answer. A common scenario is when the desired solution corresponds to extrema of a cost function, that can only be found via approximation techniques, with results depending on random seeds and on the choice of initial conditions. Techniques not based on optimisation sometimes have the same feature, when tie-break rules are adopted in order to choose among multiple equivalent options encountered along the calculation. 

What to do with all these partitions? Sometimes there are objective criteria to sort out a specific partition and discard all others. For instance, in algorithms based on optimisation, one could pick the solution yielding the largest (smallest) value of the function to optimise. For other techniques there is no clear-cut criterion. 

A promising approach is combining the information of the different outputs into a new partition. Consensus clustering (Goder and Filkov, 2008; Strehl and Ghosh, 2002; Topchy _et al._ , 2005) is based on this idea. The goal is searching for a _consensus partition_ , that is better fitting than the input partitions. Consensus clustering is a difficult combinatorial optimisation problem. An alternative greedy strategy (Strehl and Ghosh, 2002) relies on the _consensus matrix_ , which is a matrix based on the co-occurrence of vertices in communities of the input partitions (Fig. 22). The consensus matrix is used as an input for the graph clustering technique adopted, leading to a new set of partitions, which produce a new consensus matrix, etc., until a unique partition is finally reached, which is not changed by further iterations. The steps of the procedure are listed below. The starting point is a network _G_ with _n_ vertices and a clustering algorithm **A** . 

1. Apply **A** on _G nP_ times, yielding _nP_ partitions. 

2. Compute the consensus matrix **D** : _Dij_ is the num- 

# Original Graph 

# Consensus Matrix 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0024-12.png]

<!-- Start of picture text -->
(I) Dij = 1<br>Dij = 3/4<br>Dij = 2/4<br>(II)<br>Dij = 1/4<br>(III)<br>(IV)<br><!-- End of picture text -->

FIG. 22 Consensus clustering in networks. A simple graph has a natural partition in two communities [squares and circles on diagrams (I) and (II)]. The combination of (I), (II), (III) and (IV) yields the weighted consensus matrix illustrated on the right. The thickness of each edge is proportional to its weight. In the consensus matrix the community structure of the original network is more visible: the two communities have become cliques, with “heavy” edges, whereas inter-community edges are rather weak. This improvement is obtained despite the presence of two inaccurate partitions in three clusters (III and IV). Reprinted figure with permission from (Lancichinetti and Fortunato, 2012). _⃝_ c 2012, by the Nature Publishing Group. 

ber of partitions in which vertices _i_ and _j_ of _G_ are assigned to the same community, divided by _nP_ . 

3. All entries of **D** below a chosen threshold _τ_ are set to zero<sup>27</sup> . 

4. Apply **A** on **D** _nP_ times, yielding _nP_ partitions. 

5. If the partitions are all equal, stop<sup>28</sup> . Otherwise go back to 2. 

Since the consensus matrix is in general weighted, the algorithm **A** must be able to handle weighted networks, even if the graph at study is binary. Fortunately many popular algorithms have natural extensions to the weighted case. 

The integration of consensus clustering with popular existing techniques leads to more accurate partitions 

> 27 Without thresholding the consensus matrix would quickly turn into a dense matrix, rendering the application of clustering algorithms computationally expensive. However, the method does not strictly require thresholding, and if the network is not too large one can skip step 3 and use the full matrix all along (Bruno _et al._ , 2015). 

> 28 The consensus matrix is block-diagonal in this case. 

than those delivered by the methods alone on LFR benchmark graphs (Lancichinetti and Fortunato, 2012). Interestingly, this holds even for methods whose direct application gives poor results on the same graphs, like modularity optimisation (Section IV.F). The variability of the partitions, rather than being a problem, becomes a factor of performance enhancement. The outcome of the procedure depends on the choice of the threshold parameter _τ_ and the number of input partitions _nP_ , which can be selected by testing the performance on benchmark networks (Lancichinetti and Fortunato, 2012). Consensus clustering is also a promising technique to detect communities in evolving networks (Section IV.H). 

### **C. Spectral methods** 

Spectral graph clustering is an approach to detect clusters using spectral properties of the graph (Fortunato, 2010; von Luxburg, 2006). The eigenvalue spectrum of several graph matrices (e. g., the adjacency matrix, the Laplacian, etc.) typically consists of a dense bulk of closely spaced eigenvalues, plus some outlying eigenvalues separated from the bulk by a significant gap. The eigenvectors corresponding to these outliers contain information about the large-scale structure of the network, like community structure<sup>29</sup> . Spectral clustering consists in generating a projection of the graph vertices in a metric space, by using the entries of those eigenvectors as coordinates. The _i_ -th entries of the eigenvectors are the coordinates of vertex _i_ in a _k_ -dimensional Euclidean space, where _k_ is the number of eigenvectors used. The resulting points can be grouped in clusters by using standard partitional clustering techniques like _k_ -means clustering (MacQueen, 1967). 

Spectral clustering is not always reliable, however. When the network is very sparse (Section II.C) the separation between the eigenvalues of the community-related eigenvectors and the bulk is not sharp. Eigenvectors corresponding to eigenvalues outside of the bulk may be correlated to high-degree vertices (hubs), instead of group structure. Likewise, community-related eigenvectors can be associated to eigenvalues ending up inside the bulk. In these situations, selecting eigenvectors based on whether their associated eigenvalues are inside or outside the bulk yields a heterogeneous set, containing information both on communities and on other features (e. g., hubs). Using those eigenvectors for the spectral clustering procedure renders community detection more difficult, sometimes impossible. Unfortunately, many of the networks encountered in practical studies are very sparse and can lead to this type of problems. 

> 29 Typically each such eigenvector is _localised_ , in that its entries are markedly different from zero in correspondence of the vertices of a community, while the other entries are close to zero. 

Indeed on sparse networks constructed with the planted partition model spectral methods relying on standard matrices [adjacency matrix, Laplacian, modularity matrix (Newman, 2006), etc.] fail before the theoretical detectability limit (Section III.C) (Krzakala _et al._ , 2013). The non-backtracking matrix **B** of Eq. (15) was introduced to address this problem (Krzakala _et al._ , 2013). On the planted partition model the associated eigenvalues of the community-related eigenvectors of **B** are separated from the bulk until the theoretical detectability limit, so spectral methods using the top eigenvectors of **B** are capable to find communities as long as they are detectable, modulo the caveats we expressed in Section IV.A. 

### **D. Overlapping communities: Vertex or Edge clustering?** 

Soft clustering, where communities may overlap, is an even harder problem than hard clustering, where there is no community overlap. The possibility of having multiple memberships for the vertices introduces additional degrees of freedom in the problem, causing a huge expansion of the space of possible solutions. It has been pointed out that overlapping communities, especially in social networks, reflect different types of associations between people (Ahn _et al._ , 2010; Evans and Lambiotte, 2009). Two actors could be co-workers, friends, relatives, sport mates, etc.. Actor _A_ could be a work colleague of _B_ and a friend of _C_ , so she would sit in the overlap between the community of colleagues of _B_ and the community of friends of _C_ . For this reason, it has been suggested that an effective way to recover overlapping clusters is to group edges, rather than vertices. In the example above, the edges connecting _A_ with _B_ and _A_ with _C_ would be placed in different groups, and since they both have _A_ as endpoint, the latter turns out to be an overlapping vertex. 

Moreover, edge clustering is claimed to have the additional advantage of reconciling soft clustering with hierarchical community structure (Ahn _et al._ , 2010). If there is hierarchy, communities are nested within each other as many times as there are hierarchical levels. Hierarchical structure is often represented via _dendrograms_<sup>30</sup> , with the network being divided in clusters, which are in turn divided in clusters, and so on until one ends up with singleton clusters, consisting of one vertex each. But this can be done only if communities do not share vertices. 

> 30 A dendrogram, or _hierarchical tree_ , is a tree diagram used to represent hierarchical partitions. At the bottom there are as many nodes as there are vertices in the graph, representing the singleton clusters. At the top there is one node (root), standing for the partition grouping all vertices in a single cluster. Horizontal lines indicate mergers of a pair of clusters or, equivalently, splits of one cluster. Each vertex of the tree identifies one cluster, whose elements can be read by following all bifurcations starting from the vertex all the way down to the leaves of the tree. 

Overlapping vertices should be assigned to multiple clusters of lower hierarchical levels, yielding multiple copies of them in the dendrogram. Instead, one could build a dendrogram displaying edge communities, where each edge is assigned to a single cluster, but clusters can still overlap because edges in different clusters may share one endpoint (Ahn _et al._ , 2010). 

Some remarks are in order. First, there may still be overlapping communities even if there were a single type of association between the vertices. For instance, if we keep only the friendship relationships within a given population of actors, there are many social circles and there could be active actors with multiple ties within two circles, or more. Second, in the traditional picture of networks with community structure (Fig. 4), the edges connecting two different groups may be assigned to one of the communities they join or they could be put together in a separate group. Either way, they would signal an overlap between the communities, which is artificial. This happens even in the extreme case of a single edge connecting vertices _A_ and _B_ of two groups, as that edge will have to be assigned to a group, which inevitably forces _A_ and _B_ into a common cluster. Third, if we rely on the picture emerging from the analysis by Yang and Leskovec (Yang and Leskovec, 2014) (Section III.E) overlaps between clusters could be much denser than we expect, hence not only vertices but also edges may be shared among different groups, and edge dendrograms would have the same problem as classic vertex dendrograms<sup>31</sup> . Fourth, the computational complexity of the calculation can rise substantially, as in networks of interest there are typically many more edges than vertices. Finally, there is nothing revealing that there is a conceptual or algorithmic advantage in grouping edges versus vertices, other than works showing that a specific edge clustering technique outperforms some vertex clustering techniques on a specific set of networks. 

To shed some light on the situation, we performed the following test. We took some network data sets with annotated vertices, giving an indication about what the communities of those networks could be<sup>32</sup> . For each network _G_ we derived the corresponding _line graph L_ ( _G_ ), which is the graph whose vertices are the edges of _G_ , while edges are set between pairs of vertices of _L_ ( _G_ ) whose corresponding edges in _G_ are adjacent at one of their endpoints. Vertex communities of _L_ ( _G_ ) are then edge communities of the original network _G_ . The question is whether by working on _L_ ( _G_ ) the detection improves or not. We searched for overlapping communities 

> 31 In this case, if we used edge clustering, each edge would be placed in one cluster only. However, when one turns edge communities into vertex communities, multiple relationships can be still recovered (Ahn _et al._ , 2010). 

> 32 We have seen in Section III.D that metadata are not necessarily correlated with topological clusters. We used data sets for which there is some correlation. 

with OSLOM (Lancichinetti _et al._ , 2011). We applied OSLOM on the original graphs and on their line graphs. The covers found on the line graphs were turned into covers of the vertices of _G_ , by replacing each vertex of _L_ ( _G_ ) with the pair of vertices of the corresponding edge of _G_ . 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0026-07.png]

FIG. 23 Comparison between edge communities and vertex communities. The diagram shows the similarity between the covers of annotated vertices of five social networks and the topological covers found by OSLOM on them (left bar of each pair) and on their line graphs (right bar). The networks represent FaceBook friendships between students of US universities (Traud _et al._ , 2012). There are several annotations for each student, we selected those which are more closely related to topological groups: year of study and dormitory. The similarity was computed by using the normalised mutual information (NMI), in the version for covers proposed by Lancichinetti, Fortunato and Kert´esz (Lancichinetti _et al._ , 2009). Vertex communities detected in the original graphs are overall better correlated with the annotated clusters than edge communities. 

The results can be seen in Fig. 23, showing how similar the covers found on the original networks and on the line graphs are with respect to the covers of annotated vertices. Neither approach is very accurate, as expected (see Section III.D and Fig. 16), but vertex communities show a greater association to the annotated clusters than edge communities, except in a few instances where the similarity is very low. Analyses carried out on LFR benchmark graphs (not shown) lead to the same conclusion. We stress that traditional line graphs have the problem that edges adjacent to a hub vertex in the original graph turn into vertices who are all connected to each other, forming giant cliques, which might dominate the structure of the line graph, misleading clustering techniques. The procedure can be refined by introducing weights for the edges of the line graphs, that can be computed in various ways, e. g., based on the similarity of the neighbourhoods of adjacent edges in the original network (Ahn _et al._ , 2010). 

Still we believe that our tests provide some evidence that edge clustering is no better than vertex clustering, in general. The superiority of algorithms based on either approach should be assessed a posteriori, case by case, and the answer may depend on the specific data sets under investigation. 

### **E. Methods based on statistical inference** 

Statistical inference provides a powerful set of tools to tackle the problem of community detection. The standard approach is to fit a generative network model on the data (Ball _et al._ , 2011; Guimer`a and Sales-Pardo, 2009; Hastings, 2006; Karrer and Newman, 2011; Newman and Leicht, 2007; Peixoto, 2014). The stochastic block model (SBM) is by far the most used generative model of graphs with communities (see Section II.C and references therein). We have seen that it can describe other types of group structure, like disassortative and core-periphery structure (Fig. 8). The unnormalised maximum log-likelihood that a given partition _g_ in _q_ groups of the network _G_ is reproduced by the standard SBM reads (Karrer and Newman, 2011) 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0027-03.png]

<!-- Start of picture text -->
q<br>LS ( G|g ) = � ers  log , (17)<br>� nerrsns �<br>r,s =1<br><!-- End of picture text -->

where _ers_ is the number of edges running from group _r_ to group _s_ , _nr_ ( _ns_ ) the number of vertices in _r_ ( _s_ ) and the sum runs over all pairs of groups (including when _r_ = _s_ ). This version of the model, however, does not account for the degree heterogeneity of most real networks, so it does a poor job at describing the group structure of many of them. Therefore, Karrer and Newman proposed the _degree-corrected stochastic block model_ (DCSBM) (Karrer and Newman, 2011), in which the degrees of the vertices are kept constant, on average, via the introduction of additional suitable parameters<sup>33</sup> . The unnormalised maximum log-likelihood for the DCSBM is 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0027-05.png]

<!-- Start of picture text -->
q<br>LDC ( G|g ) = � ers  log , (18)<br>� eerrses �<br>r,s =1<br><!-- End of picture text -->

where _er_ ( _es_ ) is the sum of the degrees of the vertices in _r_ ( _s_ ). 

The most important drawback of this type of approach is the need to specify the number _q_ of groups beforehand, which is usually unknown for real networks. This is because a straight maximisation of the likelihoods of Eqs. (17) and (18) over the whole set of possible solutions yields the trivial partition in which each vertex is a cluster ( _overfitting_ ). In Section IV.A we have seen ways to extract _q_ from spectral properties of the graph. But it would be better to have statistically principled methods, to be consistent with the approach used to perform the inference. 

A possibility is _model selection_ , for instance by choosing the model that best compresses the data (Gr¨unwald 

> 33 The authors were inspired by modularity maximisation, which gives far better results when the null model consists of rewiring edges by preserving the degree sequence of the network (on average), than by preserving only the total number of edges. 

_et al._ , 2005; Rissanen, 1978). The extent of the compression can be estimated via the total amount of information necessary to describe the data, which includes not only the fitted model, but also the information necessary to describe the model itself, which is a growing function of the number of blocks _q_ (Peixoto, 2013). This quantity, that we indicate with Σ, is called the _description length_ . Minimising the description length naturally avoids overfitting. Partitions with large _q_ are associated to “heavy” models in terms of their information content, and do not represent the best compression. On the other hand, partitions with low _q_ have high information content, even if the model itself is not loaded with parameters. Hence the minimum description length corresponds to a non-trivial number of groups and it makes sense to minimise Σ to infer the block structure of the graph. 

It turns out that this approach has a limited resolution on the standard SBM: the maximum number of blocks that can be resolved scales as<sup>_~~√~~_</sup> _<u>n</u>_ for a fixed average degree _⟨k⟩_ , where _n_ is the number of vertices of the network. This means that the minimum size of detectable blocks scales as<sup>_~~√~~_</sup> _<u>n</u>_ <u>,</u> just as it happens for modularity maximisation (Section IV.F). A more refined method of model selection, consisting in a nested hierarchy of stochastic block models, where an upper level of the hierarchy serves as prior information to a lower level, brings the resolution limit down to log _n_ , enabling the detection of much smaller blocks (Peixoto, 2014). 

Other techniques to extract the number of groups have been proposed (Cˆome and Latouche, 2015; Daudin _et al._ , 2008; Handcock _et al._ , 2007; Latouche _et al._ , 2012; Newman and Reinert, 2016). 

### **F. Methods based on optimisation** 

Optimisation techniques have received the greatest attention in the literature. The goal is finding an extremum, usually the maximum, of a function indicating the quality of a clustering, over the space of all possible clusterings. Quality functions can express the goodness of a partition or of single clusters. 

The most popular quality function is the _modularity_ by Newman and Girvan (Newman and Girvan, 2004). It estimates the quality of a partition of the network in communities. The general expression of modularity is 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0027-16.png]

<!-- Start of picture text -->
1<br>Q  = 2 m � ( Aij − Pij )  δ ( Ci, Cj ) , (19)<br>ij<br><!-- End of picture text -->

where _m_ is the number of edges of the network, the sum runs over all pairs of vertices _i_ and _j_ , _Aij_ is the element of the adjacency matrix, _Pij_ is the _null model term_ and in the Kronecker delta at the end _Ci_ and _Cj_ indicate the communities of _i_ and _j_ . The term _Pij_ indicates the average adjacency matrix of an ensemble of networks, derived by randomising the original graph, such to preserve some of its features. Therefore, modularity measures how different the original graph is from such randomisations. 

The concept was inspired by the idea that by randomising the network structure communities are destroyed, so the comparison between the actual structure and its randomisation reveals how non-random the group structure is. A standard choice is _Pij_ = _kikj/_ 2 _m_ , _ki_ and _kj_ being the degrees of _i_ and _j_ , and corresponds to the expected number of edges joining vertices _i_ and _j_ if the edges of the network were rewired such to preserve the degree of all vertices, on average. This yields the classic form of modularity 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0028-02.png]

<!-- Start of picture text -->
1<br>Q  = 2 m � � Aij − k 2 i m kj � δ ( Ci, Cj ) . (20)<br>ij<br><!-- End of picture text -->

Other choices of the null model term allow us to incorporate specific features of network structure, like bipartiteness (Barber, 2007), correlations (MacMahon and Garlaschelli, 2015), signed edges (Traag and Bruggeman, 2009), space embeddedness (Expert _et al._ , 2011), etc.. The extension of Eq. (20) and of its variants to the case of weighted networks is straightforward (Newman, 2004). For simplicity we focus on unweighted graphs here, but the issues we discuss are general. 

Because of the delta, the only contributions to the sum come from vertex pairs belonging to the same cluster, so we can group these contributions together and rewrite the sum over the vertex pairs as a sum over the clusters<sup>34</sup> 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0028-05.png]

<!-- Start of picture text -->
Q  = � C � lmC − � 2 kmC �2 � . (21)<br><!-- End of picture text -->

Here _lC_ the total number of edges joining vertices of community _C_ and _kC_ the sum of the degrees of the vertices of _C_ (Section II.A). The first term of each summand in Eq. (21) is the fraction of edges of the graph falling within community _C_ , whereas the second term is the expected fraction of edges that would fall inside _C_ if the graph were taken from the ensemble of random graphs preserving the degree of each vertex of the original network, on average. The difference in the summand would then indicate how “non-random” subgraph _C_ is. The larger the difference the more confident we can be that the placement of edges within _C_ is not random (Fig. 24). Large values of _Q_ are then supposed to indicate partitions with high quality. 

Modularity maximisation is NP-hard (Brandes _et al._ , 2008). Therefore one can realistically hope to find only decent approximations of the modularity maximum and a wide variety of approaches has been proposed. Due to its simplicity, the prestige of its inventors and early results on the benchmark of Girvan and Newman (Section III.A) and on small real benchmark networks, like Zachary karate club network (Fig. 15), modularity has 

> 34 A partition quality function that can be formulated as a sum over the clusters is called _additive_ . 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0028-09.png]

FIG. 24 Modularity by Newman and Girvan. The network on the left has a visible community structure, with two clusters, whose vertices are highlighted in blue and red, respectively. Modularity measures how different the clusters of the partition are from the corresponding clusters of the ensemble of random graphs obtained by randomly joining the vertices, such to preserve their degrees, on average. The picture on the right shows the result of one such randomisation. The internal edges are coloured in blue and red. They are just a handful compared to the number of edges joining the same groups of vertices in the original network (blue and red lines in the left picture), while there are now many more edges running between the subgraphs (black lines): the randomisation has destroyed the community structure of the graph, as expected. The value of modularity for the bipartition on the left is expected to be large. 

become the best known and most studied object in network clustering. In fact, soon after its introduction, it seemed to represent the essence of the problem, and the key to its solution. 

However, it became quickly clear that the measure is not as good as it looks. For one thing, there are highmodularity partitions even in random graphs without groups (Guimer`a _et al._ , 2004). This seems counterintuitive, given that modularity has been designed to capture the difference between random and non-random structure. Modularity is a sort of distance between the actual network and _an average_ over random networks, ignoring altogether the distribution of the relevant community variables, like the fractions of edges within the clusters, over all realisations generated by the configuration model. If the distribution is not strongly peaked, the values of the community variables measured on the original graph may be found in a large number of randomised networks, even though the averages look far away from them. In other words, we should pay more attention to the _significance_ of the maximum modularity value _Qmax_ , than to the value itself. How can we estimate the significance of _Qmax_ ? A natural way is maximising _Q_ over all partitions of every randomised graph. One then computes the average _⟨Qrand⟩_ and the standard deviation _σQ_<sup>_rand_</sup> of the resulting values. The statistical significance of _Qmax_ 

is indicated by the distance of _Qmax_ from the null model average _⟨Qrand⟩_ in units of the standard deviation _σQ_<sup>_rand_</sup> , i. e., by the _z_ -score 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0029-02.png]

<!-- Start of picture text -->
z = Qmax − ⟨Qrand⟩ . (22)<br>σ rand<br>Q<br><!-- End of picture text -->

If _z ≫_ 1, _Qmax_ indicates strong community structure. This approach has problems, though. The main drawback is that the distribution of _Qrand_ over the ensemble of null model random graphs, though peaked, is not Gaussian. Therefore, one cannot attribute to the values of the _z_ -score the significance corresponding to a Gaussian distribution, and one ought to compute the statistical significance for the correct distribution. Also, the _z_ -score depends on the network size, so the same values may indicate different levels of significance for networks differing considerably in size. 

Next, it is not true that the modularity maximum always corresponds to the most pronounced community structure of a network. In Fig. 25 we show the wellknown example of the ring of cliques (Fortunato and Barth´elemy, 2007). The network consists of 16 cliques with four vertices each. Every clique has two neighbouring cliques, connected to it via a single edge. Intuition suggests that the graph has a natural community structure, with 16 communities, each corresponding to one clique. Indeed, the _Q_ -value of this partition is _Q_ 1 = 89 _/_ 112 _≈_ 0 _._ 79464 _..._ , pretty close to 1, which is the upper bound of modularity. However, there are partitions with larger values, like the partition in 8 clusters indicated by the dashed contours, whose modularity is _Q_ 2 = 90 _/_ 112 _≈_ 0 _._ 80357 _> Q_ 1. 

This is due to the fact that _Q_ has a preferential scale for the communities, deriving from the underlying null model and revealed by its explicit dependence on the number of edges _m_ of the network [Eq. (21)]. According to the configuration model, the expected number _lAB_ of edges running between two subgraphs _A_ and _B_ with total degree _kA_ and _kB_ , respectively, is approximately _kAkB/_ 2 _m_ . Consequently, if _kA_ and _kB_ are of the order of<sup>_~~√~~_</sup> _<u>m</u>_ or smaller, _lAB_ could become smaller than 1. This means that in many randomisations of the original graph _G_ , subgraphs _A_ and _B_ are disconnected and even a single edge joining them in _G_ signals a non-random association. In these cases, modularity is larger when _A_ and _B_ are put together than when they are treated as distinct communities, as in the example of Fig. 25. The modularity scale depends only on the number of edges _m_ , and it may have nothing to do with the size of the actual communities of the network. The resolution limit questions the usefulness of modularity in practical applications (Fortunato and Barth´elemy, 2007). 

Many attempts have been made to mitigate the consequences of this disturbing feature. One approach consists in introducing a resolution parameter _γ_ into modularity’s formula (Arenas _et al._ , 2008b; Reichardt and Bornholdt, 2006). By tuning _γ_ it is possible to arbitrarily vary the resolution scale of the method, going from very large to 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0029-07.png]

FIG. 25 Resolution limit of modularity optimisation. The network in the figure is made of cliques of four vertices, arranged such to form a ring-like structure, with each clique joined to two other cliques by a single edge. The na¨ıve expectation is that modularity would reach its maximum for the partition whose communities are the cliques, which appears to be the natural partition of the network. However, it turns out that there are partitions with higher modularity, whose clusters are combinations of cliques, like the partition indicated by the dashed contours. 

very small communities. We shall discuss such multiresolution approaches in Section IV.G. Here we emphasize that multi-resolution versions of modularity do not provide a reliable solution to the problem. This is because modularity maximisation has an additional bias: large subgraphs are usually split in smaller pieces (Lancichinetti and Fortunato, 2011). This problem has the same source as the resolution limit, namely the choice of the null model. Since modularity has a preferential scale for the communities, when a subgraph is too large it is convenient to break it down, to increase the modularity of the partition. So, when there is no characteristic scale for the communities, like when there is a broad cluster size distribution, large communities are likely to be broken, and small communities are likely to be merged. Since multi-resolution versions of modularity can only shift the resolution scale of the measure back and forth, they are unable to correct both effects at the same time<sup>35</sup> (Lan- 

> 35 More promising results can be obtained with hierarchical multilevel methods, in which multi-resolution modularity is applied iteratively on every cluster with independent resolution param- 

cichinetti and Fortunato, 2011). In addition, tuning the resolution parameter in the search for good partitions is usually computationally very demanding, as in many cases the optimisation procedure has to be repeated over and over for all _γ_ -values one desires to investigate. 

We stress that the resolution limit is a feature of modularity itself, not of the specific way adopted to maximise it. Therefore, there is no magic heuristic that can circumvent this issue. The Louvain method (Blondel _et al._ , 2008) has been held as one such magic heuristic. The method performs a greedy optimisation of _Q_ in a hierarchical manner, by assigning each vertex to the community of their neighbours yielding the largest _Q_ , and creating a smaller weighted super-network whose vertices are the clusters found previously. Partitions found on this supernetwork hence consist of clusters including the ones found earlier, and represent a higher hierarchical level of clustering. The procedure is repeated until one reaches the level with largest modularity. In the comparative analysis of clustering algorithms performed by Lancichinetti and Fortunato on the LFR benchmark (Lancichinetti and Fortunato, 2009), the Louvain algorithm was the second best-performing method, after Infomap (Rosvall and Bergstrom, 2008). This has given the impression that the peculiar strategy of the method solves the resolution problems above, which is not true. The reason why the performance is so good is that Lancichinetti and Fortunato adopted the lowest partition of the hierarchy, the one with the smallest clusters (Lancichinetti and Fortunato, 2014). By using the partition with highest modularity performance degrades considerably (Fig. 26), as expected. As suggested by the developers of the algorithm themselves, using the lowest level helps avoiding unnatural community mergers; as an example, they showed that the natural partition of the ring of cliques (Fig. 25) can be recovered this way. However, the bottom level has lower modularity than the top level, so we face a sort of contradiction, in that users are encouraged to use suboptimal partitions, even though one assumes that the best clustering corresponds to the highest value of the quality function, which is what the method is supposed to find. There is no guarantee that the bottom level yields the most meaningful solution. On the other hand, users have the option of choosing among a few partitions and a slightly higher chance to find what they search for. 

Moreover, the modularity landscape is characterised by a larger than exponential<sup>36</sup> number of distinct partitions, whose modularity values are very close to the global maximum (Good _et al._ , 2010). This explains why many heuristic methods of modularity maximisation are able to come very close to the global maximum of _Q_ , 

> eters, so that a coexistence of very diverse scales is permitted (Granell _et al._ , 2012). Such approaches, however, deviate from the original idea of modularity maximisation, which is based on a global null model valid for the network as a whole. 

> 36 Exponential in the number _n_ of graph vertices. 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0030-06.png]

<!-- Start of picture text -->
N=1000, S     N=1000, B<br>N=5000, S     N=5000, B<br><!-- End of picture text -->

FIG. 26 Performance of the Louvain method. The panels indicate the accuracy of the algorithm to detect the planted partition of the LFR benchmark as a function of the mixing parameter, for different choices of the network size (1000 and 5000 vertices) and of the range of community sizes (label _S_ indicates that communities have between 10 and 50 vertices, label _B_ that they have between 20 and 100 vertices). Accuracy is calculated via the normalised mutual information (NMI), in the version by Lancichinetti, Fortunato and Kert´esz (Lancichinetti _et al._ , 2009). Results are heavily depending on the hierarchical level one chooses at the end of the procedure. When one picks the top level (diamonds), which is the one with largest modularity, the accuracy is poor, as expected, especially when communities are smaller. When one goes for the bottom level (squares), which has lower modularity and smaller clusters than the top level partition, there is a far better agreement with the planted partition and the performance gets closer to that of Infomap (circles). The squares follow the performance curves used in the comparative analysis by Lancichinetti and Fortunato (Lancichinetti and Fortunato, 2009). Courtesy from Andrea Lancichinetti. 

but it also implies that the global maximum is basically impossible to find. In addition, high- _Q_ partitions are not necessarily similar to each other, despite the proximity of their modularity scores. The optimal structural partition, which may not correspond to the modularity maximum due to problems exposed above, may however have a large _Q_ -value. Therefore the optimal partition is basically indistinguishable from a huge number of highmodularity partitions, which are in general structurally dissimilar from it. The large structural diversity of highmodularity partitions implies that one cannot rely on any of them, at least in principle. Reliable solutions could be singled out when the domain user imposes some constraints on the clustering of the system, or when she expects it to have specific features. In the absence of additional information or expectations, consensus clustering could be used to derive more robust partitions. Indeed, it has been shown that the consensus of many high-modularity partitions, combined with a hierarchical 

approach, could help to solve resolution problems and to avoid to find communities in random graphs without groups (Zhang and Moore, 2014). 

As of today, modularity optimisation is still the most used clustering technique in applications. This may appear odd, given the serious issues of the method and the fact that nowadays more powerful techniques are available, like a posteriori stochastic block modelling (Section IV.J). Indeed Newman has proven that optimising modularity is equivalent to maximising the likelihood that the planted partition model reproduces the network (Newman, 2016). But the planted partition model is a very specific case of the general stochastic block model, in that the intra-group edge probabilities are all equal to the same value _pin_ and the inter-group edge probabilities are all equal to the same value _pout_ . There is no reason to limit the inference to this specific case, when one could use the full model. 

Optimising partition quality functions may lead to resolution problems, just like it happens for modularity<sup>37</sup> . Instead, one could try to optimise _cluster quality functions_ . One starts with some function _q_ ( _C_ ) expressing how “community-like” a subgraph is and with a seed vertex _s_ . The goal is to build a cluster _Cs_ including _s_ such that _q_ ( _Cs_ ) is maximum<sup>38</sup> . This is usually done by exploring the neighbours of the temporary subgraph _Cs_ , starting from the neighbours of _s_ when _Cs_ includes only _s_ . The neighbouring vertex whose inclusion yields the largest increase of _q_ is added to the subgraph. When a new vertex is included, the structure of the subgraph is altered and the other vertices can be examined again, as it might be advantageous to knock some of them out. The process stops when the quality _q_ ( _Cs_ ) cannot be increased anymore via the inclusion or the exclusion of vertices. 

The optimisation of cluster quality functions offers a number of advantages over the optimisation of partition quality functions. First, it is consistent with the idea that communities are local structures, which are sensitive to what happens in their neighbourhood, but are fairly unaffected by the rest of the network: the structure of a social circle in Europe is hardly influenced by the dynamics of social circles in Australia, though they are parts of the same global social network of humans. Consequently, if a network undergoes structural changes in one region, community structure is altered and is to 

> 37 Traag and Van Dooren have shown that one can design additive quality functions such that the best partition of the network induces the optimal partition for any subgraph _S_ , i. e., the partition found when the detection is performed only on _S_ (Traag _et al._ , 2011). This is possible when the coefficients of the summand corresponding to each community does not depend on global properties of the graph. Even those functions have their own preferential community scale, though. 

> 38 For some functions the optimum corresponds to their minimum, not the maximum. This occurs when they are related to variables that are supposed to be small when communities are good, like the density of edges between clusters. 

be recovered only in that region, while the clustering of the rest of the network remains the same. By optimising partition quality functions, instead, any little change may have an effect on every community of the graph. Second, since cluster quality functions do not embody any global scale, severe resolution problems are usually avoided<sup>39</sup> . Moreover, one can investigate only parts of the network, which is particularly valuable when the graph is large and a global analysis would be out of reach, computationally. The local exploration of the graph allows to reach vertices already assigned to clusters, so overlaps can be naturally detected. In the last years several algorithms based on the optimisation of cluster quality functions have been designed (Baumes _et al._ , 2005; Clauset, 2005; Huang _et al._ , 2011; Lancichinetti _et al._ , 2009, 2011). 

### **G. Methods based on dynamics** 

Communities can also be identified by running dynamical processes on the network, like diffusion (Jeub _et al._ , 2015; Pons and Latapy, 2005; Rosvall and Bergstrom, 2008; Van Dongen, 2000; Zhou, 2003a,b; Zhou and Lipowsky, 2004), spin dynamics (Raghavan _et al._ , 2007; Reichardt and Bornholdt, 2006; Ronhovde and Nussinov, 2010; Traag _et al._ , 2011), synchronisation (Arenas _et al._ , 2006; Boccaletti _et al._ , 2007), etc.. In this section we focus on diffusion and spin dynamics, that inform most approaches. 

Random walk dynamics is by far the most exploited in community detection. If communities have high internal edge density and are well-separated from each other, random walkers would be trapped in each cluster for quite some time, before finding a way out and migrating to another cluster. We briefly discuss two broad classes of algorithms: methods based on vertex similarity and methods based on the map equation. 

The first class of techniques consists in using random walk dynamics to estimate the similarity between pairs of vertices. For instance, in the popular method _Walktrap_ the similarity between vertices _i_ and _j_ is given by the probability that a random walker moves from _i_ to _j_ in a fixed number of steps _t_ (Pons and Latapy, 2005). The parameter _t_ has to be large enough, to allow for the exploration of a significant portion of the graph, but not too big, as otherwise one would approach the stationary limit in which transition probabilities trivially depend on the degrees of the vertices. If there is a pronounced community structure, pairs of vertices in the same cluster are much more easily reachable by a random walk than pairs of vertices in different clusters, so the vertex similarity is expected to be considerably higher within groups than between groups<sup>40</sup> . In that case, clusters can be readily 

> 39 If one defines the quality of the cluster with respect to the rest of the network, global scales may still slip into the function. 

> 40 A related method is the _Markov Cluster Algorithm_ 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0032-01.png]

<!-- Start of picture text -->
A B 01011 C 001 D<br>0110 01<br>0011 110<br>1111100 1100 10111 0000 11 011 111<br>1001 00<br>10000 11011 0100 100 101 111 0<br>111111 11010 1010 100<br>0111 111<br>10001 000<br>10110 010<br>00010 1100<br>1110 10<br>1111101 0010 10<br>10101 00<br>01010 1101<br>0000 011<br>10100 0010 11110 010 11 10 110<br>00011 111 0001 0 1011 011<br>10 0001 110 000<br>1111100 1100 0110 11011 10000 11011 0110 0011 10111 1001 0011 111 0000 11 01 101 100 101 01 0001 0 110 011 00 110 00 111 1011 10 111 0000 11 01 101 100 101 01 0001 0 110 011 00 110 00 111 1011 10<br>1001 0100 0111 10001 1110 0111 10001 0111 1110 0000 1110 10001 111 000 10 111 000 111 10 011 10 000 111 10 111 10 0010 10 011 010 111 000 10 111 000 111 10 011 10 000 111 10 111 10 0010 10 011 010<br>0111 1110 0111 1110 1111101 1110 0000 10100 0000 1110 10001 0111 011 10 000 111 0001 0 111 010 100 011 00 111 00 011 00 111 00 111 011 10 000 111 0001 0 111 010 100 011 00 111 00 011 00 111 00 111<br>0100 10110 11010 10111 1001 0100 1001 10111 1001 0100 1001 0100 110 111 110 1011 111 01 101 01 0001 0 110 111 00 011 110 111 1011 110 111 110 1011 111 01 101 01 0001 0 110 111 00 011 110 111 1011<br>0011 0100 0011 0110 11011 0110 0011 0100 1001 10111 0011 0100 10 111 000 10 000 111 0001 0 111 010 1010 010 1011 110 00 10 011 10 111 000 10 000 111 0001 0 111 010 1010 010 1011 110 00 10 011<br>0111 10001 1110 10001 0111 0100 10110 111111 10110 10101 11110<br>00011<br><!-- End of picture text -->

FIG. 27 Infomap. The random walk in (A) can be described as a sequence of the vertices, each labeled with unique codewords (B), or by dividing the graph in regions and using unique codewords only for the vertices of the same region (C). This way the same codeword can be used for multiple vertices, at the cost of indicating when the random walker leaves a region to enter a new one, as in that case one has to specify the codeword of the new region, to unambiguously locate the walker. The network has four communities [indicated by the colours in (C)], and in this case the map-like description of (C) is more parsimonious than the one in (B). This is shown by looking at the actual code needed in either case (bottom of the figures), which is clearly shorter for (C). In (D) the transitions between the clusters are highlighted. Reprinted figure with permission from (Rosvall and Bergstrom, 2008). _⃝_ c 2008, by the National Academy of Sciences, USA. 

identified via standard hierarchical or partitional clustering techniques (Jain _et al._ , 1999; Xu and Wunsch, 2008). This class of methods have a high computational complexity, higher than quadratic in the number _n_ of vertices (on sparse graphs), so they cannot be used on large networks. Besides, they are often parameter-dependent. 

The map equation stems from a seminal paper by Rosvall and Bergstrom (Rosvall and Bergstrom, 2008), who asked what is the most parsimonious way to describe an infinitely long random walk taking place on the graph. The information content of any description is given by the total number of bits required to indicate the various stages of the process. The simplest description is obtained by listing sequentially all vertices reached by the random walker, each vertex being described by a unique codeword. However, if the network has a community structure, there may be a more compact description, which follows the principle of geographic maps, 

(MCL) (Van Dongen, 2000), which consists of iterating two operations: raising to a power the _transfer matrix_ **T** of the graph, whose element _Tij_ equals the probability that a random walker, sitting at _j_ , moves to _i_ ; raising the elements of the resulting matrix to a power, such that the larger values are enhanced with respect to the smaller ones, many of which are set to zero to lighten the calculations, while the remaining ones are normalised by dividing them by the sum of elements of their column, yielding a new transfer matrix. The process eventually reaches a stationary state, corresponding to the matrix of a disconnected graph, whose connected components are the sought clusters. 

where there are multiple cities and streets with the same name across regions. Vertex codewords could be recycled among different communities, which play the role of regions/states, and vertices with identical name are distinguished by specifying the community they belong to. If clusters are well separated from each other, transitions between clusters are infrequent, so it is advantageous to use the map, with the communities as regions, because in the description of the random walk the codewords of the clusters will not be repeated many times, while there is a considerable saving in the description due to the limited length of the codewords used to denote the vertices (Fig. 27). The map equation yields the description length of an infinite random walk consists of two terms, expressing the Shannon entropy of the walk within and between clusters. The best partition is the one yielding the minimum description length. 

This method, called Infomap, can be applied to weighted networks, both undirected and directed. In the latter case, random walk dynamics is modified by introducing a teleportation probability, as in the PageRank process (Brin and Page, 1998), to ensure that a nontrivial stationary state is reached. It has been successively extended to the detection of hierarchical community structure (Rosvall and Bergstrom, 2011) and of overlapping clusters (Viamontes Esquivel and Rosvall, 2011). In classic random walks the probability of reaching a vertex only depends on where the walker stands, not on where it is coming from. The map equation has also been extended to random walks whose transition probabilities depend on earlier steps too (higher-order Markov 

dynamics) (Persson _et al._ , 2016; Rosvall _et al._ , 2014), retaining memory of the (recent) past. Applications show that in this way one can recover overlapping communities more easily than by using standard first-order random walk dynamics, especially pervasive overlaps, which are usually out of reach for most clustering algorithms (Section III.E). 

Infomap and its variants usually return different partitions than structure-based methods (e. g., modularity optimisation). This is because they are based on flows running across the system, as opposed to structural variables like number of edges, vertex degrees, etc.. The difference is particularly striking on directed graphs (Rosvall and Bergstrom, 2008), where edge directions heavily constrain the possible flows. Structural features obviously play a major role on the dynamics of processes running on graphs, but dynamics cannot be generally reduced to an interplay of structural elements, at least not simple ones like, e. g., vertex degrees. Sometimes structural and dynamic approaches are equivalent, though. For instance, Newman-Girvan’s modularity is a special case of a general quality function, called _stability_ , expressing the persistence of a random walk within communities (Delvenne _et al._ , 2010; Lambiotte _et al._ , 2008). 

The methods we have discussed so far are global, in that they aim at finding the whole community structure of the system. However, random walks along with other dynamical processes can be used as well to explore the network locally, starting from seed vertices (Jeub _et al._ , 2015). Good communities correspond to bottlenecks of the dynamics and depend on the choice of the seed vertices, the time scale of the dynamics, etc.. Such local perspective enables to identify community overlaps in a natural way, due to the possibility of reaching vertices multiple times, even if they are already classified. 

Spin dynamics (Baxter, 2007) are also regularly used in network clustering. The first step is to define a spin model on the network, consisting of a set of spin variables _{si, i_ = 1 _,_ 2 _, . . . , n}_ , assigned to the vertices and a Hamiltonian _H_ ( _{s}_ ), expressing the energy of the spin configuration _{s}_ . For community detection, spins are usually integers: _s_ = 1 _,_ 2 _, . . . , q_ . Contributions to the energy are usually given by spin-spin interactions. The coupling of a spin-spin interaction can be _ferromagnetic_ (negative) or _antiferromagnetic_ (positive), if the energy is lower when the spins are equal or not, respectively. The goal is to find those spin configurations that minimise the Hamiltonian _H_ ( _{s}_ ). If couplings are all ferromagnetic, the minimum energy would be trivially obtained for the configurations where all vertices have identical spin values. Instead, one would like to have identical spins for vertices of the same cluster, and different spins for vertices in different clusters, to identify the community structure. Therefore, Hamiltonians feature both ferromagnetic and antiferromagnetic interactions [ _spin glass dynamics_ (Mezard _et al._ , 1987)]. A popular model consists in rewarding edges between vertices in the same cluster, as well as non-edges between vertices in different clusters, and pe- 

nalising edges between vertices of different clusters, along with non-edges between vertices in the same cluster. This way, if the edge density within communities is appreciably larger than the edge density between communities, as it often happens, having equal spin values for vertices in the same cluster would considerably lower the energy of the configuration. On the other hand, to bring the energy further down the spins of vertices in different clusters should be different, as many such vertices would be disjoint from each other, and such non-edges would increase the energy of the system if the corresponding spin variables were equal. A general expression for the Hamiltonian along these lines is (Reichardt and Bornholdt, 2006) 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0033-06.png]

<!-- Start of picture text -->
H ( {s} ) =  − �[ aijAij − bij (1  − Aij )] δ ( si, sj )  , (23)<br>ij<br><!-- End of picture text -->

where _Aij_ is the element of the adjacency matrix, _aij, bij ≥_ 0 are arbitrary coefficients, and the Kronecker delta selects only the pairs of vertices with the same spin value. 

A popular model is obtained by setting _aij_ = 1 _− bij_ and _bij_ = _γPij_ , where _γ_ is a tunable parameter and _Pij_ a null model term, expressing the expected number of edges running between vertices _i_ and _j_ under a suitable randomisation of the graph structure. The resulting Hamiltonian is (Reichardt and Bornholdt, 2006) 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0033-09.png]

<!-- Start of picture text -->
HRB ( {s} ) =  − �( Aij − γPij ) δ ( si, sj )  . (24)<br>ij<br><!-- End of picture text -->

If _γ_ = 1 and _Pij_ = _kikj/_ 2 _m_ , _ki_ ( _kj_ ) being the degree of _i_ ( _j_ ) and _m_ the total number of graph edges, the Hamiltonian of Eq. (24) coincides with the modularity by Newman and Girvan [Eq. (20)], up to an irrelevant multiplicative constant. Consequently, modularity can be interpreted as the Hamiltonian of a spin glass as well. By setting _aij_ = 1 and _bij_ = _γ_ we obtain the _Absolute Potts Model_ (APM) (Ronhovde and Nussinov, 2010), whose Hamiltonian reads 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0033-11.png]

<!-- Start of picture text -->
HAP M ( {s} ) =  − �[ Aij − γ (1  − Aij )] δ ( si, sj )  . (25)<br>ij<br><!-- End of picture text -->

Here, there is no null model term. The models of Eqs. (24) and (25) can be trivially extended to weighted graphs (Traag _et al._ , 2011). They allow to explore the network at different resolutions, by suitably tuning the parameter _γ_ . However, there usually is no information about the community sizes, so it is not possible to decide _a priori_ the proper value(s) of _γ_ for a specific graph. A common heuristic is to estimate the _stability_ of partitions as a function of _γ_ . It is plausible that partitions recovered for a given _γ_ -value will not be disrupted if _γ_ is varied a little. So, the whole range of _γ_ can be split into intervals, each interval corresponding to the most frequent partition detected in it. Good candidates for the unknown community structure of the system could 

be the partitions found in the widest intervals of _γ_ , as they are likely to be more stable (or robust) than the other partitions<sup>41</sup> . However, the results of the algorithm do not usually have a linear relationship with _γ_ , hence the width of the intervals is not necessarily correlated with stability, as intervals of the same width but centred at different values of _γ_ may have rather different importance. 

A good operational definition of stability is based on the stochastic character of optimisation methods, which typically deliver different results for the same system and set of parameters, by changing initial conditions and/or random seeds. If a partition is robust in a given range of _γ_ -values, most partitions delivered by the algorithm will be very similar. On the other hand, if one explores a _γ_ -region in between two strong partitions, the algorithm will deliver the one or the other partition and the individual replicas will be, on average, not so similar to each other. So, by calculating the similarity _S_ ( _γ_ ) of partitions found by the method at a given resolution parameter _γ_ (for different choices of initial conditions and random seeds), stable communities are revealed by peaks of _S_ ( _γ_ ) (Ronhovde and Nussinov, 2009). Since clustering in large graphs can be very noisy, peaks may not be well resolved. Noise can be reduced by working with consensus partitions of the individual partitions returned by the method for a given _γ_ (Section IV.B). These manipulations are computationally costly, though. Besides, multiresolution techniques may miss relevant cluster sizes, as it happens for multi-resolution modularity (Lancichinetti _et al._ , 2011) (Section IV.F). 

### **H. Dynamic clustering** 

Due to the increasing availability of time-stamped network data, there is currently a lot of activity on the development of methods to analyse temporal networks (Holme and Saram¨aki, 2012). In particular, the problem of detecting dynamic communities has received a lot of attention (Fortunato, 2010; Spiliopoulou, 2011). 

Clustering algorithms used for static graphs can be (and often are) used for dynamic networks as well. What needs to be established is how to handle the evolution. Typically one can describe it as a succession of _snapshots G_ 1 _, G_ 2 _, . . . , Gl_ , where each snapshot _Gt_ corresponds to the configuration of the graph in a given time window<sup>42</sup> . There are two possible strategies. 

> 41 We stress, however, that the persistence of partitions in intervals is not necessarily related to clustering robustness (Lewis _et al._ , 2010; Onnela _et al._ , 2012). 

> 42 A graph configuration consists of the sets of vertices and edges that are active within the given time frame, along with the intensity of their interactions in that frame (weights) and possibly other aspects of the dynamics, like burstiness (Barab´asi, 2010), duration of the interactions, etc.. 

The simplest approach is to detect the community structure for each individual snapshot, which is a static graph (Asur _et al._ , 2007; Hopcroft _et al._ , 2004; Palla _et al._ , 2007). Next, pairs of communities of consecutive windows are associated. A standard procedure is finding the cluster _Ct_<sup>_i_inwindow</sup><sup>_t_thatismostsimilartoclus-</sup> ter _Ct_<sup>_j_</sup> +1<sup>inwindow</sup><sup>_t_+ 1,forinstancebyusingJaccard</sup> similarity score [Eq. (6)] (Palla _et al._ , 2007). This way every community has an image in each phase of the network evolution and one can track its dynamics. Various scenarios are possible. Communities may disappear at some point and new communities may appear, following the exclusion or the introduction of vertices and edges, respectively. Furthermore, a cluster may fragment into smaller ones or merge with others. However, since snapshots are handled separately, this strategy often produces significant variations between partitions close in time, especially when the data sets are noisy, as it usually happens in applications. 

It would be preferable to have a unified framework, in which communities are inferred both from the current structure of the graph and from the knowledge of the community structure at previous times. An interesting implementation of this strategy is _evolutionary clustering_ (Chakrabarti _et al._ , 2006). The goal of the approach is finding a partition that is both faithful to the system configuration at snapshot _t_ and close to the partition derived for the previous snapshot _t −_ 1. A cost function is introduced, whose optimisation yields a tradeoff between such two constraints. There is ample flexibility on how this can be done, in practice. Many known clustering techniques normally used for static graphs can be reformulated within this evolutionary framework. Some interesting algorithms based on evolutionary clustering have been proposed (Chi _et al._ , 2007; Lin _et al._ , 2008). Mucha et al. have also presented a method that couples the system’s configurations of different snapshots, within a modularity-based framework (Mucha _et al._ , 2010). In the resulting quality function ( _multislice modularity_ ), all configurations are simultaneously taken into account and the coupling between them is expressed by a tunable parameter. The approach can handle general multilayer networks (Boccaletti _et al._ , 2014; Kivel¨a _et al._ , 2014), where layers are either networks whose vertices are connected by a specific edge type (e. g., friendship, work relationships, etc., in social networks), or networks whose vertices have connections (interactions, dependencies) with the vertices of other networks/layers. On the other hand, since the approach is based on modularity optimisation, it has the drawbacks exposed in Section IV.F. 

Consensus clustering (Section IV.B) is a natural approach to find stable dynamic clusterings by combining multiple snapshots. Let us suppose we have a time range going from _t_ 0 to _tm_ , that we want to divide into _w_ windows of size ∆ _t_ . For the sake of stability, one should consider sliding windows, i. e., overlapping time intervals. This way consecutive partitions will be based on system configurations sharing a lot of vertices and edges, and 

change is (typically) smooth. In order to have exactly _w_ frames, each of them has to be shifted by an interval _δt_ = ( _tm − t_ 0) _/w_ with respect to the previous one. So we obtain the windows [ _t_ 0 _, t_ 0 + ∆ _t_ ], [ _t_ 0 + _δt, t_ 0 + ∆ _t_ + _δt_ ], [ _t_ 0 +2 _δt, t_ 0 +∆ _t_ +2 _δt_ ], ..., [ _tm −_ ∆ _t, tm_ ]. The community structure of each snapshot can be found via any reliable static clustering technique. Next, the consensus partition from the clusterings of _r_ consecutive snapshots, with _r_ suitably chosen, is derived (Lancichinetti and Fortunato, 2012). Again, one could consider sliding windows: for instance, the first window could consist of the first _r_ snapshots, the second one by those from 2 to _r_ + 1, and so on until the interval spanned by the last _r_ snapshots. In Fig. 28 we show an application of this procedure on the citation network of papers published in journals of the American Physical Society (APS). 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0035-02.png]

<!-- Start of picture text -->
Granular Packing<br>Noise  Materials<br>Self  Resonance<br>Organized  Neural Cell Semiflexible<br>Percolation  Criticality  Polymer<br>Random  Sandpiles Microrheology<br>Fractal  Prisoner's Dilemma Noise Resonance Induced Excitable Network Coherence System Cell Stochastic Oscillatory Spatially Diversity Correlated Neural Med■um , year: 2002.5<br>Elastic<br>Synchronization<br>Oscillators<br>Social Clustering<br>Community<br>Modularity<br>Complex Spreading<br>Percolation  Epidemics<br>Conductivity<br>Critical  Random Boolean<br>Threshold Fractal  Cellular Automaton<br>Aggregation  Small World Scale Free Feedback Noise<br>Growth  Delay Stochastic<br>Diffusion Coloring<br>Satisfiability Code<br>1970 - 1975 1980 - 1985 1990 - 1995 2000 - 2005 2007 - 2008<br><!-- End of picture text -->

FIG. 28 Consensus clustering on dynamic networks. Time evolution of clusters of the citation network of papers published in journals of the American Physical Society (APS). The clusters with the keyword _Network(s)_ among the top 15 most frequent words appearing in the title of the papers were selected. Communities were detected with Infomap (Rosvall and Bergstrom, 2008) on snapshots spanning each a window of 5 years, except at the right end of each diagram: since there is no data after 2008, the last windows must have 2008 as upper limit, so their size shrinks (2004 _−_ 2008, 2005 _−_ 2008, 2006 _−_ 2008, 2007 _−_ 2008). Each vertical bar represents a consensus partition combining pairs of consecutive snapshots. A color uniquely identifies a community, the width of the links between clusters is proportional to the number of papers they have in common. The rapid growth of the field _Complex Networks_ is clearly visible, as well as its later split into a number of smaller subtopics, like _Community Structure_ , _Epidemic Spreading_ , _Robustness_ , etc.. Reprinted figure with permission from (Lancichinetti and Fortunato, 2012). _⃝_ c 2012, by the Nature Publishing Group. 

An alternative way to uncover the evolution of communities by accounting for the correlation between configurations of neighbouring time intervals is to use probabilistic models (Peixoto, 2015a; Peixoto and Rosvall, 2015; 

Sarkar and Moore, 2005; Yang _et al._ , 2009). 

If the system is large and its structure is updated in a stream fashion, instead of working on snapshots one could detect the clustering _online_ , every time the configuration of the system varies due to new information, like the addition of a new vertex or edge (Aggarwal and Philip, 2005; Zanghi _et al._ , 2008). An advantage of this approach is that change is due to the effect that the small variation in the network structure has on the system, and it can be tracked by simply adjusting the partition of the previous configuration, which can be usually done rather quickly. 

### **I. Significance** 

Let us suppose that we have identified the communities, somehow. Are we done? Unfortunately, things are not that simple. 

In Fig. 29 (top left) we show the adjacency matrix of the random graph ´a la Erd˝os-R´enyi illustrated in Fig. 8d. The graph has 5 000 vertices, so the matrix is 5 000 _×_ 5 000. Black dots indicate the existence of an edge between the corresponding vertices, while missing edges are represented in white. By construction, there is no group structure. However, we can rearrange the elements of the matrix, by reordering the vertex labels. In Fig. 29 (top right) we see that, by doing that, one can generate a group structure, of the assortative type, with two blocks of equal size. If we increase the number of blocks to three Fig. 29 (bottom left) and ten Fig. 29 (bottom right) we can make the matrix look more and more modular. This is why many clustering techniques detect communities in random networks as well, though they should not. Where do the groups come from? Since they cannot be real by construction, they must be generated by random fluctuations in the network construction process. Random fluctuations are particularly relevant on sparse graphs (Section III.C). 

The lesson we learn from this example is that it is not sufficient to identify groups in the network, but one should also ask _how significant_ , or non-random, they are. Unfortunately, most clustering algorithms are not able to assess the significance of their results. If the groups are compatible with random fluctuations, they are not proper groups and should be disregarded. The lower the chance that they are generated by randomness, the more confident we can be that the blocks reflect some actual group structure. Naturally, this can be done only if one has a reliable _null model_ , describing how the structure of the network at study can be randomised and allowing us to estimate how likely it is that the candidate group structure is generated this way. The configuration model (Bollob´as, 1980; Molloy and Reed, 1995) is a popular null model in the literature. It generates all possible configurations preserving the number of vertices and edges of the network at study, and the degrees of its vertices. One may compute some variables of the origi- 

[Gambar: paper/images/Community_detection_in_networks_-_A_user_guide/Community_detection_in_networks_-_A_user_guide.pdf-0036-01.png]

<!-- Start of picture text -->
5000 5000<br>4000 4000<br>3000 3000<br>2000 2000<br>1000 1000<br>0 0<br>0 1000 2000 3000 4000 5000 0 1000 2000 3000 4000 5000<br>Vertex Vertex<br>5000 5000<br>4000 4000<br>3000 3000<br>2000 2000<br>1000 1000<br>0 0<br>0 1000 2000 3000 4000 5000 0 1000 2000 3000 4000 5000<br>Vertex Vertex<br>Vertex Vertex<br>Vertex Vertex<br><!-- End of picture text -->

FIG. 29 Artificial groups in random networks. The elements of the adjacency matrix of an Erd˝os-R´enyi random graph (top left) can be rearranged, by suitably reshuffling the list of vertices. This procedure may produce a block structure, with the blocks becoming increasingly more visible the smaller their size. Such groups are not real, though, but they are generated by random fluctuations in the edge patterns among the vertices. The construction principle of the network does not give any special role to groups of vertices, since all pairs of vertices have identical probability to be joined. Courtesy by Tiago P. Peixoto. 

nal network, and estimate the probability that the model reproduces them, or _p-value_ , i. e., the fraction of model configurations yielding values of the variables compatible with those measured on the original graph. If the p-value is sufficiently low (5% is a standard threshold), one concludes that the property at study cannot be generated by randomness only. For community structure, one can compute various properties of the clusters, e. g., their internal density, and compare them with the model values. Some clustering algorithms, like OSLOM (Lancichinetti _et al._ , 2011) are based on this principle. Along the same lines, _z_ -scores can be used as well [see the example of Eq. (22)]. Degree-corrected stochastic block models (Karrer and Newman, 2011) (Section IV.E) also include the configuration model, which corresponds to the case without group structure<sup>43</sup> . In this case significance can be estimated by doing model selection between the versions with and without blocks (Section IV.E). 

A concept very related to significance is that of _robustness_ . If clusters are significant it means that they are resilient if the network structure is perturbed, to some extent. One way to quantitatively assess this is introducing into the system a controlled amount of noise, and checking how much noise it takes to disrupt the group structure. The greater the required perturbation, the more robust the communities. For instance, a perturbation could be rewiring a fraction of randomly chosen edges (Karrer _et al._ , 2008). After the network is perturbed, the community structure is derived and compared to the one of the original network<sup>44</sup> . The trend of the partition similarity shows how the group structure responds to perturbations. 

A similar approach consists in sampling network configurations from a population which the original network is supposed to belong to ( _bootstrapping_ ), and comparing the clusterings found in those configurations, to check how frequently subsets of vertices are clustered together in different samples, which is an index of the robustness (significance) of their clusters (Rosvall and Bergstrom, 2010). 

### **J. Which method then?** 

At the end of the day, what most people want to know is: which method shall I use on my data? Since the clustering problem is ill-defined, there is no clear-cut answer to it. 

Popular techniques are based on similar ideas of com- 

> 43 Actually it would be a variant of the configuration model, as the degree sequence of the vertices would be preserved only on average, not exactly. It is the same null model used in the standard formulation of modularity (Section IV.F). 

> 44 For reliable results multiple configurations have to be generated, for a given amount of noise, and the similarity scores have to be averaged. 

munities, like the ones we reviewed in Sections II.B and II.C. What makes the difference is the way clusters are sought. The specific procedure affects the reliability of the results (e. g., because of resolution problems) and the time complexity of the calculation, determining the scope of the method and constraining its applicability. 

Most methods propose a universal recipe, that is supposed to hold on every data set. In so doing, one neglects the peculiarities of the network at study, which is valuable information that could orient the method towards more reliable solutions. But algorithms are usually not so flexible to account for specific network features. For instance, in some cases, there is no straightforward extension capable to handle high-level features like edge direction or overlapping communities<sup>45</sup> . 

Validation of algorithms, like the comparative analysis of (Lancichinetti and Fortunato, 2009), have allowed to identify a set of methods that perform well on artificial benchmarks. There are two important issues, though. First, we do not know how well real networks are described by currently used benchmark models. Therefore, there is no guarantee that methods performing well on benchmarks also give reliable results on real data sets. Structural analyses like the ones discussed in Section III.E might allow to identify more promising benchmark models. Second, if we rely so much on current benchmarks, which are versions of the stochastic block model (SBM), we already know what the best method is: a posteriori block modelling, i. e., fitting a SBM on the data. Indeed, there are several advantages to this approach. It is more general, it does not only discover communities but several types of group structures, like disassortative groups (Fig. 8b) and core-periphery structure (Fig. 8c). It can also capture the existence of hierarchies among the clusters. Moreover, it yields much richer results than standard clustering algorithms, as it delivers the entire set of parameters of the most likely SBM, with which one can construct the whole network, instead of just grouping vertices. SBMs are very versatile as well. They can be extended to a variety of contexts, e. g., directed networks (Peixoto, 2014), networks with weighted edges (Aicher _et al._ , 2014), with overlapping communities (Airoldi _et al._ , 2008), with multiple layers (Peixoto, 2015a), with annotations (Hric _et al._ , 2016; Newman and Clauset, 2016). Besides, the procedure can be applied to any network model with group structure, not necessarily SBMs. The choice between alternative models can be done via model selection. A posteriori block modelling is not among the fastest techniques available. Networks 

> 45 Especially extensions of clustering algorithms to the case of directed graphs are not straightforward and often impossible. Spectral methods may not work because spectra of directed graphs may be rather involved (for instance the eigenvalues of the adjacency matrix are typically not real). Likewise, some processes on directed graphs may not reach a stationary state, like simple random walks. 

with millions of vertices and edges could be investigated this way, but very large networks remain out of reach. Fortunately, many networks of interest can be attacked. The biggest problem of this class of methods, i. e., the determination of the number of clusters, seems to be solvable (Section IV.E). We recommend to exploit the power of this approach in applications. 

Algorithms based on the optimisation of cluster quality functions should be considered as well (Section IV.F), because they may avoid resolution problems and explore the network locally, which is often the only option when the system is too large to be studied as a whole. 

Algorithms based on the optimisation of partition quality functions, like modularity maximisation, are plagued by the problems we discussed in Section IV.F. Nevertheless, if one knows, or discovers, the correct number of clusters _q_ , and the optimisation is constrained on the subset of partitions having _q_ clusters, such algorithms become competitive (Darst _et al._ , 2014; Nadakuditi and Newman, 2012). 

We also encourage to use approaches based on dynamics (Section IV.G). In principle, the resulting clustering depends on the specific dynamics adopted. In practice, there often is a substantial overlap between the clusters found with different dynamics. An important question is whether dynamics may uncover groups that are not recoverable from network structure alone. Differences in the clusterings found via dynamical versus structural approaches could be due to the fact that dynamical processes are sensitive to more complex structural elements than edges (e. g., paths, motifs) (Arenas _et al._ , 2008a; Benson _et al._ , 2016; Serrour _et al._ , 2011) (Section II.C). However, even if that were true, dynamical approaches could be more natural ways to handle such higher-order structures, and to make sense of the resulting community structure. 

In general, however, the final word on the reliability of a clustering algorithm is to be given by the user, and any output is to be taken with care. Intuition and domain knowledge are indispensable elements to support or disregard solutions. 

### **V. SOFTWARE** 

In this section we provide a number of links where one can find the code of clustering algorithms and related techniques and models. 

- _Artificial benchmarks_ . Code to generate LFR benchmark graphs (Section III.A) can be found here `https://sites.google.com/ site/andrealancichinetti/files` . The code for the dynamic benchmark by Granell et al. (Granell _et al._ , 2015) is available at `https://github.com/rkdarst/dynbench` . 

- _Partition similarity measures_ . Many partition similarity measures have their own function in R, 

Python and MatLab and are easy to find. The variant of the NMI for covers proposed by Lancichinetti et al. (Lancichinetti _et al._ , 2009) can be found at `https://sites.google.com/site/ andrealancichinetti/mutual` , the one by Esquivel and Rosvall (Esquivel and Rosvall, 2012) at `https://bitbucket.org/dsign/gecmi/wiki/ Home` . 

- _Consensus clustering_ . The technique proposed by Lancichinetti and Fortunato (Lancichinetti and Fortunato, 2012) to derive consensus partitions from multiple outputs of stochastic clustering algorithms can be downloaded from `https://sites.google.com/site/ andrealancichinetti/software` . 

- _Spectral methods_ . The spectral clustering method by Krzakala et al. (Krzakala _et al._ , 2013), based on the non-backtracking matrix (Sections IV.A and IV.C), can be downloaded here: `http://lib.itp. ac.cn/html/panzhang/dea/dea.tar.gz` . 

- _Edge clustering_ . The code for the edge clustering technique by Ahn et al. (Ahn _et al._ , 2010) can be found here: `http://barabasilab.neu. edu/projects/linkcommunities/` . The link to the stochastic block model based on edge clustering by Ball et al. (Ball _et al._ , 2011) is provided below. 

- _Methods based on statistical inference_ . The code to perform the inference of the degreecorrected stochastic block model<sup>46</sup> by Karrer and Newman is available at `http://www-personal. umich.edu/~mejn/dcbm/` . The weighted stochastic block model by Aicher et al. (Aicher _et al._ , 2014) can be found at `http://tuvalu.santafe. edu/~aaronc/wsbm/` . The code for the overlapping stochastic block model based on edge clustering by Ball et al. (Ball _et al._ , 2011) is at `http://www-personal.umich.edu/~mejn/ OverlappingLinkCommunities.zip` . The model combining structure and metadata by Newman and Clauset (Newman and Clauset, 2016) is coded at `http://www-personal.umich.edu/ ~`<sup>`mejn/Newman_Clauset_code.zip`.Theprogram</sup> to infer the bipartite stochastic block model by Larremore et al. (Larremore _et al._ , 2014) can be found at `http://danlarremore.com/bipartiteSBM/` . 

The algorithms for the inference of community structure developed by Tiago Peixoto are implemented within the Python module `graph-tool` and can be found at `https://graph-tool.skewed.` 

> 46 We stress that the method is parametric, in that the number of clusters has to be provided as input. In Section IV.E we have pointed to techniques to infer the number of clusters beforehand. 

`de/static/doc/dev/community.html` . They allow us to perform model selection of various kinds of stochastic block models: degreecorrected (Karrer and Newman, 2011), with overlapping groups (Peixoto, 2015b), and for networks with layers, with valued edges and evolving in time (Peixoto, 2015a). The hierarchical block model of (Peixoto, 2014), that searches for clusters at high resolution, is also available. All such variants can be combined at ease by selecting a suitable set of options. 

The algorithms for the inference of overlapping communities via the Community-Affiliation Graph Model (AGM) (Yang and Leskovec, 2012a) and the Cluster Affiliation Model for Big Networks (BIGCLAM) (Yang and Leskovec, 2013) (Section III.E) can be found in the package `http://infolab. stanford.edu/~crucis/code/agm-package.zip` . 

- _Methods based on optimisation_ . There is a lot of free software for modularity optimisation. In the `igraph` library ( `http://igraph.org` ) there are several functions, both in the _R_ and in the Python package: `cluster` ~~`f`~~ `ast` ~~`g`~~ `reedy` (R) and `community` ~~`f`~~ `astgreedy` (Python), implementing the fast greedy optimisation by Clauset et al. (Clauset _et al._ , 2004); `cluster` ~~`l`~~ `eading` ~~`e`~~ `igen` (R) and `community` ~~`l`~~ `eading` ~~`e`~~ `igenvector` (Python) for the optimisation based on the leading eigenvector of the modularity matrix (Newman, 2006); `cluster` ~~`l`~~ `ouvain` (R) and `community` ~~`m`~~ `ultilevel` (Python) are the implementations of the Louvain method (Blondel _et al._ , 2008); `cluster` ~~`o`~~ `ptimal` (R) and `community` ~~`o`~~ `ptimal` ~~`m`~~ `odularity` turn the task into an integer programming problem (Brandes _et al._ , 2008); `cluster` ~~`s`~~ `pinglass` (R) and `community` ~~`s`~~ `pinglass` (Python) optimise the multi-resolution modularity proposed by Reichardt and Bornholdt (Reichardt and Bornholdt, 2006). 

Some methods based on the optimisation of cluster quality functions are also available. The code for the optimisation of the local modularity by Clauset (Clauset, 2005) can be found at `http://tuvalu.santafe.edu/~aaronc/ shared/LocalCommunity2005_GPL.zip` . The code for OSLOM is downloadable from the dedicated website `http://www.oslom.org` . 

- _Methods based on dynamics_ . Infomap (Rosvall and Bergstrom, 2008) is currently a very popular algorithm and its code can be found in various places. It has a dedicated website `http://www.mapequation.org` , where several extensions can be downloaded, including hierarchical community structure (Rosvall and Bergstrom, 2011), overlapping clusters (Viamontes Esquivel and Rosvall, 2011) and memory (Rosvall _et al._ , 

2014). Infomap has also its own functions on `igraph` , both in the R and in the Python package ( `cluster` ~~`i`~~ `nfomap` and `community` ~~`i`~~ `nfomap` , respectively). _Walktrap_ (Pons and Latapy, 2005), another popular method based on random walk dynamics, is available on `igraph` , via the functions `cluster` ~~`w`~~ `alktrap` (R) and `community` ~~`w`~~ `alktrap` (Python). The local community detection algorithms proposed in (Jeub _et al._ , 2015) can be downloaded from `http://people.maths.ox.ac. uk/jeub/code.html` . 

- _Dynamic clustering_ . The code to optimise the multislice modularity by Mucha et al. (Mucha _et al._ , 2010) is available at `http://netwiki.amath.unc. edu/GenLouvain/GenLouvain` . Detection of dynamic communities can be performed as well with consensus clustering (Section IV.B) and via stochastic block models (Section IV.E). Links to the related code have been provided above. 

### **VI. OUTLOOK** 

As long as there will be networks, there will be people looking for communities in them. So it is of uttermost importance to have a set of reliable concepts and principles guiding scholars towards promising solutions for network clustering. We have presented established views of the main aspects of the problem, and exposed the strengths as well as the limits of popular notions and approaches. 

What’s next? We believe that there will be a trend towards the development of domain-dependent algorithms, exploiting as much as possible information and peculiarities of network data sets. Generalist methods could still be used to get first indications about community structure and orient the investigation in promising directions. Some existing approaches are sufficiently flexible to accommodate various features of networks and community structure (Section IV.J). 

At the same time, we believe that it is necessary to find accurate models of networks with community structure, both for the purpose of designing realistic benchmark graphs for validation, and for a more precise inference of the groups and of their features. Investigations of real networks at the level of subgraphs, along the lines of those discussed in Section III.E, are instrumental to the definition of such models. 

While benchmark graphs can be improved, there is one test that one can rely on to assess the performance of clustering algorithms: applying methods on random graphs without group structure. We know that many popular techniques find groups in such graphs as well, failing the test. On a related note, it is critical to determine how non-random the clusters detected on real networks are, i. e., to estimate their significance (Section IV.I). 

We stress that this exposition is by no means complete. The emphasis is on the fundamental aspects of network clustering and on main stream approaches. We discussed 

works and listed references which are of more immediate relevance to the topics discussed. A number of topics have not been dealt with. Still we hope that this work will help practitioners to design more and more reliable methods and domain users to extract useful information from their data. 

### **Acknowledgments** 

We thank Alex Arenas, Florian Kimm, Tiago Peixoto, Mason Porter and Martin Rosvall for a careful reading of the manuscript and many valuable comments. We gratefully acknowledge MULTIPLEX, grant No. 317532 of the European Commission. 

- Boccaletti, S., G. Bianconi, R. Criado, C. del Genio, J. G.G. nes, M. Romance, I. Sendi˜na-Nadal, Z. Wang, and M. Zanin, 2014, Phys. Rep. **544** (1), 1. 

- Boccaletti, S., M. Ivanchenko, V. Latora, A. Pluchino, and A. Rapisarda, 2007, Phys. Rev. E **75** (4), 045102. 

- Bollob´as, B., 1980, Eur. J. Combin. **1** (4), 311. 

- Bomze, I. M., M. Budinich, P. M. Pardalos, and M. Pelillo, 1999, in _Handbook of Combinatorial Optimization_ , edited by D.-Z. Du and P. Pardalos (Kluwer Academic Publishers, Norwell, USA), pp. 1–74. 

- Bothorel, C., J. D. Cruz, M. Magnani, and B. Micenkova, 2015, Netw. Sci. **3** (03), 408. 

- Brandes, U., D. Delling, M. Gaertler, R. G¨orke, M. Hoefer, Z. Nikoloski, and D. Wagner, 2008, IEEE Trans. Knowl. Data Eng. **20** (2), 172. 

- Brennan, R. L., and R. J. Light, 1974, Br. J. Math. Stat. Psychol. **27** (2), 154. 

- Brin, S., and L. E. Page, 1998, Comput. Netw. ISDN **30** , 107. Bron, C., and J. Kerbosch, 1973, Commun. ACM **16** , 575.
