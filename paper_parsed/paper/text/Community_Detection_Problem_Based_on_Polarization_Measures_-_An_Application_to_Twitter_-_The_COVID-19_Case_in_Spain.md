---
sumber: paper\Community Detection Problem Based on Polarization Measures - An Application to Twitter - The COVID-19 Case in Spain.pdf
doi: 10.3390/math9040443
---

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0001-01.png]

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0001-02.png]

_Article_ 

# **Community Detection Problem Based on Polarization Measures: An Application to Twitter: The COVID-19 Case in Spain** 

**Inmaculada Gutiérrez**<sup>**1,**</sup> *** , Juan Antonio Guevara**<sup>**1**</sup> **, Daniel Gómez**<sup>**1,2**</sup> **, Javier Castro**<sup>**1,2**</sup> **and Rosa Espínola**<sup>**1,2**</sup> 

- 1 Faculty of Statistics, Complutense University Puerta de Hierro, 28040 Madrid, Spain; juanguev@ucm.es (J.A.G.); dagomez@ucm.es (D.G.); jcastroc@ucm.es (J.C.); rosaev@ucm.es (R.E.) 

- 2 Instituto de Evaluación Sanitaria, Complutense University, 28040 Madrid, Spain 

- Correspondence: inmaguti@ucm.es 

[teks rusak dari gambar/tabel dibuang]

**Citation:** Gutiérrez, I.; Guevara, J.A.; Gómez, D.; Castro, J.; Espínola, R. Community Detection Problem Based on Polarization Measures: An Application to Twitter: The COVID-19 Case in Spain. _Mathematics_ **2021** , _9_ , 443. https://doi.org/ 10.3390/math9040443 

**Abstract:** In this paper, we address one of the most important topics in the field of Social Networks Analysis: the community detection problem with additional information. That additional information is modeled by a fuzzy measure that represents the risk of polarization. Particularly, we are interested in dealing with the problem of taking into account the polarization of nodes in the community detection problem. Adding this type of information to the community detection problem makes it more realistic, as a community is more likely to be defined if the corresponding elements are willing to maintain a peaceful dialogue. The polarization capacity is modeled by a fuzzy measure based on the _JDJpol_ measure of polarization related to two poles. We also present an efficient algorithm for finding groups whose elements are no polarized. Hereafter, we work in a real case. It is a network obtained from Twitter, concerning the political position against the Spanish government taken by several influential users. We analyze how the partitions obtained change when some additional information related to how polarized that society is, is added to the problem. 

**Keywords:** networks; community detection; extended fuzzy graphs; polarization; fuzzy sets; ordinal variation 

## **1. Introduction** 

Academic Editor: Josue Antonio Nescolarde Selva 

Received: 2 January 2021 Accepted: 18 February 2021 Published: 23 February 2021 

**Publisher’s Note:** MDPI stays neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0001-16.png]

**Copyright:** © 2021 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license (https:// creativecommons.org/licenses/by/ 4.0/). 

The field of Social Networks Analysis (SNA) encompasses a wide range of processes devoted to the investigation of social structures modeled by complex networks or graphs. These are models to show schemes of relations between the entities of a complex system, be it in technological applications, nature, or society, so that the elements of the systems are described as vertices or nodes, and their interactions as links or edges. Particularly, online social networks are usually represented by a graph whose nodes are people and whose edges show relations of different nature: social, friendship, common interests, familiarities, etc. Thousands of millions of data are constantly generated, so the importance of the SNA has grown more and more in the recent decades, attracting the interests of many researchers from different areas. Generally, three analysis levels can be distinguished in SNA processes: the first, related to individuals; the next, related to the structures and relationships established by the graph structure; and the last, related to the analysis of interactions between previous levels. 

One of the features shown by complex networks is their internal group structure, a property which is far from being trivial. Trying to find these structures has become a highly relevant study topic in the SNA field: the well-known community detection problem. This problem has evolved into an essential one, having many different applications in several areas such as biology, sociology, Big Data, or pattern recognition [1–4]. From the knowledge of the community structure of a complex network, several non-trivial internal features or organizations can be reached. Furthermore, it facilitates a better understanding 

of the dynamic processes which take place in the network and the inference of some properties or interactions between the elements. 

Therefore, the main goal of applying community detection algorithms to online social networks is to group individuals—represented by nodes—into communities, with the intention of knowing the internal structure of a given society. In this light, community detection and social polarization are closely related. In broader terms, polarization can be understood as the split of a given population into two opposite groups, both with significant and similar size. Polarization measures [5,6] provide a single value which shows all these characteristics, taking into consideration some knowledge about the similarity between the individuals, the clusters in their population, etc. Thus, the structure of a given set of individuals impacts the polarization values shown by a given measure, as well as the presence of polarization—or its degree—determines the topological structure of a network. 

Because of the growing importance of the community detection problem, an extensive range of methods have been proposed to solve it [7–9], among which it is worth highlighting the Louvain [10] algorithm. It is a fast multi-phase method based on local moving and modularity optimization [11,12], which provides good quality non-hierarchical partitions of the set of nodes, without a priori knowledge of the number of communities. Almost all the methods found in the literature have a point in common: the search of groups is based on the structural or topological characteristics of the graph [13]. Particularly, the Louvain algorithm focuses on the edges between the nodes. In this vein, the only information considered for the definition of groups is the knowledge represented by the graph, without deeming any additional data. Going a step further, several authors agree on the idea of adding additional information to the graph, be it in a Game Theory context [14,15], by considering fuzzy sets [16] or fuzzy graphs [17]. On our part, we consider the inclusion of some knowledge about the polarization of the elements of a graph when grouping them. We agree on the importance of having groups whose elements are willing to peaceful dialogue, so that they are not prone to conflict. 

Let us illustrate this idea with a basic example. Let the graph or network be _G_ = ( _V_ , _E_ ), consisting of a set _V_ with _|V|_ = 8 nodes by the edges of the set _E_ as it is shown in Figure 1. Every community detection algorithm based on the graph structure, particularly on modularity optimization [10,12], organizes the elements into two clusters with 4 each one, by separating the two wheels, i.e., _P_ = _{{_ 1, 2, 3, 4 _}_ , _{_ 5, 6, 7, 8 _}}_ . However, let us assume some knowledge about political position of the individuals against a government, represented by the vector _O_ = (+, _−_ , _−_ , +, +, +, _−_ , _−_ ), so that if _Oi_ = +, the individual _i_ is in favor of the government, and the opposite happens when _Oi_ = _−_ . It is fair to accept that people who hold a similar political ideology, are less prone to conflict with each other than those who have opposite ideas. On this assumption, a desirable partition could be _P_<sup>_a_</sup> = _{{_ 1, 4 _}_ , _{_ 2, 3 _}_ , _{_ 5, 6 _}_ , _{_ 7, 8 _}}_ . 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0002-06.png]

( **a** ) Classical algorithm partition. **Figure 1.** Toy example: a graph with 8 nodes. 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0002-08.png]

( **b** ) Extra-information algorithm partition. 

Concerning this idea of adding some additional information to the community detection problem, and based on methodology proposed by Gutierrez et al. [18–20] about the the community detection in graphs based on fuzzy measures, in this study we define 

a new method with the purpose of adding extra-information related to polarization to the community detection problem in graphs. That additional information is based on the values given by the polarization measure developed by Guevara et al. [6]. Our goal is to build a model consisting of a network in combination with a polarization fuzzy measure whose structure fixes properly the reality. It is the polarization extended fuzzy graph, which takes both the attitude of the people and structure characteristics of the social network into consideration. On the basis of this model, we define a community detection method, which, by having a graph and knowing the membership degree of every individual to two poles, provides realistic partitions of reality. The choice about several aggregation operators plays an essential role in this method, as it will be shown in the following pages. 

The remainder of the paper is organized as follows. In Section 2, we set the basis of the paper, by introducing several concepts related to Graph Theory, fuzzy measures study, and Polarization tools. Then, in Section 3 we work in the definition of a new fuzzy measure based on a Polarization measure. In combination with a graph, this fuzzy measure sets the definition of a new tool: the polarization extended fuzzy graph. In parallel, we define the non-polarization fuzzy measure, to represent the capacity of a set of elements to peacefully dialogue. From this non-polarization fuzzy measure and a crisp graph, we define the non-polarization extended fuzzy graph, for which we suggest a particular application in Section 4, related to searching partitions on it. We show the performance of this new methodology in a real case, working in the detection of groups in a polarization extended fuzzy graph whose origin is Twitter. The experiment design and the methodology can be found in Section 5. We finish this paper in Sections 6 and 7, showing some discussion and conclusions about the work done. 

## **2. Preliminaries** 

In this section, we introduce several concepts on which this paper is based. We divide it into two main parts: one is related to networks and graphs as well as the community detection problem, and the other is related to Polarization background. 

## _2.1. Graphs, Fuzzy Graphs, and Extended Fuzzy Graphs_ 

Let us consider the crisp graph _G_ = ( _V_ , _E_ ), whose adjacency matrix is _A_ , which represents the direct connections between the nodes. Beyond the classical concept of crisp graph, Rosenfeld introduced the fuzzy graphs [21] based on the fuzzy relations among the individuals [22]. This tool, very useful to model situations in which there is some vagueness or uncertainty about the representation of the knowledge, has been widely used in many fields [23,24]. Nevertheless, from a mathematical point of view, there are some situations in which fuzzy graphs may be understood as a kind of weighted graphs [25]. An amplified vision of this model was introduced in [18] by defining the extended fuzzy graph, a concept based on fuzzy measures. As it is pointed in [26], fuzzy/capacity measures are fundamental in modeling dependencies among the inputs, and constitute a natural tool for modeling in multiple criteria decision analysis, aggregation, group decision-making, or game theory. 

**Definition 1** (Fuzzy Measure [27]) **.** _Let V denote a non empty set. A fuzzy measure is a set function µ_ : 2<sup>_V_</sup> _−→_ [0, 1] _for which the following holds._ 

- _µ_ (∅) = 0 

- _µ_ ( _V_ ) = 1 

- _µ_ ( _A_ ) _≤ µ_ ( _B_ ) _, ∀A_ , _B ⊆ V such that A ⊆ B_ 

