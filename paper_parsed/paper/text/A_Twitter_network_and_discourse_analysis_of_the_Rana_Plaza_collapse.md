---
sumber: paper\A Twitter network and discourse analysis of the Rana Plaza collapse.pdf
doi: 10.1007/s41109-023-00587-y
---

## **Open Access** 

## **RESEARCH** 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0001-04.png]

# A Twitter network and discourse analysis of the Rana Plaza collapse 

Kai Bergermann<sup>1*</sup> and Margitta Wolter<sup>2</sup> 

*Correspondence: kai.bergermann@math.tuchemnitz.de 

1 Faculty of Mathematics, Technische Universität Chemnitz, 09107 Chemnitz, Germany 2 Institute of Communication and Media Studies, Universität Leipzig, 04081 Leipzig, Germany 

#### **Abstract** 

Ten years after the collapse of the Rana Plaza textile factory in Dhaka, Bangladesh that killed over 1000 factory workers, the event has become a symbol for the desolate working conditions in fast fashion producer countries in the global south. We analyze the global Twitter discourse on this event over a three week window around the collapse date over the years 2013–2022 by a mixture of network-theoretic quantitative and discourse-theoretic qualitative methods. In particular, key communicators and the community structure of the discourse participants are identified using a multilayer network modeling approach and the interpretative patterns of the key communicator’s tweets of all years are analyzed using the sociology of knowledge approach to discourse. This combination of quantitative and qualitative methods reveals that the discourse is separated into three phases: reporting, reprocessing, and commemoration. These phases can be identified by the temporal evolution, network-structural properties, and the contentual analysis of the discourse. After the negotiation of the interpretative framework in the reprocessing phase, subsequent years are characterized by its commemorative repetition as well as resulting demands by different international actor groups despite highly fluctuating participants. 

**Keywords:** Twitter, Multilayer networks, Centrality measures, Community detection, Discourse analysis, Temporal discourse evolution 

**Mathematics Subject Classification:** 05C50, 15A16, 62H30, 65F60, 91D10, 91C20 

#### **Introduction** 

The Rana Plaza factory collapse on April 24th 2013 triggered major international repercussions including a large body of scholarly works on topics such as worker’s safety in the textile industry, international corporate law, or social movements for their improvement [1–6]. The online discourse on the Rana Plaza disaster remains largely unexplored although social media communication has become an important part of the general public discourse. Recent social media studies focus on the analysis of online social media platforms such as Twitter by employing quantitative and qualitative methods from various disciplines [7–22]. In this work, we combine quantitative and qualitative methodology to analyze the international Twitter discourse on the Rana Plaza factory collapse. 

The quantitative analysis of this paper builds on tools from complex network science. Complex systems from various disciplines can effectively be modeled by networks 

> © The Author(s) 2023. **Open Access** This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http:// creat iveco mmons. org/ licen ses/ by/4. 0/. 

recording pairwise interactions of their entities [23, 24]. In particular, they form the basis for the quantitative analysis of social networks [25–27]. In recent years, multilayer networks that separately record different types of interactions between the same entities by means of different layers have gained increased attention in many fields including the social sciences [10, 12, 28, 29]. 

Recent decades have witnessed an increased understanding of complex systems by structural and dynamical network measures. Among the most prominent structural network analysis techniques are centrality measures [30–35] and community detection methods [36–39]. In particular, current research efforts focusing on the analysis of social networks such as Twitter heavily rely on the detection of central users [9, 12, 13, 18] and community structure [8, 12, 16, 17]. 

Centrality measures identify and rank the most influential entities in complex networks and some of the earliest contributions in the field were made in the context of social networks [30, 31, 40]. These measures rely on the mathematical formulation of a network in terms of an adjacency matrix and well-studied linear algebraic objects such as eigenvectors are capable of revealing substantial insights into complex systems such as the internet [32–35]. More recently, the class of matrix function-based centrality measures has attracted significant attention [40–44]. One distinguishing feature of these measures is their flexibility to interpolate between the well-established local degree and global eigenvector centrality measures [45]. Recent contributions have generalized eigenvector and matrix function-based centrality measures to multiplex networks, a special class of multilayer networks in which edges across layers are only present between nodes representing the same entity in different layers, cf. e.g., [46–48]. 

Community detection methods, instead, aim at identifying groups of densely connected entities in complex networks that are sparsely connected to other communities [36–39]. One successful concept to obtain such partitions is the maximization of modularity, which compares a given connectivity structure with an idealized community structure described by some null model [36, 37, 49]. The first null model for multilayer networks has been proposed a number of years ago [50]. 

The qualitative analysis of this paper is based on Foucault’s discourse term of knowledge and power [51] as well as Berger and Luckmann’s concept of social constructivism [52]. The sociology of knowledge approach to discourse (SKAD) by Keller combines these two theoretical approaches into the methodological framework employed in this paper [53]. We analyze the content structure in terms of the phenomenal structure of the tweets as well as the subject relations in a chronological analysis [53]. Recent studies using discourse analysis approaches have examined political, corporate, and activist communication on other events such as COVID-19 [19], a Spanish journalist scandal [22], or the 2016 US election [14]. Further discourse analyses focus on different communication strategies of actor groups such as NGOs [7], activists [20], or brands [15]. 

With the theoretical background discussed above, we understand the quantitative analysis as the reconstruction of subject positions, their interactions, and community formation, serving as an example how qualitative and quantitative methodology, e.g., mixed methods complement each other. 

In this work, we combine quantitative network-theoretic and qualitative discoursetheoretic methodology for the analysis of the global Twitter discourse on the Rana Plaza 

factory collapse. We separately analyze three week time windows around the collapse (anniversary) date over ten years, which allows for the detection of the temporal evolution of the discourse. 

The remainder of this paper is organized as follows. Section “Data”  describes the data collection procedure. In Section “Methods” , we introduce the quantitative networktheoretic and qualitative discourse-theoretic methods employed in this work. Section “Results”  describes the results of the analysis before we discuss our findings in Section “Discussion”  and summarize in Section “Conclusion” . 

#### **Data** 

The analysis of this study is based on tweet data of the Twitter discourse on the collapse of the Rana Plaza textile factory in Dhaka, Bangladesh on April 24th 2013. The data was obtained from the Twitter API with a tweet text filter for the term “Rana Plaza”. The tweets come in `json` format containing tweet text, tweet time, tweet ID, user ID, and information on interactions such as retweets, replies, and mentions as mandatory platform-generated fields. Further fields such as user names, locations, descriptions, etc. are mostly optional and provided by the individual users. 

