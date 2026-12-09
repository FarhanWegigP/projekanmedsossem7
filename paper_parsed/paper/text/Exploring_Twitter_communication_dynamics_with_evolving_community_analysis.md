---
sumber: paper\Exploring Twitter communication dynamics with evolving community analysis.pdf
doi: 10.7717/peerj-cs.107
---

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0001-00.png]

# **Exploring Twitter communication dynamics with evolving community analysis** 

Konstantinos Konstantinidis, Symeon Papadopoulos and Yiannis Kompatsiaris Information Technologies Institute, Centre for Research and Technology Hellas, Thessaloniki, Greece 

## **ABSTRACT** 

Online Social Networks (OSNs) have been widely adopted as a means of news dissemination, event reporting, opinion expression and discussion. As a result, news and events are being constantly reported and discussed online through OSNs such as Twitter. However, the variety and scale of all the information renders manual analysis extremely cumbersome, and therefore creating a storyline for an event or news story is an effort-intensive task. The main challenge pertains to the magnitude of data to be analyzed. To this end, we propose a framework for ranking the resulting communities and their metadata on the basis of structural, contextual and evolutionary characteristics such as community centrality, textual entropy, persistence and stability. We apply the proposed framework on three Twitter datasets and demonstrate that the analysis that followed enables the extraction of new insights with respect to influential user accounts, topics of discussion and emerging trends. These insights could primarily assist the work of social and political analysis scientists and the work of journalists in their own story telling, but also highlight the limitations of existing analysis methods and pose new research questions. To our knowledge, this study is the first to investigate the ranking of dynamic communities. In addition, our findings suggest future work regarding the determination of the general context of the communities based on structure and evolutionary behavior alone. 

Submitted 9 October 2016 Accepted 22 January 2017 Published 20 February 2017 

Corresponding author Konstantinos Konstantinidis, konkonst@iti.gr 

Academic editor Radu Marculescu 

Additional Information and Declarations can be found on page 30 

DOI **10.7717/peerj-cs.107** 

Copyright 2017 Konstantinidis et al. 

Distributed under Creative Commons CC-BY 4.0 

**Subjects** Data Mining and Machine Learning, Network Science and Online Social Networks, Social Computing **Keywords** Online social networks, Community evolution detection, Community ranking, Data mining 

## **INTRODUCTION** 

OSNs have become influential means of disseminating news, reporting events and posting ideas as well as a medium for opinion formation ( _Topirceanu et al., 2016_ ). Such networks combined with advanced statistical tools are often seen as the best sources of real-time information about global phenomena ( _Lazer et al., 2009_ ; _Aiello et al., 2013_ ). Numerous studies of OSNs in relation to a variety of events have been conducted based on data from Twitter, a micro-blogging service that allows users to rapidly disseminate and receive information within the limit of 140 characters in a direct, grouped or global manner ( _Williams, Terras & Warwick, 2013_ ; _Nikolov et al., 2015_ ). Twitter is currently one 

**<mark>OPEN ACCESS</mark>** 

1According to company statistics: http://about.twitter.com/company (last accessed on August 2016). 

of the largest OSN platforms, with 313 million monthly active users<sup>1</sup> and as such the vast amounts of information shared through it cannot be accessed or made use of unless this information is somehow organized. Thus, appropriate means of filtering and sorting are necessary to support efficient browsing, influential user discovery, and searching and gaining an overall view of the fluctuating nature of online discussions. Existing information browsing facilities, such as simple text queries typically result in immense amounts of posts rendering the inquirer clueless with respect to the online topics of discussion. Since online social networks exhibit the property of community structure, one of the more implicit manners of grouping information and thus facilitating the browsing process is by detecting the communities formed within the network. Research on community detection on static networks can be found in the _Lancichinetti & Fortunato (2009)_ survey, as well as in the works of _Granell et al. (2015)_ , _Newman (2006)_ , _Leskovec, Lang & Mahoney (2010)_ and _Papadopoulos et al. (2012)_ . Real-world OSNs, however, are definitely not static. The networks formed in services such as Twitter undergo major and rapid changes over time, which places them in the field of dynamic networks ( _Asur, Parthasarathy & Ucar, 2007_ ; _Giatsoglou & Vakali, 2013_ ; _Palla, Barabasi & Vicsek, 2007_ ; _Takaffoli et al., 2011_ ; _Tantipathananandh, Berger-Wolf & Kempe, 2007_ ; _Roy Chowdhury & Sukumar, 2014_ ; _Gauvin, Panisson & Cattuto, 2014_ ; _Greene, Doyle & Cunningham, 2010_ ; _Aktunc et al., 2015_ ; _Albano, Guillaume & Le Grand, 2014_ ). These changes are manifested as users join in or leave one or more communities, by friends mentioning each other to attract attention or by new users referencing a total stranger. These trivial interactions seem to have a minor effect on the local structure of a social network. However, the network dynamics could lead to a non-trivial transformation of the entire community structure over time, and consequently create a need for reidentification. Particularly in OSNs, the immensely fast and unpredictably fluctuating topological structure of the resulting dynamic networks renders them an extremely complicated and challenging problem. Additionally, important questions related to the origin and spread of online messages posted within these networks, as well as the dynamics of interactions among online users and their corresponding communities remain unanswered. 

To this end, we present a framework for analyzing and ranking the community structure, interaction and evolution in graphs. We also define a set of different evolution scenarios, which our method can successfully identify. A community here is essentially a subgraph which represents a set of interacting users as they tweet and mention one another. The edges of the subgraph represent the mentions made between users. A dynamic community is formed by a temporal array of the aforementioned communities with the condition that they share common users ( _Cazabet & Amblard, 2014_ ; _Nguyen et al., 2014_ ). Community evolution detection has been previously used to study the temporal structure of a network ( _Gauvin, Panisson & Cattuto, 2014_ ; _Greene, Doyle & Cunningham, 2010_ ; _Palla, Barabasi & Vicsek, 2007_ ; _Takaffoli et al., 2011_ ). However, even by establishing only the communities that sustain interest over time, the amount of communities and thus metadata that a user has to scan through is immense. In our previous work ( _Konstantinidis, Papadopoulos & Kompatsiaris, 2013_ ), we proposed an adaptive approach to discover communities at points in time of increasing interest, but also a size-based varying threshold 

for use in community evolution detection. Both were introduced in an attempt to discard trivial information and to implicitly reduce the available content. Although the amount of information was somewhat reduced, the extraction of information still remained a tedious task. Hence, to further facilitate the browsing of information that a user has to scan through in order to discover items of interest, we present a sorted version of the data similarly to a search engine. The sorting of the data is performed via the ranking of dynamic communities on the basis of seven distinct features which represent the notions of Time, Importance, Structure, Context and Integrity (TISCI). Nonetheless, the sorting of textual information and thus some kind of summarization is only a side-effect of the dynamic community ranking. The main impact lies in the identification and monitoring of persistent, consistent and diverse groups of people who are bound by a specific matter of discussion. 

The closest work to dynamic community ranking was recently presented by _Lu & Brelsford (2014)_ in a behavioral analysis case study and as such it is used here as a baseline for comparison purposes. However, it should be mentioned that the ranking was not the primary aim of their research and that the communities were separately sorted by size thus missing the notions of importance, temporal stability and content diversity which are employed in the proposed framework. To the best of our knowledge, this is the first time that structural, temporal, importance and contextual features are fused in a dynamic community ranking algorithm for a modern online social network application. 

Although the overall problem is covered by the more general field of evolving network mining, it actually breaks down in many smaller issues that need to be faced. Table 1 presents the decomposition of the problem into these issues, together with popular available methods which can be used to overcome them, along with the techniques employed by _Lu & Brelsford (2014)_ and the ones proposed by the TISCI framework which is presented here. 