Then, with the combination of the ability of the graph to model connections between elements, and the ability of the fuzzy measures to handle the capacity related to any set of elements, it was defined the extended fuzzy graph. This tool is a graph together with a fuzzy measure defined over the set of nodes. The incorporation of a fuzzy measure goes far from the previous notion of fuzzy graphs, which are limited to the consideration of pairs of 

elements. In this vein, by means of a fuzzy measure defined over the set of nodes, we can represent situations in which more than two nodes are implied, independent of the way they are connected through the graph. It is obvious that the representation ability of the extended fuzzy graph goes far from that of the existing tools, so that much more complex situations can be addressed, with a proper modeling of reality. 

**Definition 2** (Extended fuzzy graph [18]) **.** _Let G_ = ( _V_ , _E_ ) _denote a graph, and let µ_ : 2<sup>_V_</sup> _−→_ [0, 1] _denote a fuzzy measure defined over the set of nodes V. An extended fuzzy graph is a triplet G_ � = ( _V_ , _E_ , _µ_ ) _, also called crisp graph with fuzzy measure µ._ 

In the following example, we show how it is possible to represent complex situations with several information sources by means of an extended fuzzy graph. 

**Example 1.** _Let us consider the graph G_ = ( _V_ , _E_ ) _with 4 nodes (Figure 2). We assume some knowledge about the political position of the individuals against a government, represented by the vector O_ = (+, _−_ , +, _−_ ) _, so that if Oi_ = ‘+<sup>_′_</sup> _, the individual i is in favour of the government, and the opposite happens if Oi_ = ‘ _−_<sup>_′_</sup> _. These are strong political opinions, so it is not easy for individuals with opposite ideas to peaceful dialogue. However, when two individuals with the same idea are together, they can discuss peacefully at great length. Let the fuzzy measure µ_ : 2<sup>_V_</sup> _→_ [0, 1] _represent somehow the capacity of each feasible group of elements to discuss depending on their ideology. With the extended fuzzy graph G_<sup>�</sup> = ( _V_ , _E_ , _µ_ ) _we represent the connections between the individuals as well as their ability to peaceful dialogue regarding their political ideas._ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0004-06.png]

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0004-07.png]

**Figure 2.** Extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µ_ ). 

## _2.2. Community Detection Problem_ 

One of the main applications of graphs is related to the community detection problem. Many complex networks usually have an intern modular structure so that the nodes are organized into modules with dense internal connections, scarcely interconnected externally. The goal of community detection problem is to find these hidden structures, i.e., to establish a _good_ partition of the set of nodes. 

Some authors understand the community detection problem as an optimization problem [28]. The modularity _Q_ is one of the most used measures as objective function to be optimized. This measure, whose value is determined by the topology of the network, is used to quantify the goodness of a partition. It was first defined by Newman and Girvan [12] and it is usually denoted by _Q_ . 

Many approaches have been proposed in the last decades to face the community detection problem [7–9,28]. It is worth highlighting the Louvain algorithm [10], one of the most popular methods in this field, proposed by Blondel et al. in 2008. This algorithm performs very well, particularly with large networks, for which good quality nonhierarchical partitions are detected in a very little computing time. It is an iterative multiphase method, based on modularity optimization and local moving [11], for which the variation of modularity, ∆ _Qi_ ( _j_ ) defined in [10], is a key element. This variation represents the gain attained if the node _i_ is moved to the community to which _j_ belongs, and it is calculated in each step of the Louvain algorithm until a maximum of modularity is reached. 

The Louvain algorithm is a key point of the methodology which will be proposed in the following pages, related to the community detection in graphs with additional information. 

**Example 2.** _Let us recall the graph of_ 8 _nodes presented in the introduction (Figure 1). There we affirmed that if the aim is to maximize the modularity, the partition should be P_ = _{{_ 1, 2, 3, 4 _}_ , _{_ 5, 6, 7, 8 _}} (particularly, this partition is obtained with the Louvain algorithm). Observe that, indeed, Q_ ( _P_ ) = 0.3889 _>_ 0.1914 = _Q_ ( _P_<sup>_a_</sup> ) _, where P_<sup>_a_</sup> = _{{_ 1, 4 _}_ , _{_ 2, 3 _}_ , _{_ 5, 6 _}_ , _{_ 7, 8 _}} is a desirable partition that could be obtained if the additional information defined by that vector O were considered._ 

## _2.3. Polarization_ 

In the last few decades, both the concept of Polarization and its measurement have aroused increasing interest in the literature. Due to the new digital technologies, Web 2.0, and social big data analysis, the study of the social conflict is now more reachable than ever. In broader terms, Polarization can be understood as the split of a given society into two different and opposite groups along an attitudinal axis. The measurement of the Polarization is studied in several disciplines [5,29–31]. In this work, we recall the concept of Polarization based on fuzzy sets developed in [6]. Guevara et al. introduced a Polarization measure based on the fuzzy set approach, with which it is possible to avoid the duality Yes/No. Due to the fuzzy sets nature, this measure can deal with numeric, ordinal, or linguistic variables as well. The main argumentation of that work is based on the assumption that “reality is not black and white”. When considering the classical Polarization measures found in the literature, each individual is forced to belong to a specific position along the Polarization axis [5]. 

In [6], Aggregation Operators (AO) [22] are used to aggregate the information. AO were originally defined to aggregate the resulting values of the membership functions of a fuzzy set. Particularly, overlap functions [32] are used in this measure to show the degree _z_ of the intersection of both classes with respect to the object _c_ . On the opposite, grouping functions [33] are used to get the degree _z_ up to which the combination of these classes is supported. Let us detail the characterization of the _JDJpol_ measure. 

We consider the finite set _V_ and the one-dimensional variable _X_ (ordinal or numeric). We assume that _X_ has two extreme and opposite values or poles: _XA_ and _XB_ . Then, regarding the value of each element of _V_ on _X_ , we can measure their membership degree to each of these poles _XA_ and _XB_ . 

These membership degrees are represented by the membership functions _ηXA_ , _ηXB_ : _V −→_ [0, 1], so that for every _i ∈ V_ , _ηXA_ ( _i_ ) and _ηXB_ ( _i_ ) represent the membership degree of the element _i_ to the extreme pole _XA_ and to the extreme pole _XB_ , respectively. 

In this scenario, Polarization exists when almost half the population is placed by the extreme position _XA_ , and the other half is placed by the extreme position _XB_ . In Figure 3, we show an illustrative example of two membership degree functions _ηXA_ and _ηXB_ . 

In this context, in [6] the _JDJpol_ polarization measure was defined as the expected risk of polarization of a given population. In this vein, _JDJpol_ measures the risk of polarization for each pair of individuals _{i_ , _j}_ of a finite set _V_ . The obtained value is given by the summation of all those comparisons between all pairs and its aggregation. This value depends on the following. 

- The closeness of the element _i_ to the pole _XA_ and the closeness of the node _j_ to the pole _XB_ , represented by _ηXA_ ( _i_ ) and _ηXB_ ( _j_ ), respectively. 

- The closeness of the element _j_ to the pole _XA_ and the closeness of the node _i_ to the pole _XB_ , represented by _ηXA_ ( _j_ ) and _ηXB_ ( _i_ ), respectively. 

- The grouping operator _ϕ_ chosen. 

- The overlapping operator _φ_ chosen. 

Let us provide a mathematical definition of the _JDJpol_ measure. 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0006-02.png]

**Figure 3.** Example of bi-polarization. 

**Definition 3** ( _JDJpol_ Polarization measure [6]) **.** _Let V denote a finite set, and let ηXA and ηXB denote the membership functions of the elements of V to the extreme poles XA and XB. Let ϕ_ : [0, 1]<sup>2</sup> _→_ [0, 1] _denote a grouping operator and φ_ : [0, 1]<sup>2</sup> _→_ [0, 1] _denote an overlapping operator. Then, JDJpol measure is defined as_ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0006-05.png]

<!-- Start of picture text -->
JDJpol ( V ,  ηXA ,  ηXB ,  ϕ ,  φ ) = ∑ ϕ � φ ( ηXA ( i ),  ηXB ( j )),  φ ( ηXB ( i ),  ηXA ( j ))� (1)<br>i , j∈V<br>i≤j<br><!-- End of picture text -->

**Remark 1.** _The membership degrees defined by the membership function are always non-negative, particularly those degrees concerning ηXA and ηXB . Then, because of the properties of the grouping and overlapping operators, the measure JDJpol is monotone and non-negative._ 

The performance of _JDJpol_ shows the highest values of Polarization in those cases in which the 50% of the elements are located in one extreme value of the attitudinal axis and the other 50% of the elements are located in the opposite extreme value. This situation is explained in detail in [6]. 

## **3. Networks with Additional Information: The Polarization Extended Fuzzy Graph** 

On the basis of the Polarization measure introduced in defined in [6], in this section we define a new fuzzy measure. We work in the idea of adding some additional information to a given graph. To carry on with it, we assume the existence of a crisp graph _G_ = ( _V_ , _E_ ) and some knowledge about the attitude of the elements of _V_ concerning any particular issue. First, we define a fuzzy measure emanated from the Polarization measure relative to this attitudinal knowledge. This fuzzy measure reveals the fuzzy relations existing between all the pairs of elements of _V_ emanated from the measure _JDJpol_ [6]. 

**Definition 4** (Polarization fuzzy measure _µP−_ ) **.** _Given a unidimensional variable, let V denote a set of n individuals, about which we know the membership degree to the extreme poles of that variable, XA and XB, represented by the membership functions ηXA and ηXB , respectively. Let the functions φ_ : [0, 1]<sup>2</sup> _→_ [0, 1] _and ϕ_ : [0, 1]<sup>2</sup> _→_ [0, 1] _denote a grouping operator [33] and an overlapping operator [32], respectively. Let S denote a subset of V, and let JDJpol_ � _{i_ , _j}_ , _ηXA_ , _ηXB_ , _ϕ_ , _φ_ � = _ϕ_ ( _φ_ ( _ηXA_ ( _i_ ), _ηXB_ ( _j_ )), _φ_ ( _ηXA_ ( _j_ ), _ηXB_ ( _i_ )) _, according to the Equation (1). We define the polarization fuzzy measure µP− as_ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0007-02.png]

