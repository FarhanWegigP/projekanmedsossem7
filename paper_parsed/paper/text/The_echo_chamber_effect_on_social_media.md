---
sumber: paper\The echo chamber effect on social media.pdf
doi: 10.1073/pnas.2023301118
---

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0001-02.png]

# **The echo chamber effect on social media** 

## **Matteo Cinelli**<sup>**a**</sup> **, Gianmarco De Francisci Morales**<sup>**b**</sup> **, Alessandro Galeazzi**<sup>**c**</sup> **, Walter Quattrociocchi**<sup>**d,1**</sup> **, and Michele Starnini**<sup>**b**</sup> 

aDepartment of Environmental Sciences, Informatics and Statistics, Ca’Foscari Univerity of Venice, 30172 Venice, Italy; bInstitute for Scientific Interchange (ISI) Foundation, 10126 Torino, Italy;<sup>c</sup> Department of Information Engineering, University of Brescia, 25123 Brescia, Italy; and<sup>d</sup> Department of Computer Science, Sapienza University of Rome, 00185 Rome, Italy 

Edited by Arild Underdal, University of Oslo, Oslo, Norway, and approved January 14, 2021 (received for review November 15, 2020) 

**Social media may limit the exposure to diverse perspectives and favor the formation of groups of like-minded users framing and reinforcing a shared narrative, that is, echo chambers. However, theinteractionparadigmsamongusersandfeedalgorithmsgreatly vary across social media platforms. This paper explores the key differences between the main social media platforms and how they are likely to influence information spreading and echo chambers’ formation. We perform a comparative analysis of more than 100 million pieces of content concerning several controversial topics (e.g., gun control, vaccination, abortion) from Gab, Facebook, Reddit, and Twitter. We quantify echo chambers over social media by two main ingredients: 1) homophily in the interaction networks and 2) bias in the information diffusion toward like-minded peers. Our results show that the aggregation of users in homophilic clusters dominate online interactions on Facebook and Twitter. We conclude the paper by directly comparing news consumption on Facebook and Reddit, finding higher segregation on Facebook.** 

information spreading _|_ echo chambers _|_ social media _|_ polarization 

**S** ocialwe accessmediainformationradically changedand formtheourmechanismopinions (1–5).by whichWe need to understand how people seek or avoid information and how those decisions affect their behavior (6), especially when the news cycle—dominated by the disintermediated diffusion of information—alters the way information is consumed and reported on. A recent study (7) limited to Twitter claimed that fake news travels faster than real news. However, a multitude of factors affects information spreading on social media platforms. Online polarization, for instance, may foster misinformation spreading (1, 8). Our attention span remains limited (9, 10), and feed algorithms might limit our selection process by suggesting contents similar to the ones we are usually exposed to (11–13). Furthermore, users show a tendency to favor information adhering to their beliefs and join groups formed around a shared narrative, that is, echo chambers (1, 14–18). We can broadly define echo chambers as environments in which the opinion, political leaning, or belief of users about a topic gets reinforced due to repeated interactions with peers or sources having similar tendencies and attitudes. Selective exposure (19) and confirmation bias (20) (i.e., the tendency to seek information adhering to preexisting opinions) may explain the emergence of echo chambers on social media (1, 17, 21, 22). 

According to group polarization theory (23), an echo chamber can act as a mechanism to reinforce an existing opinion within a group and, as a result, move the entire group toward more extreme positions. Echo chambers have been shown to exist in various forms of online media such as blogs (24), forums (25), and social media sites (26–28). Some studies point out echo chambers as an emerging effect of human tendencies, such as selective exposure, contagion, and group polarization (13, 23, 29–31). However, recently, the effects and the very existence of echo chambers have been questioned (2, 27, 32). This issue is also fueled by the scarcity of comparative studies on social media, especially concerning news consumption (33). In this context, the debate around echo chambers is fundamental to understanding social media’s influence on information consump- 

tion and public opinion formation. In this paper, we explore the key differences between social media platforms and how they are likely to influence the formation of echo chambers or not. As recently shown in the case of selective exposure to news outlets, studies considering multiple platforms can offer a fresh view on long-debated problems (34). Different platforms offer different interaction paradigms to users, ranging from retweets and mentions on Twitter to likes and comments in groups on Facebook, thus triggering very different social dynamics (35). We introduce an operational definition of echo chambers to provide a common methodological ground to explore how different platforms influence their formation. In particular, we operationalize the two common elements that characterize echo chambers into observables that can be quantified and empirically measured, namely, 1) the inference of the user’s leaning for a specific topic (e.g., politics, vaccines) and 2) the structure of their social interactions on the platform. Then, we use these elements to assess echo chambers’ presence by looking at two different aspects: 1) homophily in interactions concerning a specific topic and 2) bias in information diffusion from like-minded sources. We focus our analysis on multiple platforms: Facebook, Twitter, Reddit, and Gab. These platforms present similar features and functionalities (e.g., they all allow social feedback actions such as likes or upvotes) and design (e.g., Gab is similar to Twitter) but also distinctive features (e.g., Reddit is structured in communities of interest called subreddits). Reddit is one of the most visited websites worldwide (https://www.alexa.com/siteinfo/reddit.com) and is organized as a forum to collect discussions on a wide range of topics, from politics to emotional support. Gab claims to be a social platform 

## **~~Signif~~ i** **~~cance~~** 

**We explore the key differences between the main social media platforms and how they are likely to influence information spreading and the formation of echo chambers. To assess the different dynamics, we perform a comparative analysis on more than 100 million pieces of content concerning controversial topics (e.g., gun control, vaccination, abortion) from Gab, Facebook, Reddit, and Twitter. The analysis focuses on two main dimensions: 1) homophily in the interaction networks and 2) bias in the information diffusion toward like-minded peers. Our results show that the aggregation in homophilic clusters of users dominates online dynamics. However, a direct comparison of news consumption on Facebook and Reddit shows higher segregation on Facebook.** 