In this work, we consider the user activity in the form of mentioning posts, the communities to which the users belong, and most importantly, the evolutionary and significance characteristics of these communities and use them in the ranking process. The proposed analysis is carried out in three steps. In the first step, the Twitter API is used to extract mentioning messages that contain interactions between users and a sequence of time periods is determined based on the level of activity. Then, for each of these periods, graph snapshots are created based on user interactions and the communities of highly interacting users are extracted using the Infomap community detection method ( _Rosvall & Bergstrom, 2008_ ). During the second step, the community evolution detection process inspects whether any communities have persisted in time over a long enough period (eight snapshots). In the last and featured step, the evolution is studied in order to rank the communities and their metadata (i.e., tweeted text, hashtags, URLs, etc.) with respect to the communities’ persistence, stability, centrality, size, diversity and integrity characteristics, thus creating dynamic community containers which provide structured access to information. The temporal (evolutional) and contextual features are also the main reason why a static community detection method was employed instead of a dynamic method which 

**Table 1 Deconstruction of the evolving network mining problem.** 

|**Subproblem**|**Available methods**|**_Lu & Brelsford (2014)_**|**Proposed framework**|
|---|---|---|---|
|Granularity<br>selection|Event-based<br>Time-based<br>Activity-based|Event-based|Time-based|
|Community<br>detection|Louvain<br>Infomap<br>Modularity Optimization|Infomap|Infomap|
||Jaccard|||
|Set<br>similarity|Sorensen<br>Euclidean|Jaccard|Jaccard|
||Cosine|||
|Feature<br>fusion|Reciprocal Rank<br>Multi-criteria analysis<br>Condorcet|None|Reciprocal Rank<br>Fusion|
|Information<br>ranking|Size<br>Centrality<br>TISCI|Size|TISCI|

would aggregate the information such as the one proposed by _Nguyen et al. (2014)_ . 

In order to evaluate the proposed framework it is applied on three datasets extracted from Twitter to demonstrate that it can serve as a means of discovering newsworthy pieces of information and real-world incidents around topics of interest. The first dataset was collected by monitoring discussions around tweets containing vocabulary on the 2014 season of BBC’s Sherlock, the second and third contain discussions on Greece’s 2015 January and September elections, and the last one containing vocabulary regarding the 2012 presidential elections in the US ( _Aiello et al., 2013_ ). Three community detection methods are also employed to demonstrate that Infomap is the preferable scheme. 

Due to the lack of ground truth datasets for the evaluation of the proposed framework, we devised and are proposing a novel, context-based evaluation scheme which could serve as a basis for future work. It is our belief that by studying the contents of discussions being made in groups and the evolution of these groups we can produce a better understanding of the users’ and communities’ behavior and can give deeper insights into unfolding large-scale events. Consequently, our main contributions can be summed up in the following: 

- a novel ranking framework for dynamic communities based on temporal and contextual 

- features; 

- a context-based evaluation scheme aimed to overcome the absence of ground truth 

- datasets for the community discovery analysis; 

- an empirical study on three Twitter datasets demonstrating the merits of the proposed 

- framework. 

An additional asset of the TISCI ranking method, which is the main contribution of this paper, is that it was created to work with any kind of community evolution detection 

method that retains discrete temporal information and that it is independent of the choice of the community detection algorithm applied to the individual timeslots. 

## **RELATED WORK** 

Mining OSN interactions is a topic that has attracted considerable interest in recent years. Interaction analysis provides insights and solutions to a wide range of problems such as cyber-attacks ( _Wei et al., 2015_ ), recommendation systems ( _Kim & Shim, 2014_ ; _Gupta et al., 2013_ ), summarization ( _Schinas et al., 2015_ ; _Lin, Sundaram & Kelliher, 2008_ ) and information diffusion ( _Yang, McAuley & Leskovec, 2013_ ). 

One of the most recent attempts comes from _McKelvey et al. (2012)_ who presented the Truthy system for collecting and analyzing political discourse on Twitter, providing realtime, interactive visualizations of information diffusion processes. They created interfaces containing several key analytical components. These elements include an interactive layout of the communication network shared among the most retweeted users of a meme and detailed user-level metrics on activity volume, sentiment, inferred ideology, language, and communication channel choices. 

TwitInfo is another system that provides network analysis and visualizations of Twitter data. Its content is collected by automatically identifying ‘‘bursts’’ of tweets ( _Marcus et al., 2011_ ). After calculating the top tweeted URLs in each burst, it plots each tweet on a map, colored according to sentiment. TwitInfo focuses on specific memes, identified by the researchers, and is thus limited in cases when arbitrary topics are of interest. Both of the aforementioned frameworks present an abundance of statistics for individual users but contrary to our method, they do not take into account the communities created by these users or the evolution of these communities. 

_Greene, Doyle & Cunningham (2010)_ presented a method in which they use regular fortnight time intervals to sample a mobile phone network in a two month period and extract the communities created between the users of the network. Although the network selected is quite large and the method is also very fast; the system was created in order to be applied on a mobile phone network which renders it quite different to the networks studied in this paper. The collected data lack the topic of discussion and the content of the messages between users, so there is no way to discover the reason for which a community was transformed or the effect that the transformation really had on the topic of that community. Moreover, although the features of persistence and stability are mentioned in the paper, no effort was made in ranking the communities. Nonetheless, due to its speed and scalability advantages, in this paper we decided to employ and extend their method by introducing a couple of optimization tweaks which render it suitable for large scale applications such as the analysis of an OSN. 

Finding the optimal match between communities in different timeslots was proposed in _Tantipathananandh, Berger-Wolf & Kempe (2007)_ , where the dynamic community detection approach was framed as a graph-coloring problem. Since the problem is NPhard, the authors employed a heuristic technique that involved greedily matching pairs of node-sets in between timeslots, in descending order of similarity. Although this technique 

has shown to perform well on a number of small well-known social network datasets such as the Southern Women dataset, as the authors state in the paper, it does not support the identification of dynamic events such as community merging and splitting thus losing significant information which is of utmost importance in the proposed ranking framework which heavily relies on the content and context of the tweets. 

_Takaffoli et al. (2011)_ considered the context of the Enron (250 email addresses in the last year from the original dataset) and DBLP (three conferences from 2004 to 2009) datasets for evaluation purposes, but similar to _Greene, Doyle & Cunningham (2010)_ they also studied the context independently of community evolution. They focused on the changes in community evolution and the average topic continuation with respect to changes in the similarity threshold. The analyzed data presented valuable information as to how to select the similarity threshold but no insight as to important communities, their users or specific topics. 

Another dynamic community detection method used to extract trends was introduced by _Cazabet et al. (2012)_ . They created an evolving network of terms, which is an abstraction of the complete network, and then applied a dynamic community detection algorithm on this evolving network in order to discover emerging trends. Although the algorithm is very effective for locating trends, it does not consider the interactions made between various users or the evolution of the communities. 

The work by _Lin, Sundaram & Kelliher (2008)_ bears some similarities in terms of motivation as they also want to gain insights into large-scale involving networks. They do this via extracting themes (concepts) and associating them with users and activities (e.g., commenting) and then try to study their evolution. However, they provide no way of ranking the extracted themes, which is the focus of our work. 

One of the main problems in detecting influential communities in temporal networks is that most of the time they are populated with a large amount of outliers. While tackling the problem of dynamic network summarization, _Qu et al. (2014)_ capture only the few most interesting nodes or edges over time, and they address the summarization problem by finding interestingness-driven diffusion processes. 

_Ferlez et al. (2008)_ proposed TimeFall which performs time segmentation using cutpoints, community detection and community matching across segments. Despite the fact that they do not rank the communities, the proposed scheme could be employed to extract and detect evolving communities which would in turn be ranked by the TISCI framework. 