**Proposition 1.** _The function µP− characterized in the Definition 4 is a fuzzy measure._ 

**Proof.** To demonstrate this affirmation, we will show that the properties enunciated in the Definition 1 concerning fuzzy measures hold for _µP−_ . 

- _µP−_ (∅) = 0. Trivial. 

- _µP−_ ( _V_ ) = 1. _µP−_ is 1-normalized by definition. 

- Let _A_ , _B ⊆ V_ such that _A ⊆ B_ . Then, _µP−_ ( _A_ ) _≤ µP−_ ( _B_ ). By definition, _JDJpol_ is a monotonic measure, so this property trivially holds. 

**Remark 2.** _Note that previous definition of the polarization fuzzy measure µP− could be reformulated as a summation concerning the different pairs of elements, i.e.,_ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0007-09.png]

<!-- Start of picture text -->
µP− ( S ) = ∑ Pi − , j (3)<br>i , j∈S<br><!-- End of picture text -->

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0007-10.png]

<!-- Start of picture text -->
where<br><!-- End of picture text -->

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0007-11.png]

<!-- Start of picture text -->
� φ ( ηXA ( i ), ηXB ( j )), φ ( ηXB ( i ), ηXA ( j ))�<br>P − (4)<br>i , j = ϕ<br>JDJpol � V ,  ηXA ,  ηXB ,  ϕ ,  φ �<br><!-- End of picture text -->

_Because of the properties of µP− , P_<sup>_−_</sup> _is symmetric, non-negative, normalized, and its main diagonal is null._ 

Because of the interpretation of the measure _JDJpol_ , _Pij_<sup>_−_represents the risk of conflict</sup> concerning the elements _i_ and _j_ , so that _µP−_ represents the capacity of the elements to argue, to trigger conflict and arguments. Therefore, it is a recommended model to properly represent the discrepancy or distance between the individuals. 

**Example 3.** _In this example, we show the calculation of µP− for a given set V with 4 elements. We consider the membership functions ηXA and ηXB defined in Table 1. We consider the functions ϕ_ = max _and φ_ = _product. Results are showed in Table 2._ 

_Note that JDJpol_ ( _V_ ) = 4 _is the amount of arguments among the 4 elements, i.e., the capacity to trigger conflict. These conflicts come from the groups {_ 1, 2 _} {_ 1, 4 _}, {_ 2, 3 _}, and {_ 3, 4 _}._ 

**Table 1.** Membership degree of each element of _V_ to the poles _XA_ and _XB_ . 

|**Element**|**_ηXA_**|**_ηXB_**|
|---|---|---|
|1|1|0|
|2|0|1|
|3|1|0|
|4|0|1|

**Table 2.** Values of the fuzzy measures _µP−_ . 

|_S_|_{_1, 2_}_|_{_1, 3_}_|_{_1, 4_}_|_{_2, 3_}_|_{_2, 4_}_|_{_3, 4_}_|_{_1, 2, 3_}_|_{_1, 2, 4_}_|_{_1, 3, 4_}_|_{_2, 3, 4_}_|_{_1, 2, 3, 4_}_|
|---|---|---|---|---|---|---|---|---|---|---|---|
|_µP−_(_S_)|0.25|0|0.25|0.25|0|0.25|0.5|0.5|0.5|0.5|1|

**Remark 3.** _We can define a measure obtained from the negation of the risk of polarization between two elements. That measure will have an opposite meaning than the capacity obtained from the JDJpol. Let N_ : [0, 1] _→_ [0, 1] _denote a negation aggregator, and let us define_ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0008-03.png]

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0008-04.png]

**Definition 5** (Non-polarization fuzzy measure _µP_ + ) **.** _Given a finite set V, a grouping function ϕ, a conjunction function φ, a negation operator N, and two membership functions ηXA_ , _ηXB_ : _V →_ [0, 1] _, let P_<sup>+</sup> _be the matrix characterized in Equation_ (6) _. Then, from matrix P_<sup>+</sup> _, we can define a measure which represents the capacity of the elements of a set to peacefully dialogue without risk of Polarization:_ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0008-06.png]

<!-- Start of picture text -->
µP + ( S ) = ∑ Pi + , j (7)<br>i , j∈S<br><!-- End of picture text -->

**Remark 4.** _Trivially, µP_ + _is a fuzzy measure._ 

**Example 4.** _We recall Example 3 in order to show the calculation of µP_ + _for a given set V with 4 elements. We consider the membership functions ηXA and ηXB defined in Table 3. We consider the functions ϕ_ = max _, φ_ = _product, and N_ ( _x_ ) = 1 _− x. Results are showed in Table 4._ 

**Table 3.** Membership degree of each element of _V_ to the poles _XA_ and _XB_ . 

|**Element**|**_ηXA_**|**_ηXB_**|
|---|---|---|
|1|1|0|
|2|0|1|
|3|1|0|
|4|0|1|

_Note that JDJ_<sup>�</sup> ( _V_ ) = 2 _is the amount of peaceful dialogues between the 4 elements. These dialogues come from the groups {_ 1, 3 _} and {_ 2, 4 _}._ 

**Table 4.** Values of the fuzzy measures _µP−_ and _µP_ + . 

|_S_|_{_1, 2_}_|_{_1, 3_}_|_{_1, 4_}_|_{_2, 3_}_|_{_2, 4_}_|_{_3, 4_}_|_{_1, 2, 3_}_|_{_1, 2, 4_}_|_{_1, 3, 4_}_|_{_2, 3, 4_}_|_{_1, 2, 3, 4_}_|
|---|---|---|---|---|---|---|---|---|---|---|---|
|_µP−_(_S_)|0.25|0|0.25|0.25|0|0.25|0.5|0.5|0.5|0.5|1|
|_µP_+(_S_)|0|0.5|0|0|0.5|0|0.5|0.5|0.5|0.5|1|

Once we have defined two opposite models to represent the capacity of a set of elements to argue/dialogue, we define a new representation model: the polarization extended fuzzy graph. It combines the ability of a crisp graph to represent a set of elements connected to each other, with the representation of the synergies between these elements, regardless theirs connections. Therefore, from a crisp graph, two membership functions, and two aggregation operators, we can define a polarization extended fuzzy graph, a tool which sets light on the modeling of reality. 

**Definition 6** (Polarization extended fuzzy graph) **.** _Let G_ = ( _V_ , _E_ ) _denote a crisp graph, whose nodes set is V and whose edges set is E. Let ηXA and ηXB denote the membership functions of the elements of V concerning the extreme poles XA and XB. Let functions ϕ_ : [0, 1]<sup>2</sup> _→_ [0, 1] _and φ_ : [0, 1]<sup>2</sup> _→_ [0, 1] _denote a grouping and a conjunction operator, respectively. Let µP−_ : 

2<sup>_V_</sup> _→_ [0, 1] _according denote the fuzzy measure characterized in the Equation_ (2) _. Then, the triplet G_ � = ( _V_ , _E_ , _µP−_ ) _is a polarization extended fuzzy graph._ 

Note that the representation ability of the polarization extended fuzzy graph goes far from the modeling provided by other tools as for example, a fuzzy graph. Let us show a toy example. 

**Example 5.** _We consider the graph G_ = ( _V_ , _E_ ) _shown in the Figure. Let the membership functions_ � _ηXA_ (1), . . . , _ηXA_ (8)� = (1, 0, 0, 1, 1, 1, 0, 0) _and_ � _ηXB_ (1), . . . , _ηXB_ (8)� = (0, 1, 1, 0, 0, 0, 1, 1) _define the membership degree of each element of V to the poles XA and XB, respectively. We consider ϕ_ = max _and φ_ = _product. In Figure 4, we show a representation of the polarization extended fuzzy graph G_<sup>�</sup> = ( _V_ , _E_ , _µP−_ ) _._ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0009-05.png]

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0009-06.png]

**Figure 4.** Polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP−_ ). 

It may seem that the polarization extended fuzzy graph has a weak point related to the high complexity concerning the definition of the corresponding fuzzy measure _µP−_ . Nevertheless, we will show some desirable properties of it, which facilitate the handling of _G_ �. The most important is about the additivity, as it is shown below. 

**Proposition 2.** _µP− is a_ 2 _-additive fuzzy measure._ 

**Proof.** We base this demonstration on an asseveration found in [34], where Grabisch demonstrated that a fuzzy measure _µ_ is 2-additive if and only if, for all _S ⊆ V_ , it can be defined as a linear combination _µ_ ( _S_ ) = ∑ _i_<sup>_n_</sup> =1<sup>_aixi_+ ∑</sup> _{i_ , _j}⊂S_<sup>_aijxixj_, where</sup><sup>_xi_=1 if</sup><sup>_i∈_</sup> _S_ , and _xi_ = 0 otherwise. 

For every _i ∈ V_ , we define _ai_ = 0, and for every _i_ , _j ∈ V_ such that _i̸_ = _j_ , we define _aij_ = _Pij_<sup>_−_.Then,accordingtotheEquation(2),</sup><sup>_µP−_(</sup><sup>_S_)=∑</sup><sup>_i_,</sup><sup>_j∈S P_</sup> _ij_<sup>_−_=∑</sup><sup>_i_,</sup><sup>_j∈V P_</sup> _ij_<sup>_−xixj_=</sup> ∑ _i_<sup>_n_</sup> =1<sup>_ai_+ ∑</sup> _i_ , _j∈V_<sup>_aijxixj_.</sup> 

**Proposition 3.** _µP− is closed for convex linear combinations:_ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0009-13.png]

<!-- Start of picture text -->
m<br>∑ αkµ  � P−k<br>µ (∑ mk =1 αk  � P−k ) =<br>k =1<br><!-- End of picture text -->

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0009-14.png]

<!-- Start of picture text -->
where  ∑ m k =1 P � −k = P−k and ∑ m k =1 αk = 1 .<br><!-- End of picture text -->

**Proof.** According to Equation (2), and assuming that _xi_ = 1 if _i ∈ S_ , and _xi_ = 0 otherwise, we have 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0009-16.png]

**Remark 5.** _As a particular case of the Proposition 3, it holds that µP is fixed for the mean as follows:_ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0010-03.png]