We collected data for the ten years from 2013 in which the event took place until 2022. Each year covers the same time window from April 17th to May 10th around the (anniversary) date April 24th . We refrained from manual data processing, which leaves the possibility of encountering (in practice very rare) off-topic tweet content. 

Our search procedure found a total number of 101, 103 tweets within the time windows detailed above. The tweet numbers are inhomogeneously distributed across the ten years with 15, 522 tweets in 2013 and 22, 322 tweets in 2014 marking the two highest tweet numbers per year. The lowest number of 4888 tweets per year was encountered in year 2019. Figure 2 illustrates the total yearly tweet volumes as well as yearly tweet numbers for certain countries relevant to this study either due to their high tweet volumes or their geographical proximity to the Rana Plaza factory. In addition, Fig. 3 provides daily tweet volumes for all years over time intervals of two hours. 

The analysis of data from discourse participants from all over the world provides an overview on the international community structure, central users, and central, thus potentially contentually relevant tweets. 

#### **Methods** 

This section introduces existing methodology employed to obtain the results of this study. The first illustrations in Section “Tweet statistics”  for exploratory data analysis are obtained by straightforward aggregation of tweet numbers over varying time intervals. The word frequency analysis displayed in Table 2 and discussed in Section “Discussion” is based on a word combination search with two to four words as well as a single word frequency search in MaxQDA, excluding words such as “a” or “the”. Section “Quantitative multiplex network analysis”  describes the quantitative network-theoretic and Section “Qualitative analysis by the sociology of knowledge approach to discourse”  the qualitative discourse-theoretic methods employed in this work before Section “Interplay of quantitative and qualitative methods”  describes how their interplay leads to the results presented in Section “Results” . 

##### **Quantitative multiplex network analysis** 

For the quantitative analysis of the network structure of Twitter user interactions we rely on a multiplex network model [28, 29]. We follow the modeling approach presented by [10] and identify layers with different types of user interactions: retweet, reply, and mention. We construct a separate multiplex network for each year, which allows a comparison of different structural network properties across the years. 

The basis of our network model is the identification of users with nodes and user interactions with edges between pairs of nodes. We use weighted directed edges as each interaction (retweet, reply, and mention) involves two users clearly distinguishable as initiator and recipient. Edge weights correspond to the numbers of each type of interaction between all pairs of users per year. 

To construct the network, we define the node (or vertex) set V that consists of all _n_ users participating in the Twitter discourse of the respective year. Furthermore, we define three intra-layer edge sets E<sup>(1)</sup> , E<sup>(2)</sup> , and E<sup>(3)</sup> denoting the retweet, reply, and mention interactions, respectively. Each of the L = 3 layers is represented by a generally nonsymmetric adjacency matrix **A**<sup>(l)</sup> ∈ R<sup>n×n</sup> with entries 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0004-06.png]

<!-- Start of picture text -->
A (l) wij (l) if interaction l took place between users i and j,<br>ij = 0 otherwise,<br><!-- End of picture text -->

for l = 1, 2, 3, where w<sup>(l)</sup> ij<sup>denotes the number of distinct interactions</sup><sup>_l_initiated by user</sup> _i_ and received by user _j_ , e.g., if user _i_ retweets seven tweets by user _j_ we have **A**<sup>(</sup> ij<sup>1)</sup> = 7 . The final ingredient that completes our multiplex network G = (V, E<sup>(1)</sup> , E<sup>(2)</sup> , E<sup>(3)</sup> , E<sup>˜</sup> ) is the inter-layer edge set E<sup>˜</sup> . It represents interactions of nodes from different layers and in this work we use diagonal all-to-all coupling, i.e., each node is connected to itself in both other layers with weight 1. 

For the quantitative analysis, we use the linear algebraic representation of the multiplex network G in terms of the supra-adjacency matrix **A** ∈ R<sup>nL×nL</sup> defined as 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0004-09.png]

where ω ∈ R denotes a scalar layer-coupling parameter, **0** ∈ R<sup>n×n</sup> the matrix of all zeros, and **I** ∈ R<sup>n×n</sup> the identity matrix. Throughout our analysis, we choose the layer-coupling parameter ω = 1 . As an illustrative example, Fig. 1 shows the intra-layer sparsity structure of the three layers for the year 2014. The blank lower blocks in each layer indicate a set of users that receives user interaction without initiating it. The adjacency matrices for all ten years are publicly available in Matlab and python formats [54]. 

##### **_Matrix function‑based centrality measures_** 

The identification and ranking of influential individuals in networked complex systems is an important area of research in network science. Prominent examples of well-established centrality measures have been developed over past decades [30–32, 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0005-02.png]

**Fig. 1** Sparsity structure of the intra-layer adjacency matrices of year 2014 

34] with PageRank at the heart of Google’s search engine being an example of a centrality measure impacting everyday life [33, 35]. 

A more recently studied class of centrality measures is the class of matrix functionbased centrality measures [40–44]. These can be interpreted as walk-based measures taking all possible connections between all pairs of nodes of the network into account. Matrix function-based centrality measures possess the flexibility to interpolate between local degree and global eigenvector centrality [45] by means of a parameter called α or β that controls how strongly longer walks are weighted. 

In this work, we employ a recently introduced generalization of matrix functionbased centrality measures to multiplex networks [47, 48] for the identification of key actors in the Twitter discourse under investigation. We restrict ourselves to the multiplex version of receiver total communicability [43] defined as 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0005-07.png]

and receiver Katz centrality [40] defined as 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0005-09.png]

where β > 0 and 0 < α < 1/�max with �max the largest eigenvalue of **A** denote the tradeoff parameters mentioned above. Furthermore, **e** i ∈ R<sup>nL</sup> denotes the _i_ th canonical basis vector, **1** ∈ R<sup>nL</sup> the vector of all ones, and exp(β **A**<sup>T</sup> ) and ( **I** − α **A**<sup>T</sup> )<sup>−1</sup> defined by the above matrix power series denote the matrix exponential and resolvent function, respectively [55]. 