In _Mucha et al. (2010)_ , the concept of multiplex networks is introduced via the extension of the popular modularity function and by adapting its implicit null model to fit a layered network. Here, each layer is represented with a slice. Each slice has an adjacency matrix describing connections between nodes which belong to the previously considered slice. Essentially, they perform community detection on a network of networks. Although these frameworks technically require a network to be node-aligned (all nodes appear in all layers/timeslots), they have been used explicitly to consider relatively small networks in which that is not the case by using zero-padding. However, this creates a huge overhead in OSNs since the majority of users does not appear in every timeslot. In addition, _Mucha et_ 

_al. (2010)_ do not provide any method for the ranking of the extracted communities, which is the focus of this paper. 

A method for ranking communities, specifically quasi-cliques, was proposed by _Xiao et al. (2007)_ in which they rank the respective cliques in respect to their betweeness centrality. However, they also do not take temporal measures into consideration and apply their method on a call graph from a telecom carrier and a collaboration network of co-authors thus excluding the context of the messages. 

The most recent work regarding the extraction of information using evolving communities was presented in _Lu & Brelsford (2014)_ which studied the behavior of people discussing the 2011 Japanese earthquake and tsunami. Although they did rank the static communities by size, the evolution regarded only the _before_ and _after_ periods, so no actual dynamic community ranking was performed. 

## **OSN ANALYSIS FRAMEWORK** 

OSN applications comprise a large number of users that can be associated to each other through numerous types of interaction. Graphs provide an elegant representation of data, containing the users as their vertices and their interactions (e.g., mentions, citations) as edges. Edges can be of different types, such as simple, weighted, directed and multiway (i.e., connecting more than two entities) depending on the network creation process. 

### **Notation** 

In this paper, we employ the standard graph notation _G_ = ( _V ,E,w_ ), where _G_ stands for the whole network; _V_ stands for the set of all vertices and _E_ for the set of all edges. In particular, we use lowercase letters ( _x_ ) to represent scalars, bold lowercase letters ( **x** ) to represent vectors, and uppercase letters ( _X_ ) to represent matrices. A subscript _n_ on a variable ( _Xn_ ) indicates the value of that variable at discrete time _n_ . We use a snapshot graph to model interactions at a discrete time interval _n_ . In _Gn_ , each node _vi_ ∈ _Vn_ represents a user and each edge _eij_ ∈ _En_ is associated with a directed weight _wij_ corresponding to the frequency of mentions between _vi_ and _vj_ . The interaction history is represented by a sequence of graph snapshots ⟨ _G_ 1 _,G_ 2 _,...,Gn,..._ ⟩. A community _Ci,n_ which belongs to the set of communities _C_ = � _C_ 1 _,_ 1 _,...,Ci,n,..._ � is defined here as a subgraph comprising a subset _Vcomm_ ⊆ _V_ of nodes such that connections between the nodes are denser than connections with the rest of the network. A dynamic community _Ti,n_ which belongs to the set _T_ = � _T_ 1 _,_ 1 _,...,Ti,n,...,Ti,N_ −1� of time-evolving communities, is defined as a series of subgraphs that consist of subsets of all the nodes in _V_ and the set of interactions among the nodes in these subsets that occur within a set of _N_ timeslots. 

### **Framework description** 

This section describes the proposed framework in three parts: community detection, community evolution detection and ranking. Figure 1 illustrates all the steps of the proposed framework. 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0008-00.png]

<!-- Start of picture text -->
Pre-processsing Mentions,<br>Twitter Data (Information hashtags, urls<br>Extraction) and text in time<br>Community<br>Temporal Adjacency Temporal Data<br>Detection<br>Matrices Formation Discretization<br>(Infomap)<br>Evolution Detection Process<br>Ranking & Info Fusion<br>Community<br>Community<br>Evolution<br>Size<br>Detection<br>Persistence<br>x Outcome<br>Stability<br>Popular<br>Textual Diversity hashtags,URLs, DyCCos<br>textual content (JSON)<br>Centrality<br>Size<br>Most influential<br>Theseus Coef. users and<br>communities<br><!-- End of picture text -->

**Figure 1 Block diagram of the proposed framework.** 

#### **_Interaction data discretization and graph creation_** 

The tweet timestamp and a corresponding sampling frequency are used to group the interactions into timeslots. The selection of time granularity (inverse sampling frequency) for each network is based on the change in activity. The aim is to create clear sequential graph snapshots of the network as presented in Fig. 2. The sampling time should be meaningful on its own (hours, days) but individually for each case as well. For example, for the Greek election and Sherlock series datasets, a 24-hour period was selected to detect day-by-day changes to the flourishing discussions during the anticipation period of the corresponding events (Election Day, episode broadcasting) and the post-event reactions. The 24-hour period in conjunction with the deep search performed during the evolution 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0009-00.png]

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0009-01.png]

<!-- Start of picture text -->
(a) (b)<br>(c) (d)<br><!-- End of picture text -->

**Figure 2 Referencing frequency activity for the four networks.** (A) January 2015 Greek elections, (B) September 2015 Greek elections, (C) 2012 US elections and (D) 2014 BBC’s Sherlock series. 

detection process, allows the framework to discover persistent communities over a one week time-frame. 

Every node in the resulting graphs represents a Twitter user who communicated tweets in the datasets by mentioning or being mentioned. A mention, and thus a directed edge between two users is formed when one of the two creates a reference to the other in his/her posted content via use of the @ symbol. The number of mentions between them forms the edge weight. 

#### **_Community detection_** 

Given a social network, a community can be defined as a subgraph comprising a set of users that are typically associated through a common element of interest. This element can be as varied as a topic, a real-world person, a place, an event, an activity or a cause ( _Papadopoulos et al., 2012_ ). We expect to discover such communities by analyzing mention networks on Twitter. There is considerable work on the topic and a host of different community detection approaches appear in literature ( _Fortunato, 2010_ ; _Papadopoulos et al., 2012_ ). Due to the nature of Twitter mention networks, notably their sparsity and size, in this paper we apply the Infomap method ( _Rosvall & Bergstrom, 2008_ ) to detect the underlying community structures. Infomap optimizes the map equation ( _Rosvall, Axelsson & Bergstrom, 2009_ ), which exploits the information-theoretic duality between the problem of compressing data, and the problem of detecting and extracting significant patterns or structures within those data. The Infomap method is essentially built based 

**Table 2 Number of detected dynamic communities with and without the timeslot delay.** 

|||**Louvain**|**Newman**|**Infomap**|
|---|---|---|---|---|
|US election|Delay|1,696|1,021|4,422|
||No delay|985|579|2,646|
|Shlk|Delay|1,369|1,175|3,374|
|eroc|No delay|638|544|1,684|
|Greek election|Delay|322|266|1,120|
|January|No delay|235|191|763|
|Greek election|Delay|219|198|639|
|September|No delay|144|127|403|

on optimizing the minimum description length of the random walk on the network. The Infomap scheme was selected for three reasons; first, according to _Lancichinetti & Fortunato (2009)_ and _Granell et al. (2015)_ and our own preliminary results, Infomap is very fast and outperforms even the most popular of community detection methods such as Louvain ( _Blondel et al., 2008_ ) and Newman’s modularity optimization technique ( _Newman, 2006_ ). Further, the low computational complexity of _O_ ( _m_ ) ( _m_ signifies the number of edges in a graph) encourages its use on graphs of large real networks. Last, _Lu & Brelsford (2014)_ used it in their experimental setup and as such it is suitable for comparative purposes. It should be noted that the focus of the framework is to rank the dynamic communities independently from the method used for their detection and not to perform an exhaustive comparison of algorithms able to process dynamic networks. Nonetheless, Fig. 3 as well as Table 2 provide support in favor of Infomap in comparison to the Louvain and Newman methods, as Infomap detects the most communities and significantly more from the middle region. Figures 3, 4C and 4D show the performance of the Louvain and the modularity optimization technique. They both seem to detect either very large or relatively small communities, which are out of the middle section. The middle section poses the most interest for this study as it contains reasonably populated groups for the purposes of a discussion. In the future, it may be interesting to thoroughly investigate the sensitivity of results with respect to the employed community detection method. 