Author contributions: M.C., G.D.F.M., A.G., W.Q., and M.S. designed research, performed research, contributed new reagents/analytic tools, analyzed data, and wrote the paper.y The authors declare no competing interest.y 

This article is a PNAS Direct Submission.y 

This open access article is distributed under Creative Commons Attribution License 4.0 (CC BY).y 

> 1 To whom correspondence may be addressed. Email: walter.quattrociocchi@uniroma1.it.y 

This article contains supporting information online at https://www.pnas.org/lookup/suppl/ doi:10.1073/pnas.2023301118/-/DCSupplemental.y 

Published February 23, 2021. 

aimed at protecting freedom of speech. However, low moderation and regulation on content has resulted in widespread hate speech. For these reasons, it has been repeatedly suspended by its service provider, and its mobile app has been banned from both App and Play stores (36). Overall, we account for the interactions of more than 1 million active users on the four platforms, for a total of more than 100 million unique pieces of content, including posts and social interactions. Our analysis shows that platforms organized around social networks and news feed algorithms, such as Facebook and Twitter, favor the emergence of echo chambers. 

We conclude the paper by directly comparing news consumption on Facebook and Reddit, finding higher segregation on Facebook than on Reddit. 

## **Characterizing Echo Chambers in Social Media** 

**Operational Definitions.** To explore the key differences between social media platforms and how they influence echo chambers’ formation, we need to operationalize a definition for them. First, we need to identify the attitude of users at a microlevel. On online social media, the individual leaning of a user _i_ toward a specific topic, _xi_ , can be inferred in different ways, via the content produced or the endorsement network among users (37). Concerning content, we can define the leaning as the attitude expressed by a piece of content toward a specific topic. This leaning can be explicit (e.g., arguments supporting a narrative) or implicit (e.g., framing and agenda setting). Let us consider a user _i_ producing a number _ai_ of contents, _Ci_ = _{c_ 1, _c_ 2, _. . ._ , _cai }_ , where _ai_ is the activity of user _i_ , and each content leaning is assigned a numeric value. Then the individual leaning of user _i_ can be defined as the average of the leanings of produced contents, 

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0002-05.png]

<!-- Start of picture text -->
� aj =1 i cj<br>xi ≡ . [1]<br>ai<br><!-- End of picture text -->

Once individual leanings have been inferred, polarization can be defined as a state of the system such that the distribution of leanings, _P_ ( _x_ ), is concentrated in one or more clusters. A possible example is the case of a single cluster, distinguishable by a single, extreme peak in _P_ ( _x_ ). Another example is the typical case of topics characterized by positive versus negative stances, in which a bimodal distribution can describe polarization. For instance, if opinions are assumed to be embedded in a onedimensional space (38), _x ∈_ [ _−_ 1, +1] without loss of generality, as usual for controversial topics, then polarization is characterized by two well-separated peaks in _P_ ( _x_ ), for positive and negative opinions. In contrast, neutral ones are absent or underrepresented in the population. Note that polarization can happen independently from the structure or the very presence of social interactions. Homophily in social interactions can be quantified by representing interactions as a social network and then analyzing its structure concerning the opinions of the users (18, 39, 40). Social networks can be reconstructed in different ways from online social media, where links represent social relationships or interactions. Since we are interested in capturing the possible exchange of opinions between users, we assume links as the substrate over which information may flow. For instance, if user _i_ follows user _j_ on Twitter, user _i_ can see tweets produced by user _j_ , and there is a flow of information from node _j_ to node _i_ in the network. When the reconstructed network is directed, we assume the link direction points to potential influencers (opposite of information flow). Actions such as mentions or retweets may convey similar flows. In some cases, direct relations between users are not available in the data, so one needs to assume some proxy for social connections, for example, a link between two users if they comment on the same post on Facebook. Crucially, the two elements characterizing the presence of echo chambers, 

polarization and homophilic interactions, should be quantified independently. 

**Implementation on Social Media.** This section explains how we implement the operational definitions defined above on different social media. For each medium, we detail 1) how we quantify users’ leaning, and 2) how we reconstruct how the information spread. 