In terms of the Twitter interaction networks at hand, these measures can be interpreted as simulating the effectivity of the distribution of information along existing channels in the network. By the choice of total communicability and Katz centrality, (2) and (3) measure the impact that all information distributed by node _i_ has on the entirety of the network. The choice of receiver centralities leads to high rankings of users being retweeted, being replied to, and being mentioned and causes the transpose of **A** in the above definitions. 

For the computation of the vectors exp(β **A**<sup>T</sup> ) **1** and ( **I** − α **A**<sup>T</sup> )<sup>−1</sup> **1** , which contain the measures (2) and (3) for all nodes i = 1, . . . , nL , we employ highly efficient methods from numerical linear algebra, which are described in detail in [48] and implemented in Matlab [56] and python [57]. The centrality results of this paper can be reproduced using publicly available codes [54]. 

The quantities ultimately used in our analysis and displayed in Fig. 4 are one TC and one KC centrality value for each Twitter user per year. These are easily obtained from (2) and (3) by marginal node centralities, i.e., the addition of each node’s centralities from the three layers [46–48]. Throughout our computations, we use the parameters α = 0.5/�max and β = 2/�max. 

##### **_The Louvain community detection method_** 

A second structural network feature of tremendous interest to network science is community detection [36–39]. Similar to the small-world effect, scale-freeness, or transitivity, the presence of a community structure is viewed as a universal property of networks originating from various disciplines including social networks [23, 24]. 

A community in a network is generally understood as a subset of nodes that is strongly connected internally but only sparsely connected to the remainder of the network. One widely acknowledged concept to quantify this property is network modularity [36, 37]. It compares a given distribution of edges in an observed network with an expected distribution according to some null model and defines a scalar measure _Q_ of the quality of a given partition of the node set. Optimal partitions can hence be obtained by computational maximization of the modularity score _Q_ . 

One successful heuristic computational method for modularity maximization is the “Louvain method” [49]. It initially assigns every node its own community and proceeds by iteratively merging pairs of communities that lead to a maximal increase in the modularity _Q_ . The method terminates if no further improvement of the partition is possible. 

A generalization of the Louvain method to multilayer networks was proposed by [50]. It defines a multilayer null model that in our notation leads to the multilayer modularity function 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0006-09.png]

for a given node partition _g_ , where gil denotes the community affiliation of node _i_ in layer _l_ , γl denotes a resolution parameter, and δij, δlr, and δ(gil, gjr) denote Kronecker del- 

tas. Furthermore, the quantities 2µ =<sup>�</sup> ijl<sup>**A**(</sup> ij<sup>l)+ 6nω, kil= �</sup> j<sup>**A**(</sup> ij<sup>l), kjl= �</sup> i<sup>**A**(</sup> ij<sup>l) , and</sup> ml =<sup>�</sup> ij<sup>**A**(</sup> ij<sup>l) denote different strengths of the multiplex network.</sup> 

We used the Matlab implementation [58] for obtaining the community structures reported in  Section “Multiplex network analysis”  and illustrated in Fig. 4. The results can be reproduced with our code release [54] together with [58]. The output of the method consists of three community affiliations for each user corresponding to the three layers. Due to the inter-layer connectivity, the three affiliations mostly 

coincide. In case of deviations, a majority vote is performed over the layers, i.e., the most frequently encountered community determines the user’s community affiliation. Throughout our computations, we use the parameter γl = 1. 

##### **Qualitative analysis by the sociology of knowledge approach to discourse** 

The selection of tweets considered in the qualitative content analysis builds on the centrality measures introduced in Section “Matrix function-based centrality measures”.  as we consider all tweets by the union of the ten most central users identified by both centrality measures per year. 

For the qualitative analysis of these tweets, we use the sociology of knowledge approach to discourse (SKAD), which is a methodological framework focusing on questions on public discourse arenas and knowledge power structures [53]. Building on the power and knowledge correlation described by Foucault [51] and the power structure in knowledge societies [52], the sociology of knowledge approach offers the opportunity to analyze knowledge politics. Foucault understands discourses as social practices that imply controversies and discoursive fights around “problemetizations” [51, 59]. In order to analyze discoursive formations such as the formation of concepts or speaker positions, concrete data, such as in our case tweets, have to be analyzed bottom up [53, 60]. 

In the qualitative analysis of the Twitter discourse, we focus on the phenomenal structure as a content-structuring framework. The anaysis of content structure allows us to determine the change of content in the tweets over the years and which dimensions of the event are communicated. Following the SKAD, we understand phenomenal structures as the construction of an issue and its dimensions such as the definition, causal relations, corresponding responsibilities, normative judgments, and possible courses of action [53]. As described by Berger and Luckmann [52], these dimensions are constructed from individual subject positions that do “not describe any essential qualities of a discourse topic” [53] but rather a communicative construction of reality [61]. 

The basis of the bottom-up analysis in the SKAD is a coding process, which builds on the methodology of the grounded theory devised by [62]. In the coding phase, the raw data is firstly broken down into codes to prepare it for the analysis. Each code is assigned to a specific passage in the data and multiple codes for a given passage are possible. In this work, each tweet is coded with at least one code, e.g., “ _8 years ago, the Rana Plaza collapse showed that voluntary agreements don’t keep workers safe. Then why haven’t brands comit[ted]..._ ” is coded with both `Memorial` and `Security standards/Worker’s rights` . In the coding process, we used in-vivo codes, i.e., codes taken directly from the data as well as contrasting and association techniques to identify the initial codes. For the coding process and the schematic design of Fig. 6, we used MaxQDA 2020. 

Secondly, the codes are revised for the dimensions introduced above as well as relationships between them, i.e., codes can be merged or diversified. To carve out the content structure, the interpretative analysis process is oriented towards the problem dimensions of the phenomenal structure, [53] describes. 

The resulting dimensions of our study alongside corresponding codes (where applicable) are summarized in Table 1. Each code and dimension is accompanied by a short description as well as an example tweet. The links and relations of the dimensions identified in this work are depicted in Fig. 6. We particularly focus on the 

communicators’ subject positions in the discourse, which can be sub-divided into the user’s nationalities, which are summarized in Fig. 2, and their actor groups. We identified the five actor groups “Activist”, “Politician”, “News agency”, “Anonymous user”, and “Brand”. Due to the frequent occurrence of the actor group “Activist”, this group was sub-divided into “NGO” (Non-Governmental Organization), “Writer”, and “Celebrity”. 