<!-- Start of picture text -->
µP− 1 + µP− 2<br>= µ P− 1+ P− 2<br>2 2<br><!-- End of picture text -->

Note that all the points and properties enunciated with respect to _µP−_ also apply to _µP_ + . Then, _µP_ + is a 2-additive fuzzy measure. Particularly, we emphasize in the definition of the non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ + ), concerning a crisp graph and a non-polarization fuzzy measure. 

**Definition 7** (Non-polarization extended fuzzy graph) **.** _Let G_ = ( _V_ , _E_ ) _denote a crisp graph, whose nodes set is V and whose edges set is E. Given a unidimensional variable X with two extreme poles XA and XB, let µP_ + _the non-polarization fuzzy measure characterized in the Definition 5. Then, the triplet G_<sup>�</sup> = ( _V_ , _E_ , _µP_ + ) _is a non-polarization extended fuzzy graph._ 

**Example 6.** _We recall Example 5, but in this case we focus on the measure µP_ + _. Therefore, we have the graph G_ = ( _V_ , _E_ ) _and membership functions_ � _ηXA_ (1), . . . , _ηXA_ (8)� = (1, 0, 0, 1, 1, 1, 0, 0) _and_ � _ηXB_ (1), . . . , _ηXB_ (8)� = (0, 1, 1, 0, 0, 0, 1, 1) _. We consider ϕ_ = max _and φ_ = _product, and N_ ( _x_ ) = 1 _− x. Then, the non-polarization extended fuzzy graph G_<sup>�</sup> = ( _V_ , _E_ , _µP_ + ) _is shown in Figure 5, in which we show structure of the crisp graph and the matrix P_<sup>+</sup> _concerning µP_ + _._ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0010-07.png]

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0010-08.png]

**Figure 5.** Non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ + ). 

Note that the measure _JDJpol_ quantifies the distance or discrepancy between all pairs of elements _i_ , _j_ of a given set of individuals _V_ , i.e., the risk of polarization. Therefore, its negation _JDJ_<sup>�</sup> _pol_ can be understood as the minimum risk of polarization for a given population or community. On this assumption, if we consider the non-polarization fuzzy measure _µP_ +, grouping nodes according to this criterion allows us to build communities with minimum risk of conflict. These communities detected in the non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ + ) present a structure that better fixes reality than those communities built only by the relations between nodes. 

As the aim of this paper is related to community detection problems, hereafter we will focus on the non-polarization fuzzy measure _µP_ + and the corresponding matrix _P_<sup>+</sup> . Both tools allow us to manage the synergies between the nodes. To simplify the notation, we consider _µP_ = _µP_ + and _P_ = _P_<sup>+</sup> . 

## **4. A Parametric Approach to Community Detection Problem Based on Polarization Measures and Weighted Mean** 

Many complex networks show a modular structure so that the individuals are organized into modules with dense internal connections. Numerous examples can be found: in the field of social networks, groups of related users according to their interests or background; in any citation network, groups of connected papers concerning one particular issue; in a recommendation network, set of similar services or offers; and in metabolic networks, connected biochemical pathways [9,35,36]. Due to the increasingly demand for all these real-life applications among many others, having a consistent community structure helps to understand the main characteristics, functions, and topology of these 

systems. So that, a good understanding of the community structure hidden in a complex network may be helpful for better analysis and exploitation of the data in an effective way [37,38]. 

Complex networks are usually represented by graphs. One of their most popular applications is devoted to the resolution of community detection problems, whose main goal is to find a _good_ partition of a given network. A partition of a graph _G_ = ( _V_ , _E_ ) is a decomposition of the set of nodes _V_ into subgroups known as communities or clusters whose composition depends on the similarity between the objects considered, i.e., a division of the set of nodes into groups that are densely intra-connected, whereas sparsely connected with the rest of the graph [13,39,40]. 

Classical algorithms proposed in this field are based on topological information and on the structure of the network considered. Nevertheless, it is undeniable that in the process of modeling the reality by means of a network for subsequent groups search, there is lot of knowledge and information that are not considered in the grouping process. Several authors agree on the importance of adding some additional information to the structure represented by a graph to enrich the communities detected [15,41–43]. In this work, the problem addressed by Gutiérrez et al. [18–20,44–47] about the detection of communities in extended fuzzy graphs is particularly interesting. They proposed a methodology to analyze independently the structural information of the graph and the knowledge represented by the fuzzy measure when grouping the nodes. 

We approach the community detection problem based on fuzzy measures including this information about the relations among the individuals emanating from that knowledge about the respective positions in any attitudinal axis. These relations will be considered in terms of Polarization measures built from the _JDJpol_ measure. Then, the base of the problem here addressed is a non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _G_ = ( _V_ , _E_ ), _µP_ ). Note the increment of cohesiveness procured in the groups by considering additional information independent of the topology. Note that we consider the non-polarization fuzzy measure _µP_ = _µP_ + instead of the polarization fuzzy measure _µP−_ in order to fix an scenario in which all the components of _G_<sup>�</sup> , _A_ and _µP_ , have the same somewhat “positive” nature. 

To face this problem, we work inspired by the idea developed in the Additional Louvain algorithm (see in [19]), based on the Louvain algorithm [10]. The key point is to distinguish two different roles within the input parameters: one of them, to establish the neighbor relations, and the other, to calculate the variation of the modularity. The first role will be played by the adjacency matrix of the graph, _A_ , so that only those nodes that are connected in _G_ can be in the same group. On the other hand, we suggest to consider a combination of the two components of the non-polarization extended fuzzy graph _G_<sup>�</sup> as basis to calculate the variation of modularity, in order to incorporate the additional information. Then, having a crisp graph _G_ , the two membership functions _ηXA_ and _ηXB_ , the operators _ϕ_ (grouping), and _φ_ (overlapping) and considering the negation function _N_ , or what is the same, a non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ ), we propose a new methodology that is summarized as follows. 

1. Obtain the non-polarization fuzzy measure _µP_ related to the set _V_ from the parameters _ηXA_ , _ηXB_ , _ϕ_ , _φ_ and _N_ , according to Equation (7). 

2. Summarize _µP_ into a matrix, _F_ . 

3. Define the matrix _M_ = _θ_ ( _A_ , _F_ ), where _θ_ : Π( _n_ )<sup>2</sup> _→_ Π( _n_ ) is a matrix aggregator used to combine two matrices into a single one. 

4. Apply the Louvain algorithm by distinguishing the role of the matrices _A_ and _M_ : _A_ is used to find the neighbor relations, _M_ is used to calculate the variation of modularity. 

**Remark 6.** _In this proposal, we suggest the use of a matrix aggregator θ. Nevertheless, any other operator could be applied instead._ 

The definition of the matrix _F_ , as an aggregation of the non-polarization fuzzy measure _µP_ , should be closely related to the problem addressed. We suggest a particular characterization of it, based on the calculation of the weighted graph associated with _µP_ . This matrix is a highly recommended tool for fuzzy measures manipulation and visualization, which summarizes the knowledge about the capacity of the elements into _n_<sup>2</sup> data set. The definition of this graph is based on the Shapley value [48], particularly in its characterization related to fuzzy measures [49]. 

**Definition 8** (Weighted graph associated with a fuzzy measure _Gµ_ [18,19]) **.** _Let µ_ : 2<sup>_V_</sup> _→_ [0, 1] _denote a fuzzy measure defined over the finite set V, and let ξ_ : [ _−_ 1, 1]<sup>2</sup> _→_ [0, 1] _denote a bivariate aggregation operator. We consider Shi_ ( _µ_ ) _, the Shapley value of the individual i ∈ V in coalition with all the elements of V regarding their relation in µ; analogously, Shi_<sup>_j_(</sup><sup>_µ_)</sup><sup>_denotes the_</sup> _Shapley value of the individual i in coalition with all the elements of V\{j}, regarding µ. Then, the weighted graph associated with the fuzzy measure µ, denoted by Gµ, is that whose adjacency is represented by the matrix F, where_ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0012-04.png]

<!-- Start of picture text -->
Fij = ξ � Shi ( µ )  − Shi j ( µ ),  Shj ( µ )  − Shi j ( µ ) � (8)<br><!-- End of picture text -->

In our specific proposal of the method to find communities in a non-polarization extended fuzzy graph, we suggest summarizing the non-polarization fuzzy measure _µP_ into the matrix _F_ , with adjacency of its associated weighted graph. To formally establish this method, let us define it as an algorithm, named Polarization Louvain, whose pseudocode can be found in Algorithm 1. 

The key point to approach a clustering process in a non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ ) is the calculation of the weighted graph associated with _µP_ . The calculation of the Shapley value on which it is based is a process that usually reaches exponential complexity. Nevertheless, we will show that this problem does not apply when considering _µP_ , for which we have demonstrated in Proposition 2 that it is a 2-additive fuzzy measure. 

**Proposition 4.** _Let µP denote the non-polarization fuzzy measure related to set V obtained from the membership functions ηXA and ηXB , the aggregation operators ϕ and φ, and the negation operator N, according to Definition 5, so that P is the matrix obtained from these parameters according to Equation_ (6) _. The following holds for µP._ 

_1._ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0012-09.png]

<!-- Start of picture text -->
Shi ( µP ) = ∑ Pik<br>k∈V<br><!-- End of picture text -->

_2._ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0012-11.png]

<!-- Start of picture text -->
Shi j ( µP ) = ∑ Pik = ∑ Pik − Pij<br>k∈V\{j} � k∈V �<br><!-- End of picture text -->