**_Twitter._** We consider the set of tweets posted by user _i_ that contain links to news outlets of known political leaning. Each news outlet is associated with a political leaning score ranging from extreme left to extreme right following the _Materials and Methods_ classification. We infer the individual leaning of a user, _i_ , _xi ∈_ [ _−_ 1, +1], by averaging the news organizations’ scores linked by user _i_ according to Eq. **1** . We analyze three different datasets collected on Twitter related to controversial topics: gun control, Obamacare, and abortion. For each dataset, the social interaction network is reconstructed using the following relation so that there is a direct link from node _i_ to node _j_ if user _i_ follows user _j_ (i.e., the source). Henceforth, we focus on the dataset about abortion, and others are shown in _SI Appendix_ . 

**_Facebook._** We quantify the individual leaning of users considering endorsements in the form of likes to posts. Posts are produced by pages that are labeled in a certain number of categories, and, to each category, we assign a numerical value (e.g., Anti-Vax [+1] or Pro-Vax [–1]). Each like to a post (only one like per post is allowed) represents an endorsement for that content, which is assumed to be aligned with the leaning associated with the page. Thus, the user’s leaning is defined as the average of the content leanings of the posts liked by the user, according to Eq. **1** . 

We analyze three different datasets collected on Facebook regarding a specific topic of discussion: vaccines, science versus conspiracy, and news. The interaction network is defined by considering comments. In such an interaction network, two users are connected if they cocommented on at least one post. Henceforth, we focus on the dataset about vaccines and news, and others are shown in _SI Appendix_ . 

**_Reddit._** The individual leaning of users is quantified similarly to Twitter by considering the links to news organizations in the content produced by the users, submissions, and comments. We build the interaction network considering comments and submissions. There exists a direct link from node _i_ to node _j_ if user _i_ comments on a submission or comment by user _j_ (we assume that _i_ reads the comment they are replying to, which is written by _j_ ). 

We analyze three datasets collected on different subreddits: the ~~d~~ onald, Politics, and News. In the following, we focus on the dataset collected on the Politics and the News subreddits, and others are shown in _SI Appendix_ . 

**_Gab._** The political leaning _xi_ of user _i_ is computed by considering the set of contents posted by user _i_ containing a link to news outlets of a known political leaning, similarly to Twitter and Reddit. To obtain the leaning _xi_ of user _i_ , we averaged the scores of each link posted by user _i_ according to Eq. **1** . The interaction network is reconstructed by exploiting the cocommenting relationships under posts in the same way as for Facebook. Given two users _i_ and _j_ , an undirected edge between _i_ and _j_ exists if and only if they comment under the same post. 

## **Comparative Analysis** 

In the following, we perform a comparative analysis of four different social media. We select one dataset for each social media: Abortion (Twitter), Vaccines (Facebook), Politics (Reddit), and Gab as a whole. Results for other datasets for the same medium are qualitatively similar, as shown in _SI Appendix_ . We first characterize echo chambers in the networks’ topology, and then look 

at their effects on information diffusion. Finally, we directly compare news consumption on Facebook and Reddit. 

**Polarization and Homophily in the Interaction Networks.** The network’s topology can reveal echo chambers, where users are surrounded by peers with similar leanings, and thus they get exposed, with a higher probability, to similar contents. In network terms, this translates into a node _i_ with a given leaning _xi_ more likely to be connected with nodes with a leaning close to _xi_ (18). This concept can be quantified by defining, for each user _i_ , the average leaning of their neighborhood, as _xi_<sup>_N≡_</sup> _ki_ <u>1</u><sup>_<u>→</u>_</sup> � _j_<sup>_Aij xj_,where</sup><sup>_Aij_istheadjacencymatrixoftheinterac-</sup> tion network, _Aij_ = 1 if there is a link from node _i_ to node _j_ , _Aij_ = 0 otherwise, and _ki_<sup>_→_</sup> =<sup>�</sup> _j_<sup>_Aij_istheout-degreeofnode</sup> _i_ . Fig. 1 shows the correlation between the leaning of a user _i_ and the leaning of their neighbors, _xi_<sup>_N_, for the four social media</sup> under consideration. The probability distributions _P_ ( _x_ ) (individual leaning) and _P_<sup>_N_</sup> ( _x_ ) (average leaning of neighbors) are plotted on the _x_ and _y_ axes, respectively. All plots are colorcoded contour maps, representing the number of users in the phase space ( _x_ , _x_<sup>_N_</sup> ): The brighter the area in the plan, the larger the density of users in that area. The topics of vaccines and abortion, on Facebook and Twitter, respectively, show a strong correlation between the leaning of a user and the average leaning of their nearest neighbors. Similar behavior is found for different topics from the same social media platform; see _SI Appendix_ . Conversely, Reddit and Gab show a different picture. The corresponding plots in Fig. 1 display a single bright area, indicating that users do not split into groups with opposite leaning but form 

a single community, biased to the left (Reddit) or the right (Gab). Similar results are found for different datasets on Reddit; see _SI Appendix_ . 