##### **Interplay of quantitative and qualitative methods** 

The starting point of our analysis is the abstraction of Twitter interactions into multiplex networks as described in Section “Quantitative multiplex network analysis”  followed by the centrality analysis presented in  Section “Matrix function-based centrality measures”. All tweets of the union of the ten most central users of both centrality measures per year present the basis for the qualitative analysis by the SKAD discussed in Section “Qualitative analysis by the sociology of knowledge approach to discourse” . During the coding process, each central user is manually reviewed and assigned to an actor group. These actor groups in turn serve as means to visualize the community detection results obtained by the multilayer Louvain method described in Section “The Louvain community detection method”  As most communities are found to gather around one distinctly most central user we identify each community with the actor group affiliation of that most central user. This allows to highlight the differing composition and heterogeneous interconnectedness of communities illustrated in Fig. 4 through the years. 

#### **Results** 

##### **Tweet statistics** 

We start by reporting some basic numbers on the tweet volume obtained by our search queries described in Section “Data” . Figure 2 shows that the total number of tweets per year varies between 4900 in year 2019 and 22,300 in year 2014. Furthermore, we selected eight countries relevant either due to their high tweet volume or their geographical proximity to the Rana Plaza factory and report their tweet volumes in Fig. 2. We remark that the user location is a user-specified free text field that can not be expected to provide complete information. While the observed tweet volume in some countries behaves approximately proportionally to the total volume, we observe an increase in tweet volumes from Spain starting from 2017. Furthermore, Indonesia shows a remarkably high tweet volume in the year of the collapse, 2013, followed by a rapid decline and very low tweet volumes in subsequent years. 

Figure 3 additionally shows the distribution of the total tweet volume per year over the respective time interval from April 17th to May 10th . Ordinate values indicate the number of tweets per two hour time interval. Naturally, the 2013 discourse starts with the collapse date April 24th . Interestingly, high peak tweet numbers are observed only three days later. In subsequent years, the discourse temporally closely centers around the anniversary date April 24th. The only distinct deviation is April 27th 2017, which marks a tweet by “EmmaWatson” causing increased user interaction and hence turns the overall downward trend of tweet volumes established between 2014 and 2016. 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0009-02.png]

<!-- Start of picture text -->
10 4<br>10 3<br>10 2<br>10 1<br>10 0<br>2013 2014 2015 2016 2017 2018 2019 2020 2021 2022<br>Year<br>#tweets<br><!-- End of picture text -->

|Dhaka, Bangladesh|England, UK|
|---|---|
|Germany, Deutschland|India|
|Indonesia|Pakistan|
|a<br>n˜<br>a<br>p<br>s<br>E<br>,<br>n<br>ia<br>p<br>S|US, United States|
|Total||

**Fig. 2** Yearly tweet volumes for selected countries and in total. User-specified locations were filtered by up to two search terms indicated in the legend. The total number corresponds to all tweets matching the search term “Rana Plaza” in the given time period, cf. Section “Data” 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0009-05.png]

<!-- Start of picture text -->
(a) 2013 (b) 2014 (c) 2015 (d) 2016 (e) 2017<br>(f) 2018 (g) 2019 (h) 2020 (i) 2021 (j) 2022<br><!-- End of picture text -->

**Fig. 3** Tweet volume distribution over two hour time intervals of all considered time periods. Abscissa values indicate the time interval from April 17th to May 10th for the respective year 

In terms of the three types of interactions retweets, replies, and mentions, we observe across all years that retweets and mentions occur frequently while replies are rare. The retweet and mention layers in the multiplex framework described in Section “Quantitative multiplex network analysis” thus allow for an analysis of the encountered degree distributions: across all ten years and in line with results from different Twitter discourses on exceptional events [10], we observe a power-law degree distribution with an exponent of approximately −1.75. 

##### **Multiplex network analysis** 

We separately apply multiplex matrix function-based centrality measures and the multilayer Louvain method described in Sects. “Matrix function-based centrality measures” and “The Louvain community detection method”  to the user interaction networks of the ten different years, which allows a structural comparison of the recorded Twitter discourse across the years. 

The tables in Fig. 4 show the ten most central users of each year according to receiver total communicability (TC) and receiver Katz centrality (KC). Albeit differences in the numerical values and slight deviations in rankings the results of both measures show a broad overlap. As is customary in centrality analysis, we observe a localization of both measures [63], i.e., high centrality values for a small portion of the nodes as well as small and similar values for the majority of nodes. The union of the ten most central nodes of both measures per year forms the basis of the qualitative analysis of this work. 

The multilayer Louvain method additionally provides a partition of each year’s set of users into densely connected communities of strongly varying sizes. For all years, we obtain a large number of communities (typically around 1000 ). However, only around 50 of these communities consist of ten or more users. As we encounter many central nodes in the largest communities, we focus our attention on the ten largest communities per year. The attempt to identify recurring communities across the years proved difficult. One reason for this is the heterogeneous user base across the years: with 62,500, the sum of overall unique users over the ten years was only slightly below 74,000, the number of unique users summed up for each year separately. Exceptions of highly central recurring users actively forming the discourse across the years can be found in the centrality results. Furthermore, the assignment of communities to user nationalities proved difficult indicating a significant degree of internationality in the discourse. 

We illustrate the ten largest communities per year in the graphics in Fig. 4. Edges within communities are marked black and edges across communities are marked gray. The connectivity structure within large communities often consists of one or few highly central users being reacted to by many non-central users. The amount of intercommunity connectivity greatly varies across the years, with partial explanations being revealed by the qualitative content analysis in Section “Content analysis” . Furthermore, the color coding of the nodes stems from the user groups “Activist”, “Politician”, “News agency”, “Anonymous user”, and “Brand” identified in the qualitative analysis of the tweets of the ten most central users described in Section “Qualitative 

(See figure on next page.) 

**Fig. 4** Results of the quantitative multilayer network analysis. The left plots show all nodes (users) belonging to the ten largest communities of the respective year. Directed edges (interactions via retweets, replies, or mentions) within communities are marked black and edges across communities are marked gray. Nodes sizes are proportional to the receiver total communicability (TC) centrality measure. Color codes in the plots indicate the actor group of the most central node in each community. Each community is labeled by the actor group of its most central node as well as the most central node’s user name in round brackets. The tables show the top ten users of the respective year according to receiver total communicability (TC) and receiver Katz centrality (KC). Color codes in the tables identify the users with their community in the plot. Blank spots in the centrality tables indicate that the user does not belong to any of the ten largest communities 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0011-02.png]