**Algorithm 1** _Polarization Louvain_ 1: **Input** : <u>�</u> _A_ , _ηXA_ , _ηXB_ , _ϕ_ , _φ_ <u>�;</u> 2: **Output** : _P_ ; 3: **Preliminary** 4: _µP ←_ � _ηXA_ , _ηXB_ , _ϕ_ , _φ_ , _N_ �; 5: _Fij_ = _ξ_ � _Shi_ ( _µP_ ) _− Shi_<sup>_j_(</sup><sup>_µP_),</sup><sup>_Shj_(</sup><sup>_µP_)</sup><sup>_−Shi_</sup> _j_<sup>(</sup><sup>_µP_)</sup> �, for all _i_ , _j ∈ V_ ; 6: _M ← θ_ ( _A_ , _F_ ); 7: _Ci ←{i}_ , _∀i ∈ V_ (each node is an isolated community); 8: _P ←_ (1, 2 . . . , _n_ ) (initial partition); 9: **end Preliminary** 10: **Phase 1** 11: � _o_<sup>1</sup> , . . . , _o_<sup>_i_</sup> , . . . , _o_<sup>_n_�</sup> _← perm_ ( _V_ ); 12: _stop ←_ 0; 13: **while** ( _stop_ == 0) **do** 14: _stop ←_ 1 15: **for** ( _i_ = 1) **to** ( _n_ ) **do** 16: _H_ � _o_<sup>_i_�</sup> _←_ ( _e_ 1, . . . , _eh_ ) (find all the neighbours of _o_<sup>_i_</sup> in _A_ ); 17: **for** ( _j_ = 1) **to** ( _h_ ) **do** 18: Compute ∆ _Qoi_ ( _ej_ ) in _M_ ; 19: **end for** 20: _j_<sup>_∗_</sup> _←_ � _eℓ |_ ∆ _Qoi_ ( _j_<sup>_∗_</sup> ) = max �∆ _Qoi_ ( _eℓ_ )�<sup>�</sup> ; _ℓ∈{_ 1..., _h}_ 21: **if** (∆ _Qoi_ ( _j_<sup>_∗_</sup> ) _>_ 0) **then** 22: _CP_ ( _oi_ ) _← CP_ ( _oi_ ) _\{o_<sup>_i_</sup> _}_ ; 23: _CP_ ( _j∗_ ) _← CP_ ( _j∗_ ) _∪{o_<sup>_i_</sup> _}_ ; 24: _P_ � _o_<sup>_i_�</sup> _← P_ ( _j_<sup>_∗_</sup> ); 25: _stop ←_ 0; 26: **end if** 27: **end for** 28: **end while** 29: **end Phase 1** 30: **Phase 2** 31: Aggregate _A_<sup>_∗_</sup> from _A_ (nodes of _A_<sup>_∗_</sup> are the communities found in Phase 1); 32: Aggregate _M_<sup>_∗_</sup> from _M_ (nodes of _M_<sup>_∗_</sup> are the communities found in Phase 1); 33: **if** ( _A_<sup>_∗̸_</sup> = _A_ ) **then** 34: _A ← A_<sup>_∗_</sup> ; 35: _M ← M_<sup>_∗_</sup> ; 36: Compute **Phase 1** and **Phase 2** ; 37: **end if** 38: **end Phase 2** 39: **return** ( _P_ ); 

<!-- teks mentah halaman 13: sebagian isi halaman ini tidak tertangkap parser -->
Mathematics 2021, 9, 443 13 of 27 Algorithm 1 Polarization Louvain 1: Input:  A, ηXA, ηXB, ϕ, φ  ; 2: Output: P; 3: Preliminary 4: µP ←  ηXA, ηXB, ϕ, φ, N  ; 5: Fij = ξ  Shi(µP) −Shj i(µP), Shj(µP) −Shi j(µP)  , for all i, j ∈V; 6: M ←θ(A, F); 7: Ci ←{i}, ∀i ∈V (each node is an isolated community); 8: P ←(1, 2 . . . , n) (initial partition); 9: end Preliminary 10: Phase 1 11:  o1, . . . , oi, . . . , on ←perm(V); 12: stop ←0; 13: while (stop == 0) do 14: stop ←1 15: for (i = 1) to (n) do 16: H  oi ←(e1, . . . , eh) (ﬁnd all the neighbours of oi in A); 17: for (j = 1) to (h) do 18: Compute ∆Qoi(ej) in M; 19: end for 20: j∗← n eℓ| ∆Qoi(j∗) = max ℓ∈{1...,h}  ∆Qoi(eℓ) o ; 21: if (∆Qoi(j∗) > 0) then 22: CP(oi) ←CP(oi)\{oi}; 23: CP(j∗) ←CP(j∗) ∪{oi}; 24: P  oi ←P(j∗); 25: stop ←0; 26: end if 27: end for 28: end while 29: end Phase 1 30: Phase 2 31: Aggregate A∗from A (nodes of A∗are the communities found in Phase 1); 32: Aggregate M∗from M (nodes of M∗are the communities found in Phase 1); 33: if (A∗̸ = A) then 34: A ←A∗; 35: M ←M∗; 36: Compute Phase 1 and Phase 2; 37: end if 38: end Phase 2 39: return(P);

**Proof.** We prove the point 1, so that the demonstration of 2 is analogous. 

It is based on an alternative characterization of the Shapley value [50,51] in which, _∀i ∈ V_ , the corresponding Shapley index can be calculated as the average of the marginal contributions in all the permutations of the original set _V_ , i.e., 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0014-04.png]

<!-- Start of picture text -->
Shi = n 1 ! ∑ [ µ ( pred ( i ) +  {i} )  − µ ( pred ( i ))]<br>o∈π ( n )<br><!-- End of picture text -->

where _pred_ ( _i_ ) denotes the set of predecessors of _i_ in the order _o_ and _π_ ( _n_ ) denotes the set of all the possible permutations of a set with _n_ elements. 

According to Equation (7), 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0014-07.png]

<!-- Start of picture text -->
n n n<br>µ ( pred ( i ) +  {i} ) = ∑ ∑ Pjkxjxk  + ∑ ( Pik  +  Pki ) xk<br>k =1 j =1 k =1<br><!-- End of picture text -->

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0014-08.png]

<!-- Start of picture text -->
n n<br>µ ( pred ( i )) = ∑ ∑ Pjkxjxk<br>k =1 j =1<br><!-- End of picture text -->

being _xj_ = 1 if _j ∈ pred_ ( _i_ ), and _xj_ = 0 otherwise . 

So that, 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0014-11.png]

<!-- Start of picture text -->
n n n n n n<br>Shi = n 1 ! ∑ ∑ ∑ Pjkxjxk  + ∑ ( Pik  +  Pki ) xk − ∑ ∑ Pjkxjxk = n 1 ! ∑ ∑ ( Pik  +  Pki ) xk<br>o∈π ( n )� k =1 j =1 k =1 � � k =1 j =1 � o∈π ( n ) k =1<br><!-- End of picture text -->

For a half of the orders _o ∈ π_ ( _n_ ), it is true that _k ∈ pred_ ( _i_ ), so, for a half of the values of the previous summation, _xk_ = 1. Therefore, 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0014-13.png]

<!-- Start of picture text -->
1 n n<br>∑ ( Pik  +  Pki ) xk = 1 ∑ ( Pik  +  Pki )<br>n ! ∑ 2<br>o∈π ( n ) k =1 k =1<br><!-- End of picture text -->

By definition, _P_ is symmetric, and its main diagonal is null. Therefore, _Pik_ = _Pki_ and _Pii_ = 0. Then, 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0014-15.png]

<!-- Start of picture text -->
1 n n n<br>∑ ( Pik  +  Pki ) = 1 ∑ 2 Pik = ∑ Pik = ∑ Pik<br>2 2<br>k =1 k =1 k =1 k∈V<br><!-- End of picture text -->

As a consequence of the Proposition 4, the following result holds for _µP_ . 

**Proposition 5.** _Let µP denote the non-polarization fuzzy measure related to set V obtained from the membership functions ηXA and ηXB , the aggregation operators ϕ and φ, and the negation operator N, according to Definition 5, so that P is the matrix obtained from these parameters according to Equation_ (6) _. Let i_ , _j ∈ V denote two individuals. Then, the following applies._ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0014-18.png]

<!-- Start of picture text -->
1. Shi ( µP )  − Shi j ( µP ) = Pij<br>2. Shj ( µP )  − Sh i j ( µP ) = Pji<br><!-- End of picture text -->

**Proof.** We prove the point 1, so that the demonstration of 2 is analogous. As it is demonstrated in the Proposition 4, 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0014-20.png]

<!-- Start of picture text -->
1. Shi ( µP )  − Shi j ( µP ) = ∑ Pik − ∑ Pik − Pij = ∑ Pik − ∑ Pik  +  Pij = Pij<br>k∈V � k∈V � k∈V k∈V<br><!-- End of picture text -->

At this point, it is trivial to represent the closeness between different pairs of elements according to their attitude concerning a particular issue. Then, as _µP_ is the corresponding non-polarization fuzzy measure based on the Polarization measure _JDJpol_ , we assume that the closeness between two individuals concerning its attitude about one issue can be represented by the weighted graph associated with _µP_ , i.e., with the corresponding adjacency matrix of _GµP_ , calculated as 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0015-03.png]

**Remark 7.** _Note that because of P’s symmetry, if the chosen aggregation operator φ is of the type max, min, average among others, then Fij_ = _Pij, ∀i_ , _j ∈ V._ 

So far, we have summarized all the knowledge modeled by the non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ ) into two independent matrices, _A_ and _F_ . This process/tools could be applied in many fields, as, for example, problems about centrality, link prediction or propagation. 

It is crucial to be clear about the interpretation of the matrices _A_ and _F_ (or _P_ in any case). On the one hand, _A_ represents the direct connections between the elements of _V_ ; it is well accepted that nodes tightly-knit connected should be connected, so it can be seen that the connections shown in _A_ are “positive”. On the other hand, we have already mentioned that, because of the characterization of _µP_ (and thus of _P_ / _F_ ), it is related to the synergies or closeness between the elements. Then, we can conclude that both matrices _A_ and _F_ have “positive” meanings, so that nodes for which both matrices (or even one of them if it is fair enough) define high values, should be together. 

Let us illustrate the performance of the Polarization Louvain method with a toy example. In this case, we combine the matrices _A_ and _F_ by means of a linear combination ( _θ_ ( _A_ , _F_ ) = _γA_ + (1 _− γ_ ) _F_ ). In our opinion, it is an smart way to assign a weight or importance to each component of the _G_<sup>�</sup> . Note that, when _γ_ = 1, the additional information is not considered. In this case, both the search of neighbor relations and the modularity variation are calculated over the matrix _A_ , so that the Polarization Louvain algorithm is exactly the same than the Louvain algorithm. 