#### **_Community evolution detection_** 

The problem of finding communities in static graphs has been addressed by researchers for several years ( _Blondel et al., 2008_ ; _Newman, 2006_ ; _Giatsoglou, Chatzakou & Vakali, 2013_ ). However, the highly dynamic nature of OSNs has moved the spotlight to the subject of dynamic graph analysis ( _Nguyen et al., 2014_ ; _Asur, Parthasarathy & Ucar, 2007_ ; _Giatsoglou & Vakali, 2013_ ; _Palla, Barabasi & Vicsek, 2007_ ; _Takaffoli et al., 2011_ ; _Roy Chowdhury & Sukumar, 2014_ ). 

In this paper, we represent a dynamic network as a sequence of graph snapshots ⟨ _G_ 1 _,G_ 2 _,...,Gn,..._ ⟩. The objective is to detect and extract dynamic communities _T_ by identifying the communities _C_ that are present in the network across a set of _N_ timeslots and create a container which includes a variety of metadata such as popular hashtags and URLs, influential users and the posted text. A dynamic community is represented by the 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0011-00.png]

**Figure 3 Community Jaccard distance (similarity) over community size.** Results using the Infomap (A, B), Newman (C, D) and Louvain (E, F) community detection algorithms for the 2014 BBC’s Sherlock series (A, C, E) and the 2012 US elections (B, D, F). The red dots signify the undetected communities which were missed due to the absence of the time-delay search, whereas the blue-ones signify commonly detected communities. 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0012-00.png]

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0012-01.png]

<!-- Start of picture text -->
(a) (b)<br>(c) (d)<br><!-- End of picture text -->

**Figure 4 Population of matching nodes per timeslot for the Sherlock dataset.** (A) Infomap with a threshold of 0.3 (TISCI), (B) Infomap with a threshold of 0.5 ( _Lu & Brelsford, 2014_ ), (C) Louvain with a threshold of 0.3 ( _Greene, Doyle & Cunningham, 2010_ ) and (D) Newman with a threshold of 0.3. Every line is essentially a dynamic community. 

timeline of the communities of users that it comprises. The difference between sets _C_ and _T_ is that the former contains every static community in every available timeslot, whereas the latter contains sequences of communities that evolve through time. In both _Ci,n_ and _Ti,n i_ is a counter of communities and dynamic communities respectively, while particularly in _Ti,n n_ represents the timeslot of birth of the dynamic community. Figure 5 presents an example of the most frequent conditions that communities might experience: birth, death, irregular occurrences, merging and splitting, as well as growth and decay that register when a significant percentage of the community population is affected. In the example of Fig. 5, the behavior of six potential dynamic communities is studied over a period of three timeslots ( _n_ −1 _,n,n_ +1). Dynamic community _T_ 1 _,n_ − _x_ originated from a previous timeslot _n_ − _x_ which then split up into a fork formation in timeslot _n_ . In _T_ 1 _,n_ − _x_ , _x_ is an integer valued variable representing the timeslot delay which can acquire a maximum value of _D_ (1 ≤ _x_ ≤ _D_ ≤ _N_ ). The split indicates that for some reason the members of _C_ 1 _,n_ −1 broke up into two separate smaller groups in timeslot _n_ , which also explains the change in size. In our case it could be that a large group of users engaged in conversation during _n_ − 1 but split up and are not cross mentioning each other in _n_ and _n_ + 1. Moreover, although the 

second group ( _C_ 2 _,n_ ) instigated a new dynamic community _T_ 7 _,n_ , it continued its decaying activity for one more timeslot and then dispersed (community death). Nonetheless, both are obviously important to the evolution of the community and the separation poses a great interest from a content point of view as to the ongoing user discussion and as to why they actually split up. Both can be answered by using the metadata stored in the container corresponding to the dynamic community. A dual example is that of _T_ 2 _,n_ −1 and _T_ 3 _,n_ − _x_ in which two communities started up as weak and small but evolved through a merger into one very strong, large community that continues on to _n_ + 2. In this case it could be that two different groups of people witnessed the same event and began conversing on it separately. As time went by, connections were made between the two groups and in the _n_ timeslot they finally merged into one. Actually, the community continued to grow as shown on the _n_ + 1 timeslot. _T_ 4 _,n_ −1 and _Tn/a_ were both created (community birth) in _n_ − 1 and both disappeared in _n_ differentiating in that _T_ 4 _,n_ −1 reappears in _n_ + 1 (irregular occurrence) while _Tn/a_ does not and thus a dynamic community is not registered. This is the main reason why a timeslot delay is introduced in the system as will be described later; a search strictly between communities of consecutive timeslots would result in missing such re-occurrences. 

To study the various lifecycle stages of a community, the main challenge pertains to the computational process used to identify and follow the evolution of any given community. On the one hand, it should be able to effectively map every community to its corresponding timeline, and on the other hand it should be as less of a computational burden as possible to be applicable to massive networks. However, community matching techniques presume a zero-to-one or one-to-one mapping between users in two communities, thus not supporting the identification of the above conditions in the lifecycle of a dynamic community. In order to overcome this predicament, we employ a heuristic by _Greene, Doyle & Cunningham (2010)_ relying on a user-defined threshold to determine the matching between communities across different timeslots. 

The algorithm steps are presented in more detail as follows. Initially, the first set of communities { _C_ 11 _,C_ 21 _,...,Ci_ 1 _,...,Ck_ 1} (i.e., the first snapshot) is extracted by applying the Infomap community detection algorithm ( _Rosvall & Bergstrom, 2008_ ) to the _G_ 1 graph. A dynamic community marker _Ti,_ 1 (where _i_ = [1 _,k_ ]) is assigned to each community from this snapshot. Next, the second set of communities is extracted from the _G_ 2 graph and a matching process is performed between all the community combinations from the two consecutive snapshots in order to determine any possible evolution from the first snapshot to the next. The dynamic communities _T(_ 1 _,_ 2 _,...,k),_ 1 are then updated based on that evolution. For example, if _Ca_ 1 does not appear in the second snapshot, _Ta,_ 1 is not updated; a split is registered if the community appears twice in the new timeslot, and a merger marker is assigned if two or more communities seem to have merged into one. 

One of the problems community evolution detection processes face is the lack of consistency in the users’ behavior. The lack of consistent and sequential behavior results in communities being labeled dead when in fact they could just be delayed. In order to avoid potential false positives of community deaths, a trail of several snapshots is retained; meaning that the search covers a wider range of timeslots in total instead of just the 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0014-00.png]

**Figure 5 A study of six potential dynamic communities tracked over three timeslots.** The seven most frequent conditions that communities might experience are birth (concentric circles), death (no exiting arrow), irregular occurrences (skipped timeslot), merging and splitting, as well as growth and decay. 

immediate previous one. The length of the trail depends on the selected granularity of the discretization process, in a manner that a meaningful period is covered (i.e., if the sampling is performed on a daily basis, the trail will consist of seven timeslots in order to provide a week’s depth). Hence, if the evolution of a community is not detected in the immediate to last timeslot, the system queries the _D_ previous ones in a ‘‘last come, first served’’ order. This means that the search progresses through the trail until a match is found, in which case the search is terminated and the dynamic community is observed to have skipped a timeslot. If no matching community is detected, the community is considered dead. The proof of necessity for such a delay is shown on Table 2. The evolution detection procedure is repeated until all graphs have been processed. It should be noted that the decision for the delay being set to only a few timeslots instead for the whole trail, was made by considering the computational burden of the system in conjunction to the fact that people lose interest. If the users comprising the community do not engage in the discussion for a significant period of time, it would be safe to say, that the community has been dismantled. 

In order to determine the matching between communities, the Jaccard coefficient is employed ( _Jaccard, 1912_ ). Following comparative preliminary results between the Jaccard 