<!-- Start of picture text -->
Rank User TC User KC<br>1 detikcom 459 detikcom 93.5<br>2 CRLSETEM 271 CRLSETEM 38.5<br>3 cleanclothes 146 cleanclothes 27.6<br>4 TIME 102 TIME 22.6<br>5 TIMEWorld 89 TIMEWorld 18.3<br>6 elcorteingles 82 europapress e s 14.6<br>7 europapress e s 62 elcorteingles 13.2<br>8 BBCBreaking 49 BBCBreaking 12.2<br>9 SETEMPV 48 europapress 11.8<br>10 europapress 47 SETEMPV 11.2<br>(a) Year 2013<br>Rank User TC User KC<br>1 Fash R ev 150 Fash R ev 26.5<br>2 guardian 71 guardian 16.3<br>3 BritishVogue 62 BritishVogue 14.3<br>4 BoF 40 BoF 10.1<br>5 IndustriALL G U 31 Presa D iretta 7.9<br>6 thebteamhq 26 thebteamhq 7.8<br>7 WarOnWant 25 IndustriALL G U 7.5<br>8 Presa D iretta 25 WarOnWant 7.4<br>9 JasonMotlagh 24 KooyJan 7.4<br>10 KooyJan 22 AJEnglish 6.5<br>(b) Year 2014<br>Rank User TC User KC<br>1 Fash R ev 131 Fash R ev 24.1<br>2 hrw 85 hrw 19.6<br>3 IndustriALL G U 80 guardian 15.3<br>4 guardian 69 IndustriALL G U 14.7<br>5 benetton 44 Independent 10.1<br>6 labourlabel 44 benetton 10.0<br>7 ILRF 40 ILRF 9.7<br>8 Independent 38 labourlabel 9.1<br>9 equaltimes 37 equaltimes 9.0<br>10 cleanclothes 33 cleanclothes 8.7<br>(c) Year 2015<br>Rank User TC User KC<br>1 Fash R ev 665 Fash R ev 117.1<br>2 TanyaBurr 447 TanyaBurr 81.9<br>3 cleanclothes 187 BoF 31.7<br>4 BoF 169 cleanclothes 31.5<br>5 ILRF 150 ILRF 23.1<br>6 IndustriALL G U 149 IndustriALL G U 22.7<br>7 WarOnWant 108 WarOnWant 20.5<br>8 KenRoth 81 KenRoth 16.9<br>9 liviafirth 79 afpfr 15.3<br>10 labourlabel 73 labourlabel 14.2<br>(d) Year 2016<br>Rank User TC User KC<br>1 EmmaWatson 1 151 EmmaWatson 216.9<br>2 BritishVogue 360 BritishVogue 64.1<br>3 Fash R ev 198 Fash R ev 35.1<br>4 hrw 188 hrw 32.7<br>5 ajkashy 166 cleanclothes 27.9<br>6 LolaPodemos 154 ajkashy 26.3<br>7 cleanclothes 153 LolaPodemos 26.2<br>8 IndustriALL G U 124 CRLSETEM 21.4<br>9 CRLSETEM 113 IndustriALL G U 20.7<br>10 carnecrudaradio 95 carnecrudaradio 17.1<br>(e) Year 2017<br>Activist Politician<br>- NGO News agency<br>- Writer Anonymous user<br>- Celebrity Brand<br><!-- End of picture text -->

**Fig. 4** (See legend on previous page.) 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0012-02.png]

<!-- Start of picture text -->
Rank User TC User KC<br>1 EmmaWatson 717 EmmaWatson 144.4<br>2 Fash R ev 535 Fash R ev 94.5<br>3 cleanclothes 258 cleanclothes 45.1<br>4 afpfr 150 afpfr 31.9<br>5 IndustriALL G U 128 IndustriALL G U 23.2<br>6 ethicaltrade 101 fashionsnap 18.9<br>7 uniglobalunion 93 desalambre 18.2<br>8 desalambre 86 hrw 17.0<br>9 fashionsnap 83 uniglobalunion 16.3<br>10 CRLSETEM 81 CRLSETEM 16.1<br>(f) Year 2018<br>Rank User TC User KC<br>1 cleanclothes 436 cleanclothes 71.6<br>2 Fash R ev 318 Fash R ev 59.3<br>3 SolidarityCntr 178 Anonym. user 1 31.6<br>4 Anonym. user 1 161 TansyHoskins 26.3<br>5 ILRF 160 SolidarityCntr 25.0<br>6 TansyHoskins 154 ILRF 24.6<br>7 uniglobalunion 121 NOalTTIP 21.3<br>8 IndustriALL G U 117 uniglobalunion 19.2<br>9 4WorkerRights 111 OlivierCyran 18.9<br>10 NOalTTIP 104 ccfd t solidaire 17.6<br>(g) Year 2019<br>Rank User TC User KC<br>1 Anonym. user 2 540 Anonym. user 2 110.9<br>2 Fash R ev 282 Fash R ev 58.0<br>3 Anonym. user 3 112 Anonym. user 3 24.9<br>4 ELAEskumaldea 93 ELAEskumaldea 17.6<br>5 emakumemartxa 83 emakumemartxa 16.2<br>6 Awaj f dn 63 MicheleONeilAU 14.3<br>7 MicheleONeilAU 60 Awaj f dn 13.2<br>8 CRLSETEM 59 margianta 12.7<br>9 margianta 51 CRLSETEM 11.0<br>10 Independent 50 cleanclothes 9.8<br>(h) Year 2020<br>Rank User TC User KC<br>1 FonsiLoaiza 809 FonsiLoaiza 155.6<br>2 NazmaAkter73 283 NazmaAkter73 51.1<br>3 cleanclothes 270 cleanclothes 44.0<br>4 Fash R ev 211 Fash R ev 34.6<br>5 labourlabel 192 labourlabel 27.7<br>6 MicheleONeilAU 133 MicheleONeilAU 27.6<br>7 voguemagazine 106 tribunemagazine 21.8<br>8 IndustriALL G U 103 voguemagazine 19.1<br>9 tribunemagazine 102 leoinlaurent 18.0<br>10 TansyHoskins 100 chIoekennedy 18.0<br>(i) Year 2021<br>Rank User TC User KC<br>1 Anonym. user 4 1 159 Anonym. user 4 225.6<br>2 Taj A li1 402 Taj A li1 79.5<br>3 NazmaAkter73 279 NazmaAkter73 53.4<br>4 cleanclothes 165 cleanclothes 31.2<br>5 OhSoEthical 135 OhSoEthical 21.7<br>6 nijjormanush 82 ApsanaBegumMP 17.0<br>7 ApsanaBegumMP 77 MicheleONeilAU 16.9<br>8 MicheleONeilAU 75 wrkclasshistory 14.6<br>9 wrkclasshistory 63 nijjormanush 13.8<br>10 Fash R ev 55 vanillaemotions 12.8<br>(j) Year 2022<br><!-- End of picture text -->