**Example 7.** _Let us consider the graph G_ = ( _V_ , _E_ ) _whose adjacency matrix is A, and let us assume some knowledge about the position of the elements of V in any attitudinal axis modeled, in the sense that we know the membership degree of all the individual in V to the poles XA and XB, represented by the membership functions ηXA and ηXB , respectively. These values are showed in Table 5. From this knowledge, and considering the operators ϕ_ = max _and φ_ = _prod and N_ ( _x_ ) = 1 _− x, we define the fuzzy measure µP, and therefore the matrix P (Equation_ (7) _)._ 

**Table 5.** Membership degree of each node of _V_ to the poles _XA_ and _XB_ . 

|**Vertex**|**_ηXA_**|**_ηXB_**|
|---|---|---|
|1|0.022|0.878|
|2|0.756|0.144|
|3|0.751|0.099|
|4|0.5|0.5|
|5|0.001|0.989|
|6|0.102|0.888|
|7|0.889|0.112|

_Due to the properties of P, we have that F_ = _P, so the characterization of µP is straightforward. At this point, we have the non-polarization extended fuzzy graph G_<sup>�</sup> = ( _V_ , _E_ , _µP_ ) _, so that, being γ ∈_ [0, 1] _a balancing factor, and considering the aggregation function θ_ ( _A_ , _F_ ) = _γA_ + (1 _− γ_ ) _F_ = _γA_ + (1 _− γ_ ) _P, we apply the Polarization Louvain algorithm, being A and P the_ 

_matrices showed in Figure 6. In Figure 7, we show the partitions obtained for several values of γ. Note how the way in which the nodes are organized changes depending on the importance assigned to the information represented by P (i.e., F) about the closeness between the nodes._ 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0016-03.png]

**Figure 6.** Matrices _A_ and _P_ . 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0016-05.png]

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0016-06.png]

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0016-07.png]

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0016-08.png]

<!-- Start of picture text -->
( a )  γ  = 1 (Louvain algorithm) ( b )  γ  = 0.5 ( c )  γ  = 0<br><!-- End of picture text -->

**Figure 7.** Partitions of _G_<sup>�</sup> = ( _V_ , _E_ , _µ_ ) obtained with the Polarization Louvain algorithm. 

## **5. A Real Case: The Impact of the COVID-19 Pandemic in the Organization of the People** 

## _5.1. Experiment Design: Sources and Methodology_ 

We briefly explain the case of study in the following. The nodes and theirs relations considered in this work have been obtained from the social network Twitter, particularly from some posts recorded along the state of alarm imposed by the central government in Spain (from 16 March 2020 until 29 June 2020). All data downloaded relate to the COVID-19 pandemic and the political situation in that country, concerning the management of the sanitary situation by the Spanish government. Each element of that data set represents an influential and verified account. 

It is well known by popular knowledge that Twitter is one of the trendiest online social networks, where millions of users debate about any social or political topic, among many others. For this research, we have used the retweet (RT) network. A RT is a post derived from the action of any user to replicate a given tweet or message of another user to spread that content with his/her followers. In the literature, the RT network has been commonly used as a directed network [52], so that if the original tweet is written by an user _i_ and then _j_ RT it, then there is a connection with directionality, which represents the action of each user. Nevertheless, in our case we understand it as an non-directed network in this sense: it is not of our matter to know the directionality of a connection (who posts the tweet and who RT it), but rather to focus on the content. In this vein, once a given user _j_ RT a tweet of _i_ , what is important to us is the intention of _j_ to transmit and spread that content. In broader terms, we can assume that _j_ agrees with the content and spreads the word to make the tweet visible and influential over the people. Our aim is to know the user’s political attitude towards the Spanish government measuring their attitude reflected on the tweets. Therefore, no directionality is needed. 

All data were downloaded from Twitter, using its API by R-Studio, with the package “rtweet” [53] in 5 rounds along the state of alarm in Spain. 

_▷_ 1st round: “2020-03-16” – “2020-03-23”. _▷_ 2nd round: “2020-04-06” – “2020-04-21”. _▷_ 3rd round: “2020-05-07” – “2020-05-22”. _▷_ 4th round: “2020-06-03” – “2020-06-15”. _▷_ 5th round: “2020-06-14” – “2020-06-29”. 

The criteria we used to download the tweets were related to the considerations of those keywords which are mainly composed by the main political parties in Spain as well as their leaders: 

_psoe OR pp OR vox OR ciudadanos OR gobierno OR podemos OR españa OR sanchezcastejon OR vox_es OR pabloiglesias OR pablocasado_ OR santi_abascal OR inesarrimadas OR CiudadanosCs OR populares OR estadodealarma_ 

After the downloading phase, we obtained 4.895,747 tweets, about which we know, among other points, who posted it and who retweeted it. Then, manual encoding was applied in a sample of those tweets to fix the points: 

- (1) To detect and filter all those tweets included on our database which do not correspond to our goals (Feature: **TOPIC** ). 

- (2) To encode each tweet as (a) detractor, (b) neutral, or (c) supporter of the Spanish government (Feature: **POSITION** ). 

The manual encoding was applied to a random sample of 1500 tweets for each round mentioned above. To carry on with it, we analyzed the subject matter of the tweet. As we are considering extreme positions, from our personal knowledge about the political position, it is not complicated to decided whether the message of a tweet is in favor of the government, against it, or neutral. Note the importance of encoding by rounds due to the dynamic nature of debates on online social networks, in which words or events can change over time despite being debating about one specific topic. Once the data were encoded, we applied text classification with machine learning algorithms in order to tackle the full content of our database. 

According to the work in [54], _Linear Support Vector Machines_ are recognized to be one of the best machine learning algorithms for text classification. So that, after the _tokenization_ phase and the removal of _stopwords_ , we converted our text into a _tf-idf_ matrix. This type of matrices presents all the different words which appeared on the corpus on the columns, and the strings (tweets in our case) on the rows. The simplest _dfm_ matrix is an occurrence matrix with 0 if a given word does not appear on the tweet and 1 if it does. However, _tf-idf_ matrices show values as a result of the product of a term frequency and inverse document frequency for each word of a tweet. So that, as it is a classification problem with the classes _detractor_ (pole _XA_ ) and _supporter_ (pole _XB_ ), the classifier was trained and applied for the feature “TOPIC” and then for the “POSITION”. The results obtained with that process of text classification are showed in the Table 6. Note that the final scores recorded for “POSITION” are the two probabilities for being a “detractor” or “supporter” tweet towards the Spanish government. In this case, the “neutral” category is omitted in order to get a variable with two poles, assuming that probabilities close to 0.5 correspond to the “neutral” category. To carry on with this phase, we used the R-package _e1071_ , where all these methods of text classification are implemented [55]. 

In Table 6, we show an analysis in which the following indices have been considered: _PRECISION_ , _RECALL_ , _KAPPA_ , _F-SCORE_ , and _AUC_ [56,57]. 

**Table 6.** Linear support vector machine (SVM) performance for features “TOPIC” and “POSITION”. 

|**Round**|**Feature**|**Precision**|**Recall**|**Kappa**|**F-Score**|**AUC**|
|---|---|---|---|---|---|---|
|1|TOPIC|0.8017|0.9322|0.3670|0.8620|0.6583|
|2|TOPIC|0.8167|0.5476|0.5077|0.6556|0.7344|
|3|TOPIC|0.8267|0.7027|0.6187|0.7596|0.8010|
|4|TOPIC|0.7867|0.7090|0.564|0.7457|0.7791|
|5|TOPIC|0.7659|0.8758|0.5216|0.8171|0.7567|
|1|POSITION|0.8492|0.9854|0.4816|0.9122|0.6950|
|2|POSITION|0.8960|0.9619|0.7761|0.9277|0.8780|
|3|POSITION|0.8392|0.8488|0.6675|0.8439|0.8366|
|4|POSITION|0.9133|0.9048|0.8225|0.9090|0.9121|
|5|POSITION|0.8318|0.8600|0.6638|0.8456|0.8335|

Finally, the database derived from the _SVM_ classifier is integrated by 1,208,631 tweets which have been posted or RT by 469,616 different users. To aim for those _influencers_ and verified accounts, we filtered by the following: 

- (a) Tweets with high repercussion on Twitter, considering accounts whose tweets with RT count are placed above the 50 percentile ( _n ≥_ 317). The information about the count of RT is provided by the API. 

- (b) Verified accounts. This information is provided by the Twitter API by means of a logical variable which indicates if a given tweet has been posted/RT by a verified account or not. 

- (c) Accounts with high number of followers, considering accounts whose number of followers is placed above the 50 percentile ( _n ≥_ 21, 779). The information about the number of followers is provided by the API. 

In this manner, 406 users left, mainly politicians, party accounts, and journalists. Then, to get a closed network of users, we matched those accounts that both write or RT any tweet among those 406 accounts. So that in our final data base, 295 users are considered, from whose posts, 657 interactions are derived. Note that these interactions may concern users who are not among the 295 considered, but who have RT some of theirs posts; so that we have a total amount of 454 different users and 657 interactions. Each user will be represented by a node, and each interaction by a non-directed and non-weighted edge. From this information, we build a network _G_ = ( _V_ , _E_ ), so that the each of these 454 accounts is represented by a node of the set _V_ , and the links represents the edges of _E_ . Let us remark that we take into account if it comes the case in which two users interact several times (by means of RT of different tweets), i.e., we work with a weighted graph, so that weight _wij_ of the corresponding edge represents how many time have interacted the users _i_ and _j_ . 

Note that the objects to be classified were not users but tweets, so, for each user, we computed the average score for his/her tweets of being “detractors” and “supporters” (not only considering the original posts, but also the RT). At this end, we finally got, for the 295 users, two specific values of probability for being a “detractor” and for being a “supporter” toward the Spanish government, provided by the SMV method. These distances to the support vector machines for each class of the SMV will be used as membership degree values for each user to compute the _JDJpol_ Polarization measure, which sets the basis of the non-polarization measure _µP_ (Definition 5), which is part of the non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ ) over which we apply the community detection problem. 

For a better understanding of the results, it is important to provide a proper visualization of the network, which comprises a complex process [58]. Having a proper organization and a good representation of the network itself is fundamental for a better understanding and exploitation of the inherent data. To accomplish that, we have used the R package “visNetwork” [59]. 