and the Sorensen index (dice coefficient) ( _Sørensen, 1948_ ), the former was selected due to its efficiency. In fact, the Jaccard similarity is still one of the most popular similarity measures in community matching ( _Yang, McAuley & Leskovec, 2013_ ; _Alvarez, Sanz-Rodríguez & Cabrera, 2015_ ). The similarity between a pair of consecutive communities _Cin_ and _C(i_ ( _n_ − _td_ ) _)_ is calculated by use of the following formula, where timeslot delay _td_ ∈[1 _,_ 7]: 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0015-01.png]

If the similarity exceeds a matching threshold _φ_ , the pair is matched and _Cin_ is added to the timeline of the _Ti,n_ dynamic community. As in _Greene, Doyle & Cunningham (2010)_ , _Takaffoli et al. (2011)_ and _Lu & Brelsford (2014)_ , the similarity threshold _φ_ is a constant threshold. Following a more extensive analysis on the impact of the threshold selection, Greene suggested the use of 0.3 which concurs with our own results. Figure 4 illustrates that 0.2 allows the creation of many strings of small communities, whereas 0.5 suppresses a lot of communities from the middle region which holds most of the information required for a fuller investigation. 

#### **_Dynamic community ranking using TISCI_** 

Although the evolution detection algorithm is efficient enough to identify which communities are resilient to the passing of time, it does not provide a measure as to which communities are worth looking into and which are not. A solution to this shortcoming is presented here via the TISCI score that ranks the evolving communities on the basis of seven distinct features which represent the notions of Time, Importance, Structure, Context and Integrity. Specifically, we employ persistence and stability which are temporal measures, normalized-community-centrality which is a relational importance measure, community-size which is a structural measure, mean-textual-entropy and unique-URL average which are contextual measures, and an integrity coefficient inspired by the ‘‘ship of Theseus’’ paradox. 

Persistence is defined as the characteristic of a dynamic community to make an appearance in as many timeslots as possible (i.e., overall appearances/total number of timeslots), and stability as the ability to appear in as many consecutive timeslots as possible disregarding the total number of appearances (i.e., overall consecutive appearances/total number of timeslots). 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0015-06.png]

<!-- Start of picture text -->
� mn =1 δ [ a [ n ]]<br>Persistence ( Tx,y ) = 2<br>m<br>� mn =2 δ [ a [ n ]− a [ n − 1]]<br>Stability ( Tx,y ) = 3<br>m − 1<br><!-- End of picture text -->

where _δ_ is the impulse function, _m_ represents the total number of timeslots, _x,y_ are the labels of the oldest community in _Tx,y_ and 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0015-08.png]

<!-- Start of picture text -->
1 ∀ Ci,n  ∈ Tx,y<br>a [ n ] = . (4)<br>0 otherwise<br>� �<br><!-- End of picture text -->

We expect consistent dynamic communities to be both persistent and stable as the combination of these features shows either a continuous interest in a subject or its evolution to something new. As such we combine the two features into one via multiplication. Figure 4 shows how stable and how persistent the communities are with respect to the actual number of persistent users. Moreover, it shows the number of people who persist in time within a community in respect with the community’s persistence and stability for the Infomap as well as for the Louvain and Newman methods. 

Google’s PageRank ( _Brin & Page, 1998_ ) is used as the centrality feature which measures the number and quality of links to a community in order to determine an estimate of how important that community is. The same measure is also applied to the users from every dynamic community, ranking them according to their own centrality and thus providing the most influential users per timeslot. There is however a difference between the two in how the final centrality values are extracted, since different timeslots create different populations between the static graphs. Although this does not affect the users’ centralities as they are compared to each other within the timeslot, it does however influence the communities’ centrality measures due to the difference in populations. In order to compare centrality measures from different timeslots, we employ the normalized PageRank solution as proposed in _Berberich et al. (2007)_ . The Mean Centrality as it is used here is defined as: 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0016-02.png]

where _k_ is the number of communities per timeslot. 

One of the measures that provides a sense of popularity is virality which in the case of Twitter datasets translates into multiple bursts of mentions in a short time. This can happen either due to an event or because an influential user (e.g., major newspaper account) posted something of interest. On the other hand, Lu and Berlsford used the lack of increased community size as an indication of disruption in the telecommunication services. For this reason we consider the increased size of a dynamic community as a feature that requires attention. Here, the feature of size is defined as the average size of the static communities that comprise it. 

The integrity measure employed is an extension of the ship of Theseus coefficient. The ship of Theseus, also known as Theseus’s paradox, is a thought experiment that raises the question of whether an object which has had all its components replaced remains fundamentally the same object ( _Rea, 1995_ ). We apply this theory to find out the transformation sustained by the dynamic community by calculating the number of consistent nodes within the communities which represents the integrity and consistency of the dynamic community. 

Twitter datasets differ quite a lot to other online social networks since the user is restricted to 140 characters of text. Given this restriction, we assume that it is safe to say that there is a connection between the entropy of tweeted words used in a community (discarding URLs, mentions, hashtags and stopwords), the effort the users put into posting those tweets, and the diversity of its content. Whether there is a discussion between the 

users or a presentation of different events, high textual entropy implies a broader range of information and therefore more useful results. An added bonus to this feature is that spam and empty tweets containing only hashtags or mentions, as is the case in URL attention seeking tweets, rank even lower than communities containing normal retweets. For the ranking we employ the mean textual diversity of the dynamic community. The textual diversity in a community _Ci_ is measured by Shannon’s entropy _H_ of the text resulting from the tweets that appear in that community as follows: 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0017-01.png]

<!-- Start of picture text -->
k<br>H ( Ci ) = �− p ( Wm ) log 2( p ( Wm )) (6)<br>m =1<br><!-- End of picture text -->

where _p_ ( _Wm_ ) is the probability of a word _Wm_ appearing in a community containing _M_ words and is computed as follows: _p_ ( _Wm_ ) = ( _freq_ ( _Wm_ )) _/_ ( _M_ ) _._ (7) 

The second contextual feature to be employed regards the references cited by the users via URLs in order for them to point out something they consider important or interesting. In fact, the URLs hold a lot more information than the single tweet and as such we also consider it useful for discovering content-rich communities. The ranking in this case is performed by simply computing the average of unique URLs in each dynamic community over time. 

Since we have an array of six features, we have to combine them into a single value in order to rank the dynamic communities. The final ranking measure for every dynamic community is extracted by employing the Reciprocal Rank Fusion (RRF) ( _Cormack, Clarke & Buettcher, 2009_ ) method; a preference aggregation method which essentially provides the sum of the reciprocals ranks of all extracted aforementioned features _Q_ : 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0017-05.png]

<!-- Start of picture text -->
| Q |<br>1<br>RRF  = � (8)<br>α  + rankq<br>q =1<br><!-- End of picture text -->

where _α_ is a constant which is used to mitigate the impact of high rankings by outlier systems. _Cormack, Clarke & Buettcher (2009)_ set the constant to 60 according to their needs although the choice, as they state, is not critical and thus we prefer a lower score equal to the number of dynamic communities to be considered. 

Despite its simplicity, the RRF has proven to perform better than many other methods such as the Condorset Fuse or the well established CombMNZ ( _Cormack, Clarke & Buettcher, 2009_ ) and is considered one of the best baseline consensus methods ( _Volkovs, Larochelle & Zemel, 2012_ ). In addition, it requires no special voting algorithm or global information and the ranks may be computed and summed one system at a time, thus avoiding the necessity of keeping all the rankings in memory. However, this preference aggregation method is not without flaws, as it could potentially hide correlations between feature ranks. Although, in other applications this could pose a problem, as shown in Table 3 the lack of correlation between the features’ ranks encourages us to employ this simple but useful method. The correlation was measured using the Spearman rank-order correlation coefficient. 

**Table 3 Feature ranking similarity comparison using Spearman’s rank correlation coefficient averaged across all three datasets.** 