**Fig. 4** continued 

analysis by the sociology of knowledge approach to discourse” . We use different color shades per user group to allow the identification of each community with its most central user in the centrality results in the respective year. In an attempt to disclose the cohesion of structural network properties and our contentual analysis, we assign each community with a color code corresponding to the actor group of the most central user of that community. The communities’ actor groups as well as the most 

central nodes’ user names in round brackets are depicted in the plots. The same color codes in the tables in Fig. 4 encode the affiliation of the ten most central users to the ten largest communities. Blank spots in the centrality tables indicate that the user does not belong to any of the ten largest communities. 

The prevalence of the five actor groups in the ten largest communities undergoes a significant temporal evolution. Unsurprisingly, the year 2013 is dominated by news agencies spreading information on the collapse. Subsequent years witness their diminution and the emergence of large communication sub-networks around NGOs with 2020 marking the record of eight out of ten communities classified as NGO. A noteworthy development in the years 2020 and 2022 is that anonymous, i.e., private Twitter users are able to generate enough interaction to gather the largest community of that year around them; a role that was previously filled by news agencies, NGOs, or celebrities. 

##### **Content analysis** 

The first result of the qualitative analysis by the sociology of knowledge approach to discourse (SKAD) described in Section “Qualitative analysis by the sociology of knowledge approach to discourse”  is a set of codes obtained in the coding process of all tweets by the ten most central users per year. Table 1 lists the identified dimensions alongside codes obtained in the coding process as well as a short description and one example tweet. Furthermore, Fig. 5 shows the relative prevalence of the six dimensions per year. Finally, Fig. 6 depicts the contentual relationships between the dimensions and codes identified in the coding step of the SKAD. It schematically summarizes the communicative pattern that the anniversary is taken as an opportunity to first raise awareness with memorials and then provide background information and describe working conditions, thus justify the demand for action. 

A detailed analysis of the individual years reveals a strong heterogeneity across the years. In 2013, we detect three main codes `Security standards/worker’s rights` , `Death toll` , and `News about collapse` belonging to the two dimensions `Demand for improved working conditions` and `Background information on the collapse` . The codes `Security standards/worker’s rights` and `News about collapse` are the most prevalent topics as both 

**Table 1** List of dimensions and codes identified in the coding process of the SKAD. Dimensions are marked in bold font. The three dimensions `Demand for improved working conditions` , `Background information on the collapse` , and `Call to action of the responsible` have corresponding codes 

|**Dimensions/Codes**|**Description**|**Example tweet**|
|---|---|---|
|**Memorial**|Remembering the anniversary of<br>the collapse|_In the runup to the anniversary of the_<br>_Rana Plaza collapse, we commemo-_<br>_rate those we lost, we pay tribute to_<br>_those w..._ https://t. co/ AM5ir 9l2k2,<br>OhSoEthical, 2022|
|**Survivor’s/victim’s relatives’**<br>**stories**|Reports, pictures, and stories of the<br>living conditions of the victims and<br>their families|_“RANA PLAZA 9 YEARS ON: “I wish I had_<br>_not survived Rana Plaza”_ _Rana Plaza_<br>_exposed the sheer brutality of the fash..._<br>https://t. co/ ixW1O 4sMXw, nijjor-<br>manush, 2022|

**Table 1** (continued) 

|**Dimensions/Codes**|**Description**|**Example tweet**|
|---|---|---|
|**Background information on the**<br>**collapse**|Details about the collapse of the<br>Rana Plaza factory itself||
|Changes after collapse|(Photo) Reports on what has and<br>hasn’t changed over the years|_Rana Plaza: three years on, garment_<br>_workers still exploited #RanaPlaza_<br>_#LoveFashionHateSweatshops_<br>https://t. co/ 7C2Kj 2DmW0, WarOn-<br>Want, 2016|
|Death toll|Count of the victims of the collapse|_More than 700 people didn’t survive_<br>_the Bangladesh collapse. Tell brands_<br>_to sign the Safety Agreement and stop_<br>_this._http://t. co/ mh8OH Zi6Pr_, clean-_<br>_clothes, 2013_|
|News about collapse|Information on what has happened<br>before, during, and after the col-<br>lapse|_In the days that preceded the Rana_<br>_Plaza tragedy, cracks appeared in the_<br>_building walls and workers expressed_<br>_fears..._ https://t. co/ UGSTf racKN,<br>Fash_Rev, 2020|
|Analysis of industrial practice|Bringing the Rana Plaza collapse<br>into a bigger picture, e.g., global<br>interconnection of the fashion<br>industry|_“Sustainability isn’t just about the_<br>_environment–it’s much more of a_<br>_social issue.”_ https://t. co/ rrIPe G3bgz,<br>voguemagazine, 2021|
|**Demand for improved working**<br>**conditions**|Demand for improved working<br>conditions in Bangladesh||
|Security standards/ worker’s<br>rights|Demand for improved security<br>standards, e.g., fire safety or the<br>Accord agreement and worker’s<br>rights, e.g., worker’s unions|_Support workers in the garment indus-_<br>_try on #MayDay Tell brands to make_<br>_sure their work place is safe!_ http://t. co/<br>mh8OH Zi6Pr, cleanclothes, 2013|
|Monetary compensation/pay-<br>ment|Demand for higher wages and<br>compensations for the Rana Plaza<br>victims – mentions of #payup or<br>the Rana Plaza fund|_Many survivors of #Bangladesh_<br>_factory collapse say they face serious_<br>_economic hardship |_ http://t. co/<br>j8zSY EZs2Ahttp://t. co/ ddhz3 wyJEr,<br>AJEnglish, 2014|
|**Call to action of the responsible**|Demand for change of the involved<br>actor groups||
|Consumer|Demand for change in fashion<br>consumption|_Though consumers were not the cause_<br>_of the problem, they can be part of the_<br>_solution @Carrysomers in @glammoni-_<br>_tor_ http://t. co/ FXZSj hTNY5, Fash_Rev,<br>2015|
|Manufacturers and brands|Demand for change of industrial<br>practices|_Two years from #RanaPlaza disaster:_<br>_brands still owe US$ 6 million to the 30_<br>_mn compensation fund  @Industri-_<br>_ALL_GU_ http://t. co/ o5w8P PYjwy,<br>IndustriALL_GU, 2015|
|Politics|Demand for change of policies|_3 years on from Rana Plaza, EU co’s_<br>_still not obligated to prevent human_<br>_rights abuses in supply chain_ https://t.<br>co/ dxQ3U sRJeh # FashR ev, Fash_Rev,<br>2016|
|**Ads for own causes/petitions**|Simple advertisement of own<br>projects|_Trace My Fashion project launched_<br>_by @Fash_Rev_BD in Bangladesh is_<br>_featured in today’s @guardian_ http://t.<br>co/ f6tCS yz6fF # whoma demyc lothes,<br>Fash_Rev, 2015|