The presence of homophilic interactions can be confirmed by the community structure of the interaction networks. We detected communities by applying the Louvain algorithm (41), removing singleton communities with only one user. Then, we computed each community’s average leaning, determined as the average of individual leanings of its members. Fig. 2 shows the communities emerging for each social medium, arranged by increasing average leaning on the _x_ axis (color-coded from blue to red), while the _y_ axis reports the size of the community. On Facebook and Twitter, communities span the whole spectrum of possible leanings, but users with similar leanings form each community. Some communities are characterized by a robust average leaning, especially in the case of Facebook. These results are in accordance with the observation of homophilic interactions. Instead, communities on Reddit and Gab do not cover the whole spectrum, and all show similar average leaning. Furthermore, the almost total absence of communities with leaning very close to 0 confirms the polarized state of the systems. 

**Effects on Information Spreading.** Simple models of information spreading can gauge the presence of echo chambers: Users are expected to be more likely to exchange information with peers sharing a similar leaning (18, 42, 43). Classical epidemic models such as the susceptible–infected–recovered (SIR) model (44) have been used to study the diffusion of information, such as rumors or news (45–47). In the SIR model, each agent can 

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0003-07.png]

<!-- Start of picture text -->
A B<br> Twitter  Reddit<br>C D<br> Facebook  Gab<br><!-- End of picture text -->

**Fig. 1.** Joint distribution of the leaning of users _x_ and the average leaning of their neighborhood _x_<sup>_NN_</sup> for different datasets. ( _A_ ) Twitter, ( _B_ ) Reddit, ( _C_ ) Facebook, and ( _D_ ) Gab. Colors represent the density of users: The lighter the color, the larger the number of users. Marginal distribution _P_ ( _x_ ) and _P_<sup>_N_</sup> ( _x_ ) are plotted on the _x_ and _y_ axes, respectively. Facebook and Twitter present by homophilic clustering. 

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0004-01.png]

<!-- Start of picture text -->
A Pro B 10000 Extreme<br>Abortion Right<br>1000<br>Against Extreme<br>Abortion 1000 Left<br>100<br>100<br>10<br>10<br>1 1<br>1 2 3 4 5 0 5 10 15 20<br>Community ID Community ID<br> Twitter  Reddit<br>C 10 5 Anti Vaccines D 10000 Extreme<br>Right<br>Pro Vaccines Extreme<br>1000 Left<br>10 3<br>100<br>10<br>10 1<br>1<br>0 20 40 60 0 5 10 15 20<br>Community ID Community ID<br> Facebook  Gab<br>Community Size Community Size<br>Community Size Community Size<br><!-- End of picture text -->

**Fig. 2.** Size and average leaning of communities detected in different datasets. _A_ and _C_ show the full spectrum of leanings related to the topics of abortions and vaccines with regard to communities in _B_ and _D_ , where the political leaning is less sparse. 

be in any of three states: susceptible (unaware of the circulating information), infectious (aware and willing to spread it further), or recovered (knowledgeable but not ready to transmit it anymore). Susceptible (unaware) users may become infectious (aware) upon contact with infected neighbors, with a specific transmission probability _β_ . Infectious users can spontaneously become recovered with probability _ν_ . To measure the effects of the leaning of users on the diffusion of information, we run the SIR dynamics on the interaction networks, by starting the epidemic process with only one node _i_ infected, and stopping it when no more infectious nodes are left. 

The set of nodes in a recovered state at the end of the dynamics started with user _i_ as a seed of infection, that is, those that become aware of the information initially propagated by user _i_ , form the set of influence of user _i_ , _Ii_ (48). Thus, the set of influence of a user represents those individuals that can be reached by a piece of content sent by him/her, depending on the effective infection ratio _β/ν_ . One can compute the average leaning of the set of influence of user _i_ , _µi_ , as 

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0004-05.png]

<!-- Start of picture text -->
µi ≡|Ii | − 1 � xj . [2]<br>j ∈Ii<br><!-- End of picture text -->

The quantity _µi_ indicates how polarized the users are that can be reached by a message initially propagated by user _i_ (18). 

Fig. 3 shows the average leaning _⟨µ_ ( _x_ ) _⟩_ of the influence sets reached by users with leaning _x_ , for the different datasets under consideration. The recovery rate _ν_ is fixed at 0.2 for every dataset. In contrast, the ratio between the infection rate 

_β_ and average degree _⟨k ⟩_ depends on the specific dataset and is reported in the caption of each figure. 

Again, one can observe a clear distinction between Facebook and Twitter, on one side, and Reddit and Gab on the other side. For the topics of vaccines and abortion, on Facebook and Twitter, respectively, users with a given leaning are much more likely to be reached by information propagated by users with similar leaning, that is, _⟨µ_ ( _x_ ) _⟩≈ x_ . Similar behavior is found for different topics from the same social media platform; see _SI Appendix_ . Conversely, Reddit and Gab show a different behavior: The average leaning of the set of influence, _⟨µ_ ( _x_ ) _⟩_ , does not depend on the leaning _x_ . As expected, the average leaning in these media is not zero. Still, it assumes negative (positive) values in Reddit (Gab), indicating that the users of this platform are more likely to receive left (right)-leaning content. 