## _5.2. Results_ 

In this section, we show the computational results obtained when applying the Polarization Louvain algorithm to the data set obtained from Twitter as explained in Section 5.1. To carry on with it, we build a graph from that obtained data set and a fuzzy measure which represents the capacity of the elements to trigger conflict. Originally, this graph had 454 nodes and 657 weighted edges (the list of the interactions between users from which we define the set of edges can be found in GitHub (https://github.com/inmaggp/CommunityDetection-Problem-Based-on-Polarization-Measures.-An-application-to-Twitter-the-COVID19-, accessed on 31 January 2021). Nevertheless, for the clustering process, we focus on its weak component, which contains 261 nodes and 484 weighted edges. The obtained network, _G_ = ( _V_ , _E_ ), with adjacency matrix, _A_ , is showed in Figure 8 (taking into consideration the weight of each edge, the degree of the nodes is represented by their size in the image, so that the bigger nodes will represent the users with the most amount of interactions). Then, considering the membership degrees of each node to the poles _XA_ (being a “detractor” of the Spanish government) and _Xb_ (being a “supporter” of the Spanish government), represented by _ηXA_ and _ηXB_ , respectively, we can calculate the Polarization measure _JDJpol_ (see Definition 3) from which we define the matrix _P_ , according to the Equation (6). The membership degrees considered can be found in GitHub<sup>1</sup> . It provides us the non-polarization fuzzy measure _µP_ which is one of the components of _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ ). Note that the information provided by the non-polarization extended fuzzy graph goes further than that given by a crisp graph. It also includes the knowledge about the position of the nodes of _G_ with respect to an attitudinal axis, an information which cannot be modeled by classical tools. 

The measure _µP_ depends on the selection of a negation operator, _N_ , and two different types of aggregation operators: a grouping function _ϕ_ and an overlapping operator _φ_ . As negation operator, we use _N_ ( _x_ ) = (1 _− x_ ). Concerning the aggregation operators, we use some of the most important operator in this field, having two different scenarios for the aggregation of the membership degrees: (a) _φ_ = min and _ϕ_ = max, and (b) _φ_ = _product_ and _ϕ_ = max. 

Because of the characterization of _P_ , and with _µP_ being a fuzzy measure characterized as in Equation (7), _P_ can be seen also as the adjacency matrix of _GµP_ , _F_ , so we can indistinctly consider both tools. 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0019-06.png]

**Figure 8.** Graph _G_ = ( _V_ , _E_ ). 

We apply the Polarization Louvain algorithm to find communities in the non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ ). Note that the obtained communities will be cohesive with the whole knowledge modeled by it, the structure of the graph as well as the 

additional information modeled by _µP_ . The notion of _what is a community_ will be closely connected with the aggregation operator _θ_ chosen, as well as with the grouping operator _ϕ_ and the overlapping operator _φ_ . Being able to consider the additional information when finding groups allow us to obtain realistic communities much more cohesive with the situation addressed, than those given by other methods which can not analyzed more information besides the structure of the graph. 

To combine the two components of _G_<sup>�</sup> , we work with linear combinations of the matrices _A_ and _P_ assigning them an importance by means of the balancing parameter _γ ∈_ [0, 1], i.e., we consider the matrix _M_ = _θ_ ( _A_ , _P_ ) = _γA_ + (1 _− γ_ ) _P_ . 

The influence of each component of _G_<sup>�</sup> varies depending on the value of _γ_ . For values of _γ_ close to 1, the structural component gains importance, so the groups contain nodes tightly connected in _A_ . On the opposite, when _γ_ is close to 0, the additional information modeled by _µP_ turns decisive in the definition of the communities, so, if it is possible regarding the structure of _A_ , the groups contain nodes with low Polarization level, i.e., nodes whose membership degree to each pole is similar. In this case, those users about whom we can assume similar political viewpoint, will be in the same group. 

We apply the Polarization Louvain algorithm for the two scenarios of grouping/ overlapping functions previously mentioned, and considering the matrix _M_ = _γA_ + (1 _− γ_ ) _P_ , for several values of the importance parameter, _γ_ = 0.5, 0.4, 0.3, 0.2, 0.1, 0. We also compute the Louvain algorithm with matrix _A_ , on whose result, showed in Figure 9, is based our comparison analysis. Note that the performance of the Louvain algorithm matches with the Polarization Louvain algorithm when _M_ = _A_ , ( _γ_ = 1). 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0020-06.png]

**Figure 9.** Partition obtained with the Louvain algorithm in the graph _G_ = ( _V_ , _E_ ). 

Here, we show how the organization of the groups keep changing depending on the importance of each component of _G_<sup>�</sup> in the clustering process. Particularly, for the extreme cases, Louvain (in which there is no additional information) and _γ_ = 0 (in which the additional information gains all the importance), considering the two scenarios previously mentioned about the aggregation operators used. The results are shown in the Figures 10 and 11. In GitHub, we include a file in which we show the obtained partitions for every value of _γ_ considered, as well as the corresponding images. 

Note how, when only the political viewpoint of the users is considered, the graph is divided into two main communities, so that we can easily differentiate between the detractors and the supporters of the Spanish government. 

To measure the goodness of the obtained partitions, we refer to the _JDJpol_ measure. We agree on that a cohesive group should be composed by connected users with similar 

viewpoints. In this sense, we can say that a group is as cohesive as low is its corresponding _JDJpol_ value. 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0021-03.png]

**Figure 10.** Partitions obtained with the Polarization Louvain algorithm in the non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ ). _γ_ = 0; _ϕ_ = max; _φ_ = min. 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0021-05.png]

**Figure 11.** Partitions obtained with the Polarization Louvain algorithm in the non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ ). _γ_ = 0; _ϕ_ = max; _φ_ = _prod_ . 

Note that the partitions obtained when consider several values of _γ_ vary in the number of communities. Then, to compare them, we consider the weighted average of the _JDJpol_ ( _Ci_ ) value of all its communities. Thus, we calculate the Polarization value of the partition _P_ = _{C_ 1, . . . , _Cs}_ as 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0021-08.png]

<!-- Start of picture text -->
∑ i s =1 JDJpol ( Ci )  ∗|Ci|<br>pol ( P ) = (9)<br>� ∑ i s =1 |Ci| �<br>|Ci|> 1<br><!-- End of picture text -->

It is important to put attention on the fact that only the non-isolated communities will be considered to calculate _pol_ ( _P_ ), i.e., groups with more than one element _|Ci| >_ 1; it does not make any sense consider how polarized is one element with respect itself. 

In Tables 7 and 8, we show the _JDJpol_ value of each community in the obtained partitions (only non-isolated communities), as well as the corresponding _pol_ ( _P_ ). For 

each partition, we show the vector ( _JDJpol_ ( _C_ 1), . . . , _JDJpol_ ( _Cs_ )), so that the _i_ th component corresponds with _JDJpol_ ( _Ci_ ). 

**Table 7.** Comparison of the obtained partitions. _ϕ_ = max and _φ_ = min. 

|**_ϕ_ = max**<br>**_φ_ = min**|#**Communitie**<br>**_|Ci| >_ 1**|**s**<br>**(****_JDJ_(****_C_1), . . . ,****_JDJ_(****_Cs_))**|**_pol_(****_P_)**|
|---|---|---|---|
|_Louvain_|14|(0.256, 0.514, 0.253, 0.301, 0.458, 0.377, 0.302, 0.4403, 0.459, 0.349, 0.190, 0.475, 0.108, 0.415)|0.359|
|_γ_=0.5|11|(0.239, 0.259, 0.513, 0.297, 0.377, 0.440, 0.514, 0.257, 0.459, 0.415, 0.455)|0.341|
|_γ_=0.4|8|(0.254, 0.332, 0.259, 0.513, 0.450, 0.514, 0.459, 0.455)|0.348|
|_γ_=0.3|7|(0.304, 0.300, 0.253, 0.513, 0.512, 0.526, 0.246)|0.343|
|_γ_=0.2|8|(0.334, 0.267, 0.444, 0.512, 0.462, 0.440, 0.528, 0.246)|0.330|
|_γ_=0.1|7|(0.323, 0.273, 0.418, 0.482, 0.440, 0.462, 0.246)|0.319|
|_γ_=0|8|(0.302, 0.263, 0.439, 0.463, 0.277, 0.440, 0.462, 0.246)|0.292|

**Table 8.** Comparison of the obtained partitions. _ϕ_ = max and _φ_ = _prod_ . 

|**_ϕ_ = max**<br>**_φ_ =** **_prod_**|**# Communitie**<br>**_|Ci| >_ 1**|**s**<br>**(****_JDJ_(****_C_1), . . . ,****_JDJ_(****_Cs_))**|**_pol_(****_P_)**|
|---|---|---|---|
|_Louvain_|14|(0.218, 0.454, 0.228, 0.261, 0.378, 0.296, 0.261p, 0.359, 0.389, 0.306, 0.168, 0.392, 0.102, 0.258)|0.306|
|_γ_=0.5|11|(0.220, 0.453, 0.190, 0.260, 0.261, 0.296, 0.359, 0.326, 0.382, 0.389, 0.258)|0.299|
|_γ_=0.4|9|(0.214, 0.281, 0.220, 0.453, 0.363, 0.389, 0.369, 0.258, 0.343)|0.292|
|_γ_=0.3|7|(0.257, 0.251, 0.220, 0.453, 0.369, 0.417, 0.343)|0.292|
|_γ_=0.2|7|(0.259, 0.228, 0.453, 0.369, 0.417, 0.249, 0.186)|0.289|
|_γ_=0.1|7|(0.274, 0.228, 0.393, 0.417, 0.369, 0.249, 0.186)|0.277|
|_γ_=0|8|(0.256, 0.224, 0.316, 0.376, 0.199, 0.243, 0.249, 0.186)|0.244|

As it can be seen in previous tables, as well as in Figure 12, the _pol_ ( _P_ ) value related to those partitions obtained with the Polarization Louvain algorithm is lower than the one related to the partition provided by the Louvain algorithm. Then, we can assert that this method provides more cohesive community structures according to the reality modeled. 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0022-08.png]