List of dimensions (marked in bold font) and codes (marked in non-bold font) identified in the coding process of the SKAD. Dimensions are marked in bold font. The three dimensions Demand for improved working conditions, Background information on the collapse, and Call to action of the responsible have corresponding codes 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0015-02.png]

<!-- Start of picture text -->
60<br>40<br>20<br>0<br>2013 2014 2015 2016 2017 2018 2019 2020 2021 2022<br>Demand for improved working conditions Background information on the collapse<br>Survivor’s/victim’s relatives’ stories Call to action of the responsible<br>Memorial Ads for own causes/petitions<br>%ofdimensions,normalizedbyyear<br><!-- End of picture text -->

**Fig. 5** Relative occurrences of the dimensions identified by the SKAD by year 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0015-04.png]

**Fig. 6** Schematic illustration of contentual relations between the dimensions and codes as a result of the coding process. Codes are marked gray, the five dark blue dimensions induce the light blue dimension `Ads for own causes` 

cover over 50% of their respective code occurrences among all years and are often published by Asian actors. 

At the first anniversary in the year 2014, we observe a peak occurrence of eight codes and in comparison to other years a wide range of topics being discussed intensively. Especially compared to the news feed style of the discourse in 2013 we find more indepth and complex content such as background analyses, individual stories, or reports about what has changed since the collapse. Figure 5 shows that while the dimensions `Demand for improved working conditions` and `Background information on the collapse` peak in 2013, all other dimensions start to emerge in 2014. `Analysis of industrial practice` as well as `Survivor’s/victim’s relatives’ stories` are mainly published in 2014 and 2015 indicating that in 2013 the news were too recent for such discussions even two weeks after the incident<sup>1</sup> . Last 

> 1 We considered a time horizon of one week before and approximately two weeks after the anniversary date of each year, cf. Section “Data” 

but not least, the dimension `Memorial` indicating the emergence of commemorative practices establishes itself in 2014 as the most frequent code in all and the most frequent dimension in almost all years following 2014. 

The years 2015 to 2022 are characterized by the repetition of the interpretative dimensions established in 2014 with some variations of major topics emerging for individual years. In 2015, for example, we observe the peak of the code `Monetary compensation/payment` as the “Rana Plaza Fund” is publicly raising money in order to pay compensation to the victims. In total, the fund raised 30 mio. USD for Rana Plaza victims with 1.1 mio. USD donated by the brand “benetton” [64, 65]. This brand’s role is special in the sense that it took an active role in the Twitter discourse: 2015, “benetton” is the only brand appearing as a top ten central user across all years. 

In 2016, the total number of tweets decreases and besides `Memorial` the main topics are the responsibility of `Manufacturers and brands` as well as the `Analysis of industrial practice` . In 2017, the total number of tweets slightly increases again and `Consumer` orientation reaches its peak – caused by the retweet of the Guardian article “Sustainable style: will Gen Z help the fashion industry clean up its act?” by “EmmaWatson” on April 27th 2017. This retweet not only leads to the distinct peak in tweet volume that can be observed in Fig. 3; it also establishes “EmmaWatson” as the most central user in year 2017 and sets the agenda of topics discussed by other central users. 

In the context of the COVID-19 pandemic and the withdrawal of the Bangladesh Accord agreement [66], the years 2020 and 2021 witness another rise of the code `Analysis of industrial practice` . In 2022, `Survivor’s/victim’s relatives’ stories` suddenly rise to their peak – a thematic emphasis that can be traced back to the activists behind the user “OhSoEthical”. Albeit frequent repetition of the code by that user, the community detection result in Fig. 4 reveals that only a relatively small community is reached by these tweets. 

The codes `Memorial` and `Death toll` are identified as an incentive to spread further information on the background of the incident. Quantitatively, this trigger constitutes up to 40% of all codes, making it an important starting point in the Twitter discourse. The survivor stories and background information lead to a constant call for action to change the described circumstances in the fashion industry. 

#### **Discussion** 

The results presented in the previous section suggest that the international Twitter discourse on the Rana Plaza collapse is composed of three phases: reporting, reprocessing, and commemoration. These phases follow the temporal unfolding of the discourse and can be identified from both a contentual qualitative as well as a structural quantitative viewpoint. 

The first phase, reporting, starts with the collapse date in 2013 and is mainly formed by Asian and Western news agencies informing the public about the accident and its extent, e.g., the death toll. Furthermore, a comparatively small but active community of NGOs explicitly addresses manufacturers and brands demanding better working conditions of textile workers in Bangladesh. This is reflected by the demand for an “acuerdo de seguridad” (engl.: safety agreement) that a group of Spanish activists directs towards 

**Table 2** Word (combination) frequencies in all tweets by the ten most central users across the ten years. Numbers in round bracket indicate the absolute number of word occurrences in all years. The bar charts denote yearly word frequencies, i.e., word occurrences in the commemoration phase are averaged over the years 2015 to 2022. Furthermore, each word (combination)’s bar charts are normalized by the respective maximum number of occurrences across the three phases 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0017-03.png]