These results indicate that information diffusion is biased toward individuals who share a similar leaning in some social media, namely Twitter and Facebook. In contrast, in others— Reddit and Gab in our analysis—this effect is absent. Such a latter configuration may depend upon two factors: 1) Gab and Reddit are not bursting the echo chamber effects, or 2) we are observing the dynamic inside a single echo chamber. 

Our results are robust for different values of the effective infection ratio _β/ν_ ; see _SI Appendix_ . Furthermore, Fig. 3 shows that the spreading capacity, represented by the average size of the influence sets (color-coded in Fig. 3), depends on the leaning of the users. On Twitter, proabortion users are more likely to reach larger audiences. The same is true for antivax users on Facebook, left-leaning users on Reddit, and right-leaning users on Gab (in this dataset, left-leaning users are almost absent). 

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0005-03.png]

<!-- Start of picture text -->
A B<br>C D<br><!-- End of picture text -->

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0005-04.png]

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0005-05.png]

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0005-06.png]

**Fig. 3.** Average leaning _⟨µ_ ( _x_ ) _⟩_ of the influence sets reached by users with leaning _x_ , for different datasets under consideration. Size and color of each point represent the average size of the influence sets. The parameters of the SIR dynamics are set to ( _A_ ) _β_ = 0 _._ 10 _⟨k⟩_<sup>_−_1</sup> , ( _B_ ) _β_ = 0 _._ 01 _⟨k⟩_<sup>_−_1</sup> , ( _C_ ) _β_ = 0 _._ 05 _⟨k⟩_<sup>_−_1</sup> , and ( _D_ ) _β_ = 0 _._ 05 _⟨k⟩_<sup>_−_1</sup> , while _ν_ is fixed at 0.2 for all simulations. 

**News Consumption on Facebook and Reddit.** The striking differences observed across social media, in terms of homophily in the interaction networks and information diffusion, could be attributed to the different topics taken into account. For this reason, here we compare Facebook and Reddit on a common topic, news consumption. Facebook and Reddit are particularly apt to a cross-comparison since they share the definition of individual leaning (computed by using the classification provided by mediabiasfactcheck.org; see _Materials and Methods_ for further details) and the rationale in creating connections among users that is based on an interaction network. Fig. 4 shows a direct comparison of news consumption on Facebook and Reddit along the metrics used in the previous sections to quantify the presence of echo chambers: 1) the correlation between the leaning of a user _x_ and the average leaning of neighbors _x_<sup>_N_</sup> (Fig. 4, _Top_ ), 2) the average leaning of communities detected in the networks (Fig. 4, _Middle_ ), and 3) the average leaning _⟨µ_ ( _x_ ) _⟩_ of the influence sets reached by users with leaning _x_ , by running SIR dynamics (Fig. 4, _Bottom_ ). One can see that all three measures confirm the picture obtained for other datasets: On Facebook, we observe a clear separation among users depending on their leaning, while, on Reddit, users’ leanings are more homogeneous and show only one peak. In the latter social media, even users displaying a more extreme leaning (noticeable in the marginal histogram of Fig. 4 _B_ , _Top_ ) tend to interact with the majority. Moreover, on Facebook, the seed user’s leaning affects who the final recipients of the information are, therefore indicating the presence of echo chambers. On Reddit, this effect is absent. 

## **Conclusions** 

Social media platforms provide direct access to an unprecedented amount of content. Platforms originally designed for user entertainment changed the way information spread. Indeed, feed algorithms mediate and influence the content promotion accounting for users’ preferences and attitudes. Such a paradigm shift affected the construction of social perceptions and the framing of narratives; it may influence policy making, political communication, and the evolution of public debate, especially on polarizing topics. Indeed, users online tend to prefer information adhering to their worldviews, ignore dissenting information, and form polarized groups around shared narratives. Furthermore, when polarization is high, misinformation quickly proliferates. 

Some argued that the veracity of the information might be used as a determinant for information spreading patterns. However, selective exposure dominates content consumption on social media, and different platforms may trigger very different dynamics. In this paper, we explore the key differences between the leading social media platforms and how they are likely to influence the formation of echo chambers and information spreading. To assess the different dynamics, we perform a comparative analysis on more than 100 million pieces of content concerning controversial topics (e.g., gun control, vaccination, abortion) from Gab, Facebook, Reddit, and Twitter. The analysis focuses on two main dimensions: 1) homophily in the interaction networks and 2) bias in the information diffusion toward like-minded peers. Our results show that the aggregation in homophilic clusters of users dominates online dynamics. 

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0006-01.png]

<!-- Start of picture text -->
A<br><!-- End of picture text -->

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0006-02.png]

<!-- Start of picture text -->
B<br><!-- End of picture text -->

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0006-03.png]

[Gambar: paper/images/The_echo_chamber_effect_on_social_media/hal-0006-04.png]