||**Centrality**|**Perstability**|**Size**|**Textdiversity**|**Theseus**|**Urldiversity**|**TISCI**|
|---|---|---|---|---|---|---|---|
|Centrality|1.0|0.046|0.051|0.032|−0.021|0.006|0.021|
|Perstability|0.046|1.0|0.032|0.154|0.015|0.047|0.029|
|Size|0.051|0.032|1.0|0.156|0.005|0.002|0.011|
|Textdiversity|0.032|0.154|0.156|1.0|0.034|0.055|0.029|
|Theseus|−0.021|0.015|0.005|0.034|1.0|−0.008|0.016|
|Urldiversity|0.006|0.047|0.002|0.055|−0.008|1.0|−0.01|
|TISCI|0.021|0.029|0.011|0.029|0.016|−0.01|1.0|

### **Complexity and scalability** 

When it comes to temporal interaction analysis, scalability is always an issue. The cost of the TISCI framework is _O_ ( _m_ + _k_<sup>2</sup> + _c_ · _w_ ) where _m_ are the number of edges for the Infomap method, _k_ is the number of communities of each row in the evolution detection scheme, and _c_ and _w_ are the numbers of dynamic communities and words in each community in the ranking stage. Although currently, the framework would not scale well due to the squared complexity of the evolution detection process, future work will involve the use of Local Sensitivity Hashing to speed up the operation. 

## **EXPERIMENTAL STUDY** 

Despite the proliferation of dynamic community detection methods, there is still a lack of benchmark ground truth datasets that could be used for the framework’s testing purposes. Instead, the results presented in this paper were attained by applying our framework on three Twitter interaction network datasets as described in the following section. 

### **Datasets** 

The tweets related to the US election of 2012 were collected using a set of filter keywords and hashtags chosen by experts ( _Aiello et al., 2013_ ). Keywords and hashtags in Greek and English containing all the Greek party names as well as their leaders’ were used for the Greek elections of 2015. Last, variations of the names ‘Sherlock’ and ‘Watson’ were used for the Sherlock series dataset. We chose these three datasets as they all share a number of useful features but also have significant differences as one may deduce from the data description and the basic network characteristics which are presented in Table 4. On the one hand all of the datasets regard major events that generate a large volume of communication and are mostly dominated by English-language contributors, making analysis simpler for the majority of researchers. On the other hand, the US election (including voting, vote counting, speculation about results and subsequent analysis) lasted two days, whereas the Greek elections and the Sherlock frenzy lasted 10 days and two weeks, respectively. Similarly, in an event focused discussion such as the US election, almost all the focus is either on specific events/announcements or specific people associated with the events, whereas topics in a general discussion regarding a fictitious character tend to be more spread out over time and to overlap with other topics while becoming more active when specific events take place. These differences help us understand the ways that social networks are used in 

|**Table 4**<br>**Dataset statistics.**|||||
|---|---|---|---|---|
||**Sherlock**|**US Election**|**GR Election Jan**|**GR Election Sep**|
|# of tweets|2,904,321|4,148,782|2,748,613|1,084,304|
|# of tweets with mentions|1,412,358|2,967,779|1,836,296|622,590|
|# of hashtags|643,132|4,286,418|1,399,109|482,376|
|# of URLs|139,663|675,862|581,823|215,530|
|# of unique users|542,254|2,013,301|555,859|166,807|
|# of edges|1,595,435|4,190,883|2,368,396|744,824|
|# of communities|186,045|416,181|108,532|31,518|
|# reduced communities|37,106|73,170|32,231|11,681|
|# of evolution steps|9,211|8,843|4,336|1,610|
|# of dynamic communities|3,457|3,936|1,758|639|
|Samplingtime|24 h|3 h|24 h|24 h|

very different circumstances as well as that the variation in temporal structure depends heavily on the query itself. 

#### **_Sherlock Holmes dataset_** 

This real-world dataset is a collection of mentioning posts acquired by a crawler that collected tweets containing keywords and hashtags which are variations of the names ‘Sherlock’ and ‘Watson.’ The crawler ran over a period of two weeks; from the 31st of December 2013 to the 14th of January 2014, extracting messages containing mentions. The evolution detection process discovered 9,211 dynamic communities comprising 178,361 snapshot communities. The information we sought pertained to the various communities created between people who interact via mentions and are interested in the BBC’s Sherlock series, people who are influenced by these communities and any news that might give us more insight on this world wide phenomenon. 