**Figure 12.** Polarization values of the partition _P_ = _{C_ 1, . . . , _Cs}_ by overlapping operators. 

To illustrate this, in the following figures we show an example of how two pairs of nodes which should belong to the same communities, respectively, are split into four different communities with the Louvain algorithm. On one hand, we have nodes “38” and “115”, both left-wing political parties that teamed back in march 2019. On the other hand, we have nodes “76”, a right-wing political party, and “203”, a member of this political group. After applying the Polarization Louvain algorithm, those pairs are clustered into the same communities (see Figure 13a,b). Let us note that mentioned images are a zoom over the whole network, so not all the edges incident in these nodes are shown. Although it may 

seem that some nodes grouped in the same communities are not connected by edges (for example, nodes “76” and “203” in the image Figure 13b) all of them are properly connected in the network. 

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0023-03.png]

[Gambar: paper/images/Community_Detection_Problem_Based_on_Polarization_Mea_7410c6/hal-0023-04.png]

( **a** ) Nodes “38”, “76”, “115”, and “203” grouped by ( **b** ) Nodes “38”, “76”, “115”, and “203” grouped by Louvain algorithm. Polarization Louvain algorithm. 

**Figure 13.** Zoom of the whole network. 

## **6. Discussion** 

There are several points to be discussed at this end. 

From a theoretical point of view, it is undeniable that complex models fix the reality better than classical tools. Having several criteria to be considered makes the resolution process of a problem more complex, but it is certainly worth it. 

Classically, the methods proposed to find communities in a graph only analyze its structural features. Far from this assumption, in this work we have taken into consideration several aspects inherent to reality, which, with a proper process of modeling and analysis, can be considered as different criteria in the community detection problem. 

Then, we distinguish between different types of information. On the one hand, we deem the crisp knowledge which could be easily related to the classical graphs considered in the literature. This type of knowledge is unalterable and objective, in the sense that it exists and no changes could be made about it. It is the case of the direct connections represented by the edges of a graph. Particularly, in the real case here addressed based on the Online Social Network Twitter, we have worked with the retweet (RT) network. It is composed of objective information directly obtained from the social site. On the other hand, we analyze other types of information sources inherent to the people who discuss in Twitter. A wide range of different aspects could be considered, from the factual issues related to objective knowledge about the people as, for example, the distance that separates them or the common followers, to the more subjective points related to ideology or feelings. 

In the context of great political instability enhanced by the global COVID-19 crisis, we agree on the importance of analyzing the political position of several people who are highly influential on Twitter. The study of feelings, ideology, and political principles, is always a hard matter in which many inaccurate details have to be taken into account. To deal with the vagueness and vagueness related to the analysis of political attitudes, we work with fuzzy measures, added in the modeling process to the crisp graph. In this vein, we work with the non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ ), where _G_ = ( _V_ , _E_ ) is the weighted graph which represents the RT network, and _µP_ is a fuzzy measure which defines relations between the elements of _V_ , depending on their position in a political axis. To define this fuzzy measure, we consider the _JDJpol_ measure, which quantifies the Polarization of a given society. 

Several criteria have to be fixed for the calculation of _JDJpol_ , as, for example, the aggregation operator _φ_ and the grouping function _ϕ_ . In this paper, we have selected 

considered some of the most popular functions in this field, specifically, _ϕ_ = max and _φ ∈{_ min, _product}_ . Note that these operators play an essential role in the value of the _JDJpol_ measure (and also the negation operator _N_ if we are interested in considering the opposite of _JDJpol_ ) and thus in the community detection problem here addressed. Therefore, it would be interesting to analyze how the structure of the partitions keeps changing according to the operators considered. 

In the same manner, the operator _θ_ involved in the Polarization Louvain algorithm impacts on the community structure detected, in terms of how to aggregate both components of a non-polarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ ) (the structure and the closeness between the nodes). We agree on considering linear combinations of the two matrices involved, in order to assign an “importance” to each of them, by means of a balancing or weighting factor _γ ∈_ [0, 1]. This procedure allows us to examine the changes that occurs in the structure of communities, according to the how much influence on its definition each of these components. Then, considering the aggregation _γA_ + (1 _− γ_ ) _P_ , those values of _γ_ which are close to 1 are related to partitions in which the nodes of the same group are densely connected in _G_ , whereas for lower values of _γ_ it is important to maintain together nodes with high values of closeness (without omitting the structure of _G_ ). 

Regarding Polarization values, the Louvain algorithm shows the highest values of Polarization, as it can be seen in the Tables 7 and 8, as well as in the Figure 12. In this work, we propose a new method for community detection, which in our opinion has strong theoretical and applied connotations. The extra-information provided by the measure of Polarization _JDJpol_ matches up with community detection algorithms due to their close conceptual relationship. The fact of adding Polarization scores implies taking into account the similarity between individuals along an attitudinal axis. In this vein, having new information closely related to the purposes for which the community detection algorithms are applied, makes the communities more cohesive with a greater homogeneity degree, so that this construction of the communities fixes better the reality. In our case, the aim is to cluster the nodes according to their position towards the Spanish government. 

## **7. Conclusions** 

In this paper, we work in the definition of a polarization fuzzy measure obtained from a Polarization measure. It is a model to represent the capacity of a set of elements to argue. Then, we introduce a new tool which combines the capacity represented by that polarization fuzzy measure, with the connections between elements modeled by a graph: the polarization extended fuzzy graph. 

In order to handle situations in which the interest is not in the capacity of the elements to argue, but it is in their capacity to peacefully dialogue, we suggest the definition of the non-polarization fuzzy measure. Similarly as it is proposed concerning the polarization fuzzy measure, we introduce the non-polarization extended fuzzy graph, which allows the representation of the capacity to dialogue of a set of elements combined with their connections throughout a graph. 

Then, we address the community detection problem in an extended context regarding the existence of several criteria to be taken into account. On the one hand, we consider the representation of the direct connections between the individuals represented by a crisp network _G_ = ( _V_ , _E_ ). On the other hand, we know the position of all the elements (represented by the nodes) in any attitudinal axis, information not inherent to the structural representation of their connections. 

From this extra-information, understood as the membership degree of each element to two extreme poles, the _JDJpol_ polarization measure is defined, which will be the base of characterization of a non-polarization fuzzy measure _µP_ . Then, we define the nonpolarization extended fuzzy graph _G_<sup>�</sup> = ( _V_ , _E_ , _µP_ ), on which we set the basis of the community detection problem based on fuzzy measures. On this assumption, we address a real case obtained from Twitter. 

The graphic representation of a network reflects the structure of a given set of nodes according to their interactions and behavior. From this point of view, the sociological phenomenon which drive all these interactions is called homophily [60]. According to the concept of homophily, a set of individuals or nodes are grouped and interact with each other according to their similarities. So that the concept of Polarization is emanated from homophily and, more specifically, homogeneity [52], appearing in those scenarios in which a set of nodes or individuals are split into two opposite groups. In this vein, the measurement of Polarization provides the adequate clues for community detection problems. Furthermore, the fuzzy-set theoretical approach provides the appropriate resources in order to tackle this issue from a realistic position. Adding the extra-information provided by _JDJpol_ has a double benefit: (1) it not only allows increasing the homogeneity degree intra-community, but (2) it also provides essential information in those cases where there are some nodes with a non-clear membership with the classical community detection algorithms. Furthermore, note the importance of the aims and hypothesis of the study which should be the same for both, community detection application, and Polarization measurement. Thus, the synergy between community detection algorithm and other measures will be an optimal solution. As a consequence, not only the integration of a given community is more realistic but also the global topographic structure. 

Regarding the construction of the membership degree functions, they can be constructed by different approaches as well as they reflect the proximity of a given individual to the poles. In [6], the authors proposed a triangular membership function where each of the categories used in their example—they apply the measure to a categorical variable— had a given probability of belonging to each pole assuming that the lowest value is one pole and highest is the other. In this case, we use as membership functions the support vector machine classifier outputs, which give us soft information that can be used to know how close each item is to the classes _XA_ and _XB_ . From this soft value we build the membership function of each individual to each pole, obtaining _ηXA_ ( _i_ ) and _ηXB_ ( _i_ ) by which we can know the degree in which a given individual belong to both poles. 

To conclude this final section, we would like to mention some points. One of the most difficult problems in fuzzy sets theory is how to build a membership function. In this work, we need to build _ηXA_ and _ηXB_ , in order to then build the polarization fuzzy measure. In [6], thee authors face the construction of the membership from a fuzzy sets perspective. Nevertheless, it is not the main objective of this paper. In this work, we apply machine learning algorithms which allow us to measure the closeness of each node to each pole. From this information, we can build the membership function of each individual to each pole. Note that this procedure could be replicated easily to other similar situations in which we had the knowledge of some items to the two poles and we apply machine learning techniques to build the membership functions. 

**Author Contributions:** Conceptualization, I.G., J.A.G. and D.G.; methodology, I.G., J.A.G. and D.G; software, I.G. and J.A.G.; validation, D.G., J.C. and R.E.; formal analysis, I.G. and J.A.G.; investigation, I.G. and J.A.G.; resources, I.G., J.A.G., D.G., J.C. and R.E.; data curation, I.G. and J.A.G.; writing— original draft preparation, I.G. and J.A.; writing—review and editing, I.G., J.A.G., D.G., J.C. and R.E.; visualization, I.G. and J.A.G.; supervision, D.G., J.C. and R.E.; project administration, D.G., J.C. and R.E.; funding acquisition, D.G., J.C. and R.E. All authors have read and agree to the published version of the manuscript. 

**Funding:** This research has been partially supported by the Government of Spain, Grant Plan Nacional de I+D+i, MTM2015-70550-P, PGC2018096509-B-I00, TIN2015-66471-P and PID2019-106254RBI00, and the CT17/17-CT18/17. 

**Institutional Review Board Statement:** Not applicable. 

### **Informed Consent Statement:** Not applicable. 

**Data Availability Statement:** MDPI Research Data Policies at https://www.mdpi.com/ethics, accessed on 31 January 2021. 

### **Conflicts of Interest:** The authors declare no conflict of interest. 

## **Abbreviations** 

The following abbreviations are used in this manuscript: 

SNA Social Networks Analysis