**Fig. 4.** Direct comparison of news consumption on ( _A_ ) Facebook and ( _B_ ) Reddit. Joint distribution of the leaning of users _x_ and the average leaning of their nearest neighbor _x_<sup>_N_</sup> ( _Top_ ), size and average leaning of communities detected in the interaction networks ( _Middle_ ), and average leaning _⟨µ_ ( _x_ ) _⟩_ of the influence sets reached by users with leaning _x_ , by running SIR dynamics ( _Bottom_ ) with parameters _β_ = 0 _._ 05 _⟨k⟩_ for _A_ , _β_ = 0 _._ 006 _⟨k⟩_ for _B_ , and _ν_ = 0 _._ 2 for both. Facebook presents a highly segregated structure with regard to Reddit. 

However, a direct comparison of news consumption on Facebook and Reddit shows higher segregation on Facebook. Furthermore, we find significant differences across platforms in terms of homophilic patterns in the network structure and biases 

in the information diffusion toward like-minded users. A clearcut distinction emerges between social media having a feed algorithm tweakable by the users (e.g., Reddit) and social media that don’t provide such an option (e.g., Facebook and Twitter). 

**Table 1. Dataset details** 

|Media|Dataset|_T_0|_T_|_C_|_N_|_nc_|
|---|---|---|---|---|---|---|
|Twitter|Gun control|June 2016|14 d|19 million|3,963|0.93|
||Obamacare|June 2016|7 d|39 million|8,703|0.90|
||Abortion|June 2016|7 d|34 million|7,401|0.95|
|Facebook|Sci/Cons|January 2010|5 y|75,172|183,378|1.00|
||Vaccines|January 2010|7 y|94,776|221,758|1.00|
||News|January 2010|6 y|15,540|38,663|1.00|
|Reddit|Politics|January 2017|1 y|353,864|240,455|0.15|
||the<br>~~d~~onald|January 2017|1 y|1.234 million|138,617|0.16|
||News|January 2017|1 y|723,235|179,549|0.20|
|Gab|Gab|November 2017|1 y|13 million|165,162|0.13|

For each dataset, we report the starting date of collection _T_ 0, time span _T_ expressed in days (d) or years (y), number of unique contents _C_ , number of users _N_ , and coverage _nc_ (fraction of users with classified leaning). For Twitter, _T_ represents the window to sample active users, of which we retrieve all of the tweets related to the topic via the Application Programming Interface (API) (more information in _SI Appendix_ ). Sci/Cons, Scientific and Conspiracy content. 

Our work provides important insights into the understanding of social dynamics and information consumption on social media. The next envisioned step addresses the temporal dimension of echo chambers, to understand better how different social feedback mechanisms, specific to distinct platforms, can impact their formation. 

## **Materials and Methods** 

Here we provide details about the labeling of news outlets and the datasets considered. 