The dynamic community structure resulting from this dataset is totally different from the two election ones in more ways than one. Initially, there are many diverse and smaller communities which persist over time that seem to be fairly detached from the rest. This means that the interest here is widely spread and the groups of people discussing the imminent or last episode of the series are smaller indicating that in most cases we are looking into friends chatting online. Nonetheless, the user can still acquire a variety of information such as the general feeling of the viewers, several spoilers regarding each episode, a reminder about when each episode starts and on what day, and also statistics on the viewership of the series. The latter was extracted from one of the largest communities which informed us that not only was the first episode viewed by an average of 9.2 million viewers but also that Chinese fans relish the series and especially the love theory between the two main characters (http://www.bbc.com/news/blogs-china-blog-25550426). Other typical topics of conversation include the anticipation of the series, commentary regarding the quality of the episode, commentary regarding the character and many more typical lines of discussion. A short list of findings is presented on Table 5. What is interesting enough is that conversations and opinions regarding the bad habits or the sexuality of the 

|**Table 5**|**Key findings from the Sherlock dataset.**||
|---|---|---|
||**Finding**|**URL (if available)**|
|1|Creators reveal they already have series four mapped out|https://goo.gl/5ZDCMt|
|2|Cumberbatch’s parents make Sherlock cameo|https://goo.gl/qPgtAj|
|3|Chinese fans relish new sherlock gay love theory as fans<br>relish new series||
|4|Episode scores highest timeshifted audience in UK TV<br>history|https://goo.gl/PkfHJs|
|5|January6th is Sherlock’s birthday||

character are pretty high in the rankings and that there are plenty of non-English speaking communities. One last remark concerns the DyCCo (ranked #9) which contains a plethora of shopping labels. Usually, consecutive shop labels are an indication of spam as they are usually consistent, stable and contain URLs with the sole purpose to lure a potential customer. However, in this case the shopping labeled communities contain references to books, movies and the original series of Sherlock Holmes sold by major retailers, thus classifying the DyCCo as one that a Sherlock enthusiast would actually be interested in. 

#### **_US election dataset_** 

The United States presidential election of 2012 was held on November 6th in 2012. The respective dataset was collected by using a set of filter keywords and hashtags chosen by experts ( _Aiello et al., 2013_ ). Despite retrieving tweets for specific keywords only, the data collected was still too large for a single user to organize and index in order to extract useful information. 

Here, the granularity selection of three hours was made based on the fact that there is a discrete but not wild change in activity. By employing a coarser granularity instead of an hourly one serves to reduce the time zone effect. Moreover, since all four political debates in 2012 lasted for an hour and a half, then twice the span of a debate seemed like a reasonable selection for Twitter users to engage in a political discussion. 

Studying the top 20 DyCCos provides a variety of stories which does not only contain mainstream news but other smaller pieces of information that journalists seek out. The first one for example, which is also the most heavily populated, regards a movement of motivating women into voicing their opinion by urging them to post photos of their ‘‘best voting looks’’ but also pleading for Tony Rocha (radio producer) to use his influence for one of the nominees. The first static community alone includes 2,774 people, some of which are @KaliHawk, @lenadunham, @AmmaAsante, @marieclaire and others. 

Overall, during Election Day people are mostly trying to collect votes for their candidate of choice by either trying to inspire themselves or ask from a celebrity to do so; whereas after the fact, everyone is either posting victory or hate posts, or commenting on what the election will bring the following day, whether or not the election was falsified/rigged. At all times people are referencing a number of journalists, bloggers and politicians (Herman Cain, Pat Dollard) as well as various newspapers, TV channels and famous blogs. Other examples include comments on racism stopping due to the reelection, a book on President Obama, 

##### **Table 6 Key findings from the US election dataset.** 

||**Finding**|**URL (if available)**|
|---|---|---|
|1|Women’s voting motivational movement on Instagram|https://goo.gl/OKs17u|
|2|President Obama hoops with S. Pippen on Election Day|https://goo.gl/Ybg83Z|
|3|Iran and Russia among countries with messages for Obama|https://goo.gl/hgiaaN|
|4|Mainstream media tipped the scales in favor of Obama|foxNews(removed)|
|5|Anti-Obamaprotests escalate at university|WashPost(removed)|

|**Table 7**|**Key findings from the Greek elections datasets.**||
|---|---|---|
||**Finding**|**URL (if available)**|
|1|Euro hits an 11-year low following the Syriza party victory|(removed)|
|2|Candidate slapped pollster over bad numbers<br>announcement|(removed)|
|3|Tsipras regains slim lead hours ahead of Greek vote|https://goo.gl/fZA0UX|
|4|Vandalisms at Syriza and New Democracy polling centers|https://goo.gl/3YEfRP|
|5|Far-rightpartyis the most voted bythe unemployed|https://goo.gl/Ydzd8R|

posts by a number of parishes and many more which unfortunately cannot be illustrated in this manuscript due to space restrictions. However, a short list of non-mainstream findings is presented on Table 6. 

One of the main anticipated characteristics of this particular set is that the news media, political analysts, politicians, even celebrities are heavily mentioned in the event of an election. 

#### **_Greek election datasets_** 

The two Greek elections of 2015 were held on January 25th and on September 20th and the collection of corresponding tweets was made using Greek and English keywords, hashtags and user accounts of all major running parties and their leaders. 

Although participation in the second election was almost cut in half with regard to the first, there are a few similarities in the dynamic communities that are of interest. The top 20 DyCCos of both datasets surfaced groups of an extremely wide and diverse background. Groups from Turkey, Italy, Spain and England anticipated Syriza’s (center-left anti-austerity party) potential wins in both elections and joined in to comment on all matters such as the Grexit, the future of the Greek people, how the Euro hit an 11 year low following the victory of the anti-austerity party but also that the markets managed to shake off the initial tremors created by it. Conspiracy tweets were also posted within a community mentioning operation Gladio; a NATO stay-behind operation during the Cold War that sought to ensure Communism was never able to gain a foothold in Europe, which then evolved into sending warnings to the Syriza party as Greece was supposedly being framed as an emerging hub for terrorists. A short list of non-mainstream findings is presented on Table 7. 

Although there were a lot of interesting international pieces of commentary such as the above, the framework did not miss the local communities where a strong presence was achieved by the far-left supporters, the Independent Greeks supporters, and a slightly 

milder presence from the right wing and extreme-right wing supporters all of whom were rooting for their party and pointing out the mistakes of the opposing ones. 

One of the similarities between the two election datasets which is rather impressive lies in the almost identical structure of the two evolutions as shown by the respective heatmaps in the Evaluation section. It is also worth mentioning that many influential users (e.g., @avgerinosx, @freedybruna) and politicians (e.g., @panoskammenos, @niknikolopoulos) who were extremely active in the first election, were also present in the second one. 

### **Data processing** 

Prior to the framework application, the network data is preprocessed as follows. Initially, all interaction data is filtered by discarding any corrupt messages, tweets which do not contain any interaction information and all self-loops (self-mentions) since they most frequently correspond to accounts who are trying to manipulate their influence score on Twitter. The filtered data is then sampled resulting in a sequence of activity-based snapshots. Figure 2 displays the mentioning activity of the four twitter networks. 

The process which puts the greatest computational burden on the framework involves the evolution detection. In order to speed up the searching operation, instead of using strings, the users’ names are hashed resulting in communities comprising sets of hashes. Moreover, we discard all the users’ hashes which appear strictly in a single timeslot since they are considered temporal outliers. However, they are not discarded from the metadata container as they may provide useful information. Two additional acceleration measures are: the discarding of communities with a population of less than three users, and, similarly to the scheme proposed by _Arasu, Ganti & Kaushik (2006)_ , a size comparison check prior to the Jaccard similarity calculation (i.e., if the size difference between the communities disallows a threshold overcome, there is no point in measuring their similarity). 

Every community in every timeslot is used as a query in a maximum of _D_ older timeslots, essentially searching for similar communities in a _D_ + 1 timeslot window. Whenever a similar community is found the search is halted and two possible scenarios take place. Either a new dynamic community is initiated or the query is added to an already active dynamic community. Each of these dynamic communities contains information such as text, hashtags, URLs, user centralities and edges which are all stored in a Dynamic Community Container (DyCCo). 

Following the formation of these DyCCos, a TF-IDF procedure is applied in order to extract valuable keywords and bigrams that will pose as a DyCCo guideline for the potential user that might interest him/er more. The corpus of the dataset (IDF) is created by using the unique set of words contained in each timeslot of every available dynamic community and the term frequency is computed by using the unique set of tweets within the community (i.e., only one of the repetitions is used in the case that the sentence was retweeted). For the purposes of better illustration and easier browsing, the products of the framework as seen in Fig. 6 consist of: 

- a word cloud per dynamic community containing the most popular: (a) hashtags, (b) 

- keywords, (c) bigrams, (d) domains and (e) text items; 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0023-00.png]

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0023-01.png]

**Figure 6 DyCCo structure and content illustration for the Sherlock Twitter dataset.** (A) A color heatmap displaying the evolution of the top 20 dynamic communities of BBC’s 2014 Sherlock TV series dataset. Each evolution series contains a characterization of the community based on the contained URLs. The background color varies between shades of blue and is an indication of the logged size of the specific community. The population increases as the shade darkens (the numbers on the right represent the label of each dynamic community). (B) Wordclouds of the most popular keywords, bigrams, hashtags, tweets and URLs acquired from community6, timeslot 3. (C) The corresponding graphical illustration of community6, timeslot 3 under study. 