<!-- Start of picture text -->
fashion revolution day (27)<br>lost their lives (14)<br>fashion revolution (46)<br>factory collapse (46)<br>pase mas ropalimpia (13)<br>your clothes (19)<br>garment industry (19)<br>building collapse (14)<br>tell brands (16) garment<br>collapse (152) workers (65)<br>ropalimpia (100)<br>garment (119) workers (163)<br>brands (95)<br>anniversary (113)<br>acuerdo (92)<br>fashion (106)<br>seguridad (90)<br>after (103)<br>factory (92)<br>today (92)<br>disaster (90)<br>Reporting Reprocessing Commemoration<br>Reporting Reprocessing Commemoration<br>Reporting Reprocessing Commemoration<br><!-- End of picture text -->

brands, cf. Table 2. Additionally, this is underpinned by the three main codes `Security standards/worker’s rights` , `Death toll` , and `News about collapse` obtained in the coding phase of the SKAD as well as by the prevalence of news agencies as most and NGOs as second most frequent actor group in the centrality analysis. The communities emerging around central users show remarkably little interaction indicating the formation of communication bubbles around different news agencies and NGOs. In terms of the involved user’s nationalities, a relatively large portion of users with a small physical proximity to the Rana Plaza factory such as Bangladesh or Indonesia shape the 2013 discourse. 

The second phase, reprocessing, takes place around the first anniversary of the collapse in 2014. The overall tweet volume, the number of involved users, as well as the structural and contentual complexity of the discourse all reach their peaks. The active discussion of various social, political, and economical aspects of the collapse reflects the societal negotiation process establishing a collective interpretative framework of the event. This variety of topics is, for instance, reflected in the word frequency analysis in Table 2 showing that the most important word (combination) frequencies reach their peak in the reprocessing phase and prevail in the consecutive commemoration phase. In particular, the first anniversary witnesses the rise of the dimension `Memorial` as most 

frequent dimension, which establishes a pattern repeated in subsequent years. These simple commemorations serve as a ramp for other dimensions; `Survivor’s/victim’s relatives’ stories` and `Background information on the collapse` are taken as a peg to address responsibilities and to demand consequences. Most actor groups such as NGOs or writers accompany their contribution by `Ads for own causes/petitions` . 

Regarding speaker positions, the centrality analysis reveals that in 2014 mainly NGOs seize control of the Twitter discourse by lobbying for consequences and changes in the fast fashion industry. Furthermore, the active dynamics of the 2014 discussion are reflected in the high degree of interconnectivity across different (relatively large) communities and actor groups. The prominence of the widely used hashtag #insideout is conjectured to additionally promote interactions between heterogeneous user groups. While the tweet volume of countries with close spatial proximity to the Rana Plaza factory decreases, 2014 witnesses a distinct rise of discourse participation by Western countries – suggesting that the interpretative momentum, i.e., the discursive power is over-proportionally seized by Western actors. 

The third phase, commemoration, spans all subsequently investigated years from 2015 to 2022. It is mainly shaped by the repetition of the interpretative patterns negotiated in the reprocessing phase in 2014 and is complemented by uprising discussions on contemporary topics, which are discussed in detail in Section “Content analysis” . While, overall, we observe high fluctuations in the user base of the Rana Plaza remembrance community over the years, cf. Section “Multiplex network analysis” , the active NGO user group that formed in 2014 continues to dominate the discourse and inter-community connectivity tends to take place between NGO communities. More specifically, we detect few interconnected key actors such as “Fash_Rev” and “cleanclothes” re-appearing in the top ten most central users almost every year. While we focus on the Twitter discourse in this work, “Fash_Rev” (Fashion Revolution) also organizes offline activities such as the yearly Fashion Revolution week<sup>2</sup> around the Rana Plaza anniversary, which in turn influences the online discourse by stimulating discussions on these offline activities. 

#### **Conclusion** 

In this work, we studied the global Twitter discourse on the Rana Plaza factory collapse by a mixture of established quantitative network-theoretic and qualitative discourse-theoretic methods. We analyzed structural network properties and the temporal evolution of interpretative patterns of the collapse over the years 2013 to 2022 and found a division of the discourse into three phases: reporting, reprocessing, and commemoration. Our analysis reveals, which actors and communities worldwide interact, build, and rebuild the Rana Plaza discourse on Twitter every year. 

Further analysis could focus on how our findings relate to existing theories on key events [67] and digital memory culture [68, 69] or how the Twitter discourse is embedded into the general discourse across various communication channels. Additionally, further structural and dynamical multiplex network properties could be examined. For instance, it would be interesting to study centralities of the full ten year time horizon, which may be possible by a multilayer modeling approach taking a second aspect 

> 2 cf. e.g., https:// www. fashi onrev oluti on. org/ frw- 2022/ 

representing time into account. Studying the applicability of matrix function-based centralities to this type of network architecture would be an interesting road for future research. Furthermore, preliminary investigations of the years 2013 and 2014 indicate a strong multilayer core–periphery structure [70]. 

###### **Abbreviations** 

SKAD Sociology of knowledge approach to discourse NGO Non-governmental organization API Application programming interface TC Total communicability KC Katz centrality 

###### **Acknowledgements** 

We thank the anonymous referees for their helpful comments. 

###### **Author contributions** 

Both authors conceived and designed the study, collected and analyzed the data, conducted the analysis, interpreted the results, and wrote the manuscript. 

###### **Funding** 

Open Access funding enabled and organized by Projekt DEAL. The publication of this article was funded by Chemnitz University of Technology. 

###### **Availability of data and materials** 

The networks generated in this study are publicly available in Matlab and python format under https:// github. com/ KBerg ermann/ Twitt er- Rana- Plaza. The same repository contains publicly available codes to reproduce all results obtained by the computational methods described in “Matrix function-based centrality measures” Sects.  and “The Louvain community detection method” . 

##### **Declarations** 

###### **Ethics approval and consent to participate** 

Not applicable. 

###### **Consent for publication** 

The authors agree to the publication of the manuscript in _Applied Network Science_ . 

###### **Competing interests** 

The authors declare that they have no competing interests. 

Received: 20 June 2023   Accepted: 27 August 2023 

[Gambar: paper/images/A_Twitter_network_and_discourse_analysis_of_the_Rana_192479/hal-0019-21.png]