**Labeling of Media Sources.** The labeling of news outlets is based on the information reported by Media Bias/Fact Check (MBFC) (https:// mediabiasfactcheck.com), an independent fact-checking organization that rates news outlets on the basis of the reliability and of the political bias of the contents they produce and share. The labeling provided by MBFC, retrieved in June 2019, ranges from Extreme Left to Extreme Right for political bias. The total number of media outlets for which we have a political label is 2,190. A detailed description of the source labeling process and political bias distribution can be found in _SI Appendix_ . 

**Data Availability.** For what concerns Gab, all data are available on the Pushshift public repository (https://pushshift.io/what-is-pushshift-io/) at this link: https://files.pushshift.io/gab/. Reddit data are available on the Pushshift public repository at this link: https://search.pushshift.io/reddit/. For what concerns Facebook and Twitter, we provide data according to their Terms of Services on the corresponding author institutional page at this link: 

https://walterquattrociocchi.site.uniroma1.it/ricerca. For news outlet classification, we used data from MBFC (https://mediabiasfactcheck.com), an independent fact-checking organization. Anonymized data have been deposited in Open Science Framework (10.17605/OSF.IO/X92BR) (49). For further details about data, refer to the following section. 

**Empirical Datasets.** Table 1 reports summary statistics of the datasets under consideration. Due to the structural differences among platforms, each dataset has different features. For Twitter, we used tweets regarding three topics collected by Garimella et al. (16), namely Gun control, Obamacare, and abortion. Tweets linking to a news source with a known bias are classified based on MBFC. Facebook datasets were created by using Facebook Graph API and were previously explored in ref. 50 (Science and Conspiracy), (51) (Vaccines) and (11) (News). For the two datasets Science and Conspiracy and Vaccines, data were labeled in a binary way, respectively, provaccines/antivaccines and proscience/conspiracy, based on the page where they were posted. Posts in the dataset News were instead classified based on MBFC labeling. Reddit datasets have been obtained by downloading comments and submissions posted in the subreddit Politics, the ~~d~~ onald, and News and labeled according to the classification obtained from MBFC. The Gab dataset has been collected from https://files.pushshift.io/gab and contains posts, replies, and quotations. Posts were labeled according to MBFC classification. Further details can be found in _SI Appendix_ . 

**ACKNOWLEDGMENTS.** We thank Fabiana Zollo and Antonio Scala for precious insights for the development of this paper. We are grateful to Geronimo Stilton and the Hypnotoad for inspiring the data analysis and result interpretation. 

1. M. Del Vicario _et al._ , The spreading of misinformation online. _Proc. Natl. Acad. Sci. U.S.A._ **113** , 554–559 (2016). 

2. E. Dubois, G. Blank, The echo chamber is overstated: The moderating effect of political interest and diverse media. _Inf. Commun. Soc._ **21** , 729–745 (2018). 

3. L. Bode, Political news in the news feed: Learning politics from social media. _Mass Commun. Soc._ **19** , 24–48 (2016). 

4. N. Newman, R. Fletcher, A. Kalogeropoulos, R. Nielsen, “Reuters Institute Digital News Report 2019” (Rep. 2019, Reuters Institute for the Study of Journalism, 2019). 

5. S. Flaxman, S. Goel, J. M. Rao, Filter bubbles, echo chambers, and online news consumption. _Publ. Opin. Q._ **80** , 298–320 (2016). 

6. T. Sharot, C. R. Sunstein, How people decide what they want to know. _Nat. Hum. Behav._ **4** , 14–19 (2020). 

7. S. Vosoughi, D. Roy, S. Aral, The spread of true and false news online. _Science_ **359** , 1146–1151 (2018). 

8. M. D. Vicario, W. Quattrociocchi, A. Scala, F. Zollo, Polarization and fake news: Early warning of potential misinformation targets. _ACM Trans. Web_ **13** , 1–22 (2019). 

9. A. Baronchelli, The emergence of consensus: A primer. _R. Soc. Open Sci._ **5** , 172189 (2018). 

10. M. Cinelli _et al._ , Selective exposure shapes the Facebook news diet. _PloS One_ **15** , e0229129 (2020). 

11. A. L. Schmidt _et al._ , Anatomy of news consumption on Facebook. _Proc. Natl. Acad. Sci. U.S.A._ **114** , 3035–3039 (2017). 

12. M. Cinelli _et al._ , The COVID-19 social media infodemic. _Sci. Rep._ **10** , 16598 (2020). 

13. E. Bakshy, S. Messing, L. A. Adamic, Exposure to ideologically diverse news and opinion on Facebook. _Science_ **348** , 1130–1132 (2015). 

14. K. H. Jamieson, J. N. Cappella, _Echo Chamber: Rush Limbaugh and the Conservative Media Establishment_ (Oxford University Press, 2008). 

15. R. K. Garrett, Echo chambers online?: Politically motivated selective exposure among Internet news users. _J. Comput. Mediated Commun._ **14** , 265–285 (2009). 

16. K. Garimella, G. De Francisci Morales, A. Gionis, M. Mathioudakis, “Political discourse on social media: Echo chambers, gatekeepers, and the price of bipartisanship” in _Proceedings of the 2018 World Wide Web Conference, WWW ’18_ , P. A. Champin, F. Gandon, L. M´edini, Eds. (International World Wide Web Conferences Steering Committee, Geneva, Switzerland, 2018), pp. 913–922. 

17. K. Garimella, G. De Francisci Morales, A. Gionis, M. Mathioudakis, “The effect of collective attention on controversial debates on social media” in _WebSci ’17: 9th International ACM Web Science Conference_ (Association for Computing Machinery, New York, NY, 2017), pp. 43–52. 

18. W. Cota, S. C. Ferreira, R. Pastor-Satorras, M. Starnini, Quantifying echo chamber effects in information spreading over political communication networks. _EPJ Data Sci._ **8** , 35 (2019). 

19. J. T. Klapper, _The Effects of Mass Communication_ (Free Press, 1960). 

20. R. S. Nickerson, Confirmation bias: A ubiquitous phenomenon in many guises. _Rev. Gen. Psychol._ **2** , 175–220 (1998). 

21. M. Del Vicario _et al._ , Echo chambers: Emotional contagion and group polarization on Facebook. _Sci. Rep._ **6** , 37825 (2016). 

22. A. Bessi _et al._ , Science vs conspiracy: Collective narratives in the age of misinformation. _PloS One_ **10** , e0118093 (2015). 

23. C. R. Sunstein, The law of group polarization. _J. Polit. Philos._ **10** , 175–195 (2002). 

24. E. Gilbert, T. Bergstrom, K. Karahalios, “Blogs are echo chambers: Blogs are echo chambers” in _42nd Hawaii International Conference on System Sciences_ , (IEEE Computer Society, 2009), pp. 1–10. 

25. A. Edwards, (How) do participants in online discussion forums create ‘echo chambers’?: The inclusion and exclusion of dissenting voices in an online forum about climate change. _J. Argumentation Context_ **2** , 127–150 (2013). 

26. M. Gr ¨omping, ‘Echo chambers’: Partisan Facebook groups during the 2014 Thai election. _Asia Pac. Media Educat._ **24** , 39–59 (2014). 

27. P. Barber´a, J. T. Jost, J. Nagler, J. A. Tucker, R. Bonneau, Tweeting from left to right: Is online political communication more than an echo chamber? _Psychol. Sci._ **26** , 1531– 1542 (2015). 

28. W. Quattrociocchi, A. Scala, C. R. Sunstein, Echo chambers on Facebook. SSRN 

   - [Preprint] (2016). http://dx.doi.org/10.2139/ssrn.2795110 (Accessed 16 February 2021). 

29. I. Himelboim, S. McCreery, M. Smith, Birds of a feather tweet together: Integrating network and content analyses to examine cross-ideology exposure on Twitter. _J. Computer-Mediated Commun._ **18** , 154–174 (2013). 

30. D. Nikolov, D. F. Oliveira, A. Flammini, F. Menczer, Measuring online social bubbles. _PeerJ Comput. Sci._ **1** , e38 (2015). 

31. F. Baumann, P. Lorenz-Spreen, I. M. Sokolov, M. Starnini, Modeling echo chambers and polarization dynamics in social networks. _Phys. Rev. Lett._ **124** , 048301 (2020). 

32. A. Bruns, Echo chamber? What echo chamber? Reviewing the evidence. QUT ePrints [Preprint] (2017). https://eprints.qut.edu.au/113937/ (Accessed 16 February 2021). 

33. P. Barber´a, “Social media, echo chambers, and political polarization” in _Social Media and Democracy: The State of the Field, Prospects for Reform_ , N. Persily, J. Tucker, Eds. (SSRC Anxieties of Democracy, Cambridge University Press, Cambridge, UK, 2020), pp. 34–55. 

34. A. Gollwitzer _et al._ , Partisan differences in physical distancing are linked to health outcomes during the COVID-19 pandemic. _Nat. Hum. Behav._ **4** , 1186–1197 (2020). 

35. Y. Golovchenko, C. Buntain, G. Eady, M. A. Brown, J. A. Tucker, Cross-platform state propaganda: Russian trolls on Twitter and YouTube during the 2016 US presidential election. _Int. J. Press/Politics_ **25** , 357–389 (2020). 

36. S. Zannettou _et al._ , “What is gab: A bastion of free speech or an alt-right echo chamber” in _Companion Proceedings of the the Web Conference 2018_ (International World Wide Web Conferences Steering Committee, Geneva, Switzerland, 2018), pp. 1007–1014. 

37. K. Garimella, G. De Francisci Morales, A. Gionis, M. Mathioudakis, Quantifying controversy on social media. _TSC ACM Transactions Soc. Comput._ **1** , 3 (2018). 

38. M. H. DeGroot, Reaching a consensus. _J. Am. Stat. Assoc._ **69** , 118–121 (1974). 

39. G. Kossinets, D. J. Watts, Origins of homophily in an evolving social network. _Am. J. Sociol._ **115** , 405–450 (2009). 

40. A. Bessi _et al._ , Homophily and polarization in the age of misinformation. _Eur. Phys. J. Spec. Top._ **225** , 2047–2059 (2016). 

41. V. D. Blondel, J. L. Guillaume, R. Lambiotte, E. Lefebvre, Fast unfolding of communities in large networks. _J. Stat. Mech. Theor. Exp._ **2008** , P10008 (2008). 

42. K. Garimella, G. De Francisci Morales, A. Gionis, M. Mathioudakis, “Reducing controversy by connecting opposing views” in _WSDM ’17: 10th ACM International Conference on Web Search and Data Mining_ (Association for Computing Machinery, New York, NY, 2017), pp. 81–90. 

43. K. Garimella, G. De Francisci Morales, A. Gionis, M. Mathioudakis, “Quantifying controversy in social media” in _WSDM ’16: 9th ACM International Conference on Web Search and Data Mining_ (Association for Computing Machinery, New York, NY, 2016), pp. 33–42. 

44. R. M. Anderson, R. M. May, _Infectious Diseases in Humans_ (Oxford University Press, Oxford, United Kingdom, 1992). 

45. M. Jalili, M. Perc, Information cascades in complex networks. _J. Complex. Netw._ **5** , 665–693 (2017). 

46. L. Zhao, H. Cui, X. Qiu, X. Wang, J. Wang, Sir rumor spreading model in the new media age. _Phys. Stat. Mech. Appl._ **392** , 995–1003 (2013). 

47. C. Granell, S. G ´omez, A. Arenas, Dynamical interplay between awareness and epidemic spreading in multiplex networks. _Phys. Rev. Lett._ **111** , 128701 (2013). 

48. P. Holme, Network reachability of real-world contact sequences. _Phys. Rev. E_ **71** , 046119 (2005). 

49. M. Cinelli, G. De Francisci Morales, A. Galeazzi, W. Quattrociocchi, M. Starnini, The echo chamber effect on social media. Open Science Framework. https://osf.io/ x92br/?view ~~o~~ nly=cdcc87d30e404e01b6ae316db15e3375. Deposited 22 January 2021. 

50. A. Bessi _et al._ , Users polarization on Facebook and YouTube. _PloS One_ **11** , e0159641 (2016). 

51. A. L. Schmidt, F. Zollo, A. Scala, C. Betsch, W. Quattrociocchi, Polarization of the vaccination debate on Facebook. _Vaccine_ **36** , 3606–3612 (2018).