<!-- teks mentah halaman 23: sebagian isi halaman ini tidak tertangkap parser -->
[teks rusak dari gambar/tabel dibuang]
 R 0-(CF-R  -<BGNR0-(CF-R PR MC(,1@G2<-FR  ,1-)-,D(R     )-?-,1*G*J<)-R  -<BGNR  *8I)R?-LR
 R *@<  07( R     C)(G*0R 1*N<1R  JC/-?GR<--G1?/R
 R *J<)-C*01*5-? QR <(<(*J<)-C)     G0--<BHN0-(CF-R R K1-L-CFR  *(7:RJC/-?HR
 R GJ<)9D*@<R  J?*0R   F0-C7@*571K-FR    LLLG0-/J(E,1(R QR 01,,7-F?.4,,7-F  0J))NR  <--G3?/R
 R  F0-C1(CHOR  R 1?G-D?(G1@?(7R R ?*@<R 0@*5-O<@<'R R  R LLL,1/1G(7FBNR
[teks rusak dari gambar/tabel dibuang]
 QR  $"R;"!R  %"R$ !R _@8p Mp 1g8Y1>8p D^p Gd^_p `@8p eIp _gp 1d6C8P58p C_p 6U8^P_p CP5Ke686p p hhh2255UpeIWYU>Z1MM8^Wp6M652981_eY8^CP_8Y15aDg8 CWK1k8ZpUZpY85UZ6CP>^ph@D5BphCJLp28p5UP^UKC61_86pCQp:ep p p _Y1CK8Yp     R
[teks rusak dari gambar/tabel dibuang]

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0024-00.png]

**Figure 7 Color heatmap displaying the evolution of the top 20 dynamic communities of the 2012 US election dataset.** Each evolution series contains a characterization of the community based on the contained URLs. The background color varies between shades of blue and is an indication of the logged size of the specific community. The population increases as the shade darkens. 

- the ten most influential users from each community which could provide the potential 

- journalist/analyst with new users who are worth following 

The color heatmap in the figure represents community size but can be adjusted to also give a comparative measure of centrality or density. By using this DyCCo containing framework, the user is provided with a more meaningful view of the most important communities as well as an insight to the evolving reaction of the public with respect to various events. The respective color heatmaps for the US election and the Greek election datasets are presented in Figs. 7–9. 

### **Evaluation** 

While executing preliminary experiments it was concluded that the framework can undoubtedly provide the user with some useful information whether the query regarded politics, television series, specific events or even specific people/celebrities. Unfortunately, there is no known method to which we can compare the performance of our framework. 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0025-00.png]

**Figure 8 Color heatmap displaying the evolution of the top 20 dynamic communities of the January, 2015 Greek election dataset.** Each evolution series contains a characterization of the community based on the contained URLs. The background color varies between shades of blue and is an indication of the logged size of the specific community. The population increases as the shade darkens. 

Due to this predicament, we took the opportunity to introduce a content-based evaluation scheme through which we may compare the effectiveness of the proposed framework to the size-grounded ranking baseline method used in _Lu & Brelsford (2014)_ . 

Since it is immensely difficult to evaluate community importance based on the tweets themselves, we employed Amazon’s Alexa service and the contained URLs of each static community to extract the category to which it belonged. Alexa requires a domain as input and returns a string of categories in a variety of languages to which it belongs. In order to avoid duplicates, categories in a language other than English were translated automatically using Google’s translating service. Unfortunately, most of the domains, even popular ones, either returned a vary vague category (e.g., internet) or none at all. Hence, manual domain categorization was also necessary in order to include the most popular of domains. Specifically, the URLs we categorized using the following labels: television, video, photo, news, social networking, blog, conspiracy, personal sites, politics, shop, arts and spam. The dynamic communities of the three Twitter datasets combined contained 78,499 URLs which were reduced to 8,761 unique domains. A mere 2,987 of these domains were categorized either by Alexa or manually, but the overall sample of categorized URLs was 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0026-00.png]

**Figure 9 Color heatmap displaying the evolution of the top 20 dynamic communities of the September, 2015 Greek election dataset.** Each evolution series contains a characterization of the community based on the contained URLs. The background color varies between shades of blue and is an indication of the logged size of the specific community. The population increases as the shade darkens. 

significant enough to be used in the categorization process. The result of the most popular category for each community is shown in the color heatmaps displayed in Figs. 6A and 7–9 for each dataset. Besides the labeling, the heatmap also provides information regarding the size of the community. The darker the colors get, the larger the community. By combining the two, the user is provided with a relatively good idea of where to begin his/er search. 

The premise on which the evaluation is based is that the content of the top 10–20 dynamic communities’ content should match the category of the query similarly to a search engine, since most users will not go past these many results. For example, if the queried event concerns an election, the content of the top communities should match that of news, politics, conspiracies, etc. On the other hand, if it concerns a television series, it should contain videos, television and other opinion references (social networks), art (photos), shops where the series is available, etc. The content comparison as represented by the sum of all categories (where available) in the dynamic communities between the proposed and the baseline ranking methods is shown in Fig. 10. The TISCI method seems to either surpass or tie the baseline method in the categories of interest. The single centrality 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0027-00.png]

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0027-01.png]

<!-- Start of picture text -->
(a) (b)<br>(c)<br><!-- End of picture text -->

**Figure 10 Content comparison between the proposed and the baseline ranking methods.** Results for the (A) 2014 Sherlock series, (B) 2012 US election and (C) January 2015 Greek election datasets. 

ranking method is used here as an indication to the fact that the proposed method performs well as a whole even when independent features do not. 

The secondary evaluation scheme explores the diversity fluctuation. Greater diversity implies more infomation and therefore more useful results. Employing the entropy feature described in the community ranking section but substituting bigrams for single words in order to increase the sense of diversity, we compute the mean bigram entropy for all timeslots in the top 20 communities and compare the result of the proposed method to that of the baseline. Figures 11–13 show the comparison between the two methods for all three datasets in which the proposed method seems to retrieve more diverse communities in most timeslots. Table 8 presents the total bigram entropy for all the timeslots for each dataset. With the exception of the Greek election dataset in which the difference is quite small, the proposed method performs definitely better compared to the baseline. 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0028-00.png]

**Figure 11 Mean bigram entropy.** Comparison between the proposed and the _Lu & Brelsford (2014)_ (size) ranking methods for the Sherlock dataset. 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0028-02.png]

**Figure 12 Mean bigram entropy.** Comparison between the proposed and the _Lu & Brelsford (2014)_ (size) ranking methods for the US election dataset. 

[Gambar: paper/images/Exploring_Twitter_communication_dynamics_with_evolvin_17f5ab/hal-0029-00.png]

**Figure 13 Mean bigram entropy.** Comparison between the proposed and the _Lu & Brelsford (2014)_ (size) ranking methods for the Greek election dataset (January 2016). 

**Table 8 Total bigram entropy resulting from the proposed and baseline methods for all three datasets.** 

||**Sherlock**|**US election**|**Greek election**|
|---|---|---|---|
|TISCI|33.63|18.23|26.98|
|Lu and Brelsford|29.87|14.62|26.23|

## **CONCLUSIONS** 

The paper presented a framework for the extraction of useful information from OSN interactions. The basis of the framework is the study of the temporal structure and the monitoring of the evolution that the OSN communities undergo over time. The contribution of the proposed method lies in the ranking of the detected dynamic communities in respect to structural, evolutionary and importance features. By ranking the communities, the corresponding metadata containers (DyCCos) are also ranked, thus providing the user with popular URLs, tweets and wordclouds of keywords and bigrams. The experimental analysis was based on three evolutionary networks extracted from user interactions in Twitter. When applied on these networks, the framework uncovered a large number of dynamic communities with a variety of evolutionary characteristics. Unfortunately, it also uncovered a lack in a groundtruth evaluation scheme. In order to fill this need, we proposed a content-based evaluation process which hopefully will motivate more research into this direction. The conducted experiments highlighted the potential of the proposed framework for discovering persistent, interesting users, newsworthy pieces of information and real-world incidents around topics of interest as well as a means to 

follow a story over consecutive, or even non-consecutive, time-lapses. They also revealed the complexity of the analysis and evaluation processes due to the large scale of data to be analyzed and the absence of real ground truth data which the area of dynamic community detection and ranking clearly lacks. Future work will involve fitting the framework with a community detection method that allows overlapping, the implementation of a better means of presentation than wordclouds and heatmaps, the discovery of a non-heuristic way of selecting the sampling time and the employing of local sensitivity hashing to further speed up the evolution detection procedure. 

## **<mark>ADDITIONAL INFORMATION AND DECLARATIONS</mark>** 

### **Funding** 

All the funding received during this study was provided by the STEP H2020 project, funded by the European Commission (under grant agreement 649493), the REVEAL FP7 project, funded by the European Commission (under contract number FP7-610928), and the SocialSensor FP7 project funded by the EC under contract number 287975. The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript. 

### **Grant Disclosures** 

The following grant information was disclosed by the authors: European Commission: 649493, FP7-610928. 

### **Competing Interests** 

The authors declare there are no competing interests. 

### **Author Contributions** 

- Konstantinos Konstantinidis conceived and designed the experiments, performed the experiments, analyzed the data, contributed reagents/materials/analysis tools, wrote the paper, prepared figures and/or tables, performed the computation work, reviewed drafts of the paper. 

- Symeon Papadopoulos conceived and designed the experiments, wrote the paper, reviewed drafts of the paper. 

- Yiannis Kompatsiaris reviewed drafts of the paper. 

### **Data Availability** 

The following information was supplied regarding data availability: 

Github: https://github.com/dinos66/peerJdynamicCommunityRanking.
