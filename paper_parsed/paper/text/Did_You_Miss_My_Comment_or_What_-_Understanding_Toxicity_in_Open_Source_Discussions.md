---
sumber: paper\Did You Miss My Comment or What - Understanding Toxicity in Open Source Discussions.pdf
doi: 10.1145/3510003.3510111
---

# **_“Did You Miss My Comment or What?”_ Understanding Toxicity in Open Source Discussions** 

[Gambar: paper/images/Did_You_Miss_My_Comment_or_What_-_Understanding_Toxic_604efc/hal-0001-01.png]

Courtney Miller, Sophie Cohen, Daniel Klug, Bogdan Vasilescu, Christian Kästner Carnegie Mellon University Wesleyan University 

{courtneymiller, dklug, vasilescu}@cmu.edu 

## **ABSTRACT** 

Online toxicity is ubiquitous across the internet and its negative impact on the people and that online communities that it effects has been well documented. However, toxicity manifests differently on various platforms and toxicity in open source communities, while frequently discussed, is not well understood. We take a first stride at understanding the characteristics of open source toxicity to better inform future work on designing effective intervention and detection methods. To this end, we curate a sample of 100 toxic GitHub issue discussions combining multiple search and sampling strategies. We then qualitatively analyze the sample to gain an understanding of the characteristics of open-source toxicity. We find that the pervasive forms of toxicity in open source differ from those observed on other platforms like Reddit or Wikipedia. In our sample, some of the most prevalent forms of toxicity are entitled, demanding, and arrogant comments from project users as well as insults arising from technical disagreements. In addition, not all toxicity was written by people external to the projects; project members were also common authors of toxicity. We also discuss the implications of our findings. Among others we hope that our findings will be useful for future detection work. 

### **ACM Reference Format:** 

Courtney Miller, Sophie Cohen, Bogdan Vasilescu, Christian Kästner. 2022. _“Did You Miss My Comment or What?”_ Understanding Toxicity in Open Source Discussions. In _44th International Conference on Software Engineering (ICSE ’22), May 21–29, 2022, Pittsburgh, PA, USA._ ACM, New York, NY, USA, 13 pages. htt <mark>p</mark> s: <mark>//</mark> doi.or <mark>g/</mark> 10.1145 <mark>/</mark> 3510003.3510111 

[Gambar: paper/images/Did_You_Miss_My_Comment_or_What_-_Understanding_Toxic_604efc/hal-0001-08.png]

<!-- Start of picture text -->
Emily Kager @EmilyKager · Aug 19, 2021<br>working in open source is the working retail of software<br>Wardell Bagby<br>@wardellbagby<br> entitled people screaming at you to do stuff<br> being paid extremely little<br> large companies taking advantage of you.<br>You hit the damn nail RIGHT ON THE HEAD.<br><!-- End of picture text -->

## **1 INTRODUCTION** 

There are many discussions about working in open source like the tweet thread above, in blog posts, social media posts, and podcasts. At practitioner events maintainers of open source software, often 

Permission to make digital or hard copies of part or all of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. Copyrights for third-party components of this work must be honored. For all other uses, contact the owner/author(s). _ICSE ’22, May 21–29, 2022, Pittsburgh, PA, USA_ 

> © 2022 Copyright held by the owner/author(s). ACM ISBN 978-1-4503-9221-1/22/05. 

https://doi.org/10.1145/3510003.3510111 

volunteering their time, talk openly about how sometimes interactions with others in open source can be toxic, rude, mean, or unkind [e.g., 3, 24, 44, 54, 108]. Toxicity, defined here as “rude, disrespectful, or unreasonable language that is likely to make someone leave a discussion”<sup>1</sup> is a huge problem online [26]. Virtually all online platforms recognize the threat that toxicity, or the various types of behavior under its umbrella, poses on the health and safety of online communities. As a result, a number of prevention and mitigation policies and interventions have been proposed, including codes of conduct, moderation, counterspeech, shadow banning, or just-in-time guidance to authors. 

Expectedly, open source communities are not immune to toxicity. While the term “toxicity” as defined above has only recently started being used in the open-source literature [17, 79, 86], the presence of behaviors “likely to make someone leave” have long been documented by researchers and practitioners in this space. For example, the Linux Kernel Mailing List is notorious for having discussions with a tone that “tends to discourage people from joining the community” [24].<sup>2</sup> Generally, in open source the tone of project discussions is something newcomers pay attention to when deciding to join projects [76] and it can also act as a barrier to onboarding [93]. In an attempt to discourage abuse and harassment and to set acceptable behavior norms, many open source projects have adopted codes of conduct [55, 98]. 

Contributor disengagement, especially when precipitated, is of major concern in open source [46]. With many important open source <mark>p</mark> ro <mark>j</mark> ects bein <mark>g</mark> maintained b <mark>y</mark> one or two volunteers <mark>[</mark> 4 <mark>]</mark> , possible demotivation, burnout, and disengagement from the community can increase the risk of projects becoming abandoned or undermaintained. In turn, this can degrade software quality and security downstream. In the often lengthy software supply chains that those open source projects are part of. Toxicity is also a major threat to diversity and inclusion: prior work has found that it can especially impact members of certain identity groups, particularly women [66], who are already severely underrepresented [2, 112]. 

Automated detectors of toxicity in open-source discussions, based on machine learning and various text-based features of the discussion comments, are starting to emerge [79]. These detectors are paving the way for more effective prevention, mitigation, and further study of toxicity in the future. However, the design of such detectors tends to lack a fundamental understanding of the nature of the phenomenon and its unique characteristics in open source. We present some of the key characteristics of open source toxicity found during our qualitative analysis in Figure 1. We argue that 

> 1Originally proposed by Google’s project Jigsaw, this definition was used widely by Google in their toxicity detection research [25, 48, page 5] and by much subsequent research on machine-learning-based toxicity detection. The definition is also used by many online publishers and platforms, including The New York Times and Disqus. 

> 2https://lwn.net/Articles/559061/ 

[Gambar: paper/images/Did_You_Miss_My_Comment_or_What_-_Understanding_Toxic_604efc/hal-0002-02.png]

<!-- Start of picture text -->
Insulting<br>Arrogant<br>Nature<br>Open Source Toxicity Entitled<br>Trolling<br>Unprofessional<br>Errors<br>Technical Disagreement<br>Triggers<br>Politics/Ideology<br>Severe<br>Past Interactions<br>Active<br>Langua g e New Account<br>Project  Large  Author Repeat Issuer<br>Yes Experienced Dev<br>No Yes No Project Yes Project Member<br>At Code<br>Target<br>No At People<br>Other<br><!-- End of picture text -->

**Figure 1: Identified characteristics of open source toxicity** 

a more _fundamental understanding of when, how, and why toxicity occurs in open source_ is needed. First, researchers have repeatedly shown that classifiers of toxicity, sentiment, emotion, _etc._ rarely generalize well beyond the specific contexts in which they have been developed [68, 86], even within the same general software engineering domain, which denotes an incomplete understanding of the underlying phenomena. Second, prior research on toxicity on other platforms (see Section 2), on the one hand, and the few emerging results and many anecdotes on toxicity in open source, on the other hand, suggest that toxicity can manifest quite differently in open source discussions than it does elsewhere online. This makes it unclear which existing toxicity prevention and mitigation norms, practices, and interventions, if any, can be expected to succeed in open source. 

In this paper, we address this gap by providing a thorough qualitative exploration and catalog of toxicity in open source. First, we used a diverse sampling strategy followed by manual labeling to collect 100 toxic issues from open source projects hosted on GitHub. We study toxicity in issue threads since issues are one of the predominant places where developers can discuss the ideas, challenges, and goals of the development process. Issues are also a major channel for project maintainers to interact with their users, and the channel where many of the previous anecdotes of demanding, unreasonable, aggressive, or entitled interactions have originated. Second, we used qualitative analysis on these manually labeled toxic issues to discover common themes in the antecedents and characteristics of toxicity in open source. 

Our analysis reveals several notable ways in which toxicity presents itself differently in open source. Unlike some other platforms where the most frequent types of toxicity are hate speech or harassment, we find _entitlement, insults, and arrogance are among the most common types of toxicity in open source_ . We also learned that many of the ways projects address toxicity are closely connected to the GitHub interface itself and open source culture more broadly, such as locking issues as too heated or invoking a project’s code of conduct. This work highlights the unique nature of toxicity 

in open source and provides a comparison to toxicity on other platforms. We hope our findings can help support future work on the construction of effective detection and intervention tools for open source toxicity. 

## **2 STATE OF THE ART** 

Toxicity is often considered an umbrella term for various antisocial behaviors including trolling [42], flaming [53], hate speech [21, 35, 87], harassment [26, 97, 102], and cyberbullying [51]. There is a long history of studying various forms of toxicity (e.g., bullying) and possible interventions (e.g., school councilors, moderators) in social sciences [70, 90]. More recently, toxicity has received a lot of attention in the context of online platforms [92], especially on social media [103]. Research has firmly established how toxic interactions can cause harm, both for people directly involved as well as for observers. For example, studies of the impact of cyberbullying on adolescents’ mental health have found “a significant relationship between cybervictimization and depression” [50, 67, 104]. 

Within computer science, the focus has often been either (a) on automated detection, typically focused on specific forms of toxicity in text such as hate speech [10, 21, 110], microaggressions [9], or cyberbullying [5, 84, 111], or (b) on HCI research for platforms like Wikipedia [1, 75, 80], Facebook [96], and Twitter [44, 57]. 

In this work, we focus on understanding toxicity in a specific community: _Open source developers and their public discussions on GitHub._ As we will discuss, toxicity in open source may manifest differently than in other online communities. 

**Toxicity in Open Source.** Many open-source maintainers have reported experiencing frequent toxic interactions with the very people who benefit from their often voluntary labor including the experiences of being criticized, belittled, and insulted. For example, maintainers have shared anecdotes in blog posts [24, 45, 54], conference talks [83, 101], and podcasts [47], often explaining how they take steps to protect their communities or their own mental health, including quitting open source entirely in some cases. For example, in a widely shared 2017 blog post, maintainer Lawson describes 

**Table 1: Synopsis of toxicity of several popular online platforms.** 

|Platform|Common forms of toxicity|Harms of toxicity|Interventions against toxicity|
|---|---|---|---|
|Reddit|Inter-group conflict among subreddits, including coor-<br>dinated attacks on other communities [20,52]. A small<br>portion of subreddits is responsible for the vast majority<br>of inter-group conflict observed [52]. Different subcom-<br>munities face different amounts of trolling depending<br>on their category [29]. Additionally the most common<br>types of comments that elicit toxic reactions on Reddit<br>were (1) strong-toned, condescending; (2) sarcastic; (3)<br>digressive; and against common sense/values [109].|The recipients of inter-group toxicity tend to<br>participate less in said groups [52]. Addition-<br>ally a survey of 15,000+ users found that 50% of<br>respondents wouldn’t recommend Reddit to oth-<br>ers because of the “hateful or offensive content<br>and community” [82].|Subreddit moderators are considered a critical<br>first-line of defense against violations of com-<br>munity guidelines [49]. Reddit has also seen suc-<br>cess with an anti-harassment policy and ban-<br>ning toxic subreddits [81]. According to Chan-<br>drasekharan et al. [11]“more accounts than ex-<br>pected discontinued using the site; those that<br>stayed drastically decreased their hate speech<br>usage—by at least 80%.”|
|Wikipedia|Wikipedia _trolls_ repeatedly and intentionally cause<br>harm to both the community and encyclopedia [89];<br>they contribute unhelpful and nonconstructive remarks<br>and attack users. Trolls usually work alone and anony-<br>mously. Wikipedia_vandals_cause damage that is time-<br>intensive to address including deleting articles, using<br>inappropriate usernames, and adding incorrect/irrele-<br>vant/policy-violating text to articles [75].|The vandalism of Wikipedia can be harmful to<br>the broader community, causing misinformation<br>and_“hundreds of millions of damaged views”_[75].<br>Trolling is a major source of friction. Experienc-<br>ing harassment tends to decrease user participa-<br>tion in those communities [97].|Research has found that communities partic-<br>ipate in a collaborative vandal fighting pro-<br>cess [36]. Furthermore, many researchers have<br>developed techniques for automated detection<br>of Wikipedia vandalism [74]. The Wikipedia<br>Counter-Vandalism Unit describes counter-<br>vandalism studies in depth [105].|
|Twitter|Online harassment is considered endemic to Twit-<br>ter [39]; studies report hate speech, doxxing [58], cyber-<br>bullying, misogyny, racism, and Islamophobia as most<br>prevalent [16]. In addition, _firestorms_ are a common<br>occurrence on Twitter [53], where an account receives<br>a sudden and intense influx of negative attention [73].<br>Firestorms, mob mentality, “trial by Twitter” [59] are<br>employed as “mob vigilantism” [16].|Sterner and Felmlee [95] found _“cyber aggres-_<br>_sion on Twitter is extensive and often extremely_<br>_offensive, with the potential for serious, deleterious_<br>_consequences for its victims.”_ A study of bully-<br>ing detection on Twitter found that “bullies post<br>less, participate in fewer online communities,<br>and are less popular than normal users” [13].|Twitter deals with harassment through dele-<br>tion, suspension, and warning of harassing ac-<br>counts [58]. In addition, they rely on authorized<br>reporters and trusted flaggers who have_“special_<br>_privileges to identify and report inappropriate con-_<br>_tent on behalf of others”_ [58].|
|Stack Overflow|A study of norm violations on Stack Overflow found<br>that personal harassment, swearing, and other unwel-<br>coming comments were the most frequently observed<br>types of norm violations [14]. Community guidelines<br>also request to avoid greetings and ‘thank you’ in ques-<br>tions, and articles are often downvoted or deleted for<br>violating such community conventions [31]. Especially<br>female community members fear harsh criticism [33].|Representation of minority groups is low [33]<br>and first-time users are turned away by harsh<br>interactions [31]. A former Stack Overflow exec-<br>utive vice president admitted in a blog post that<br>_“too many people experience Stack Overflow as_<br>_a hostile or elitist place, especially newer coders,_<br>_women, people of color, and others in marginal-_<br>_ized groups”_ [41].|Stack Overflow uses two main tools to address<br>violations of their code of conduct; (1) respected<br>community members who act as moderators; (2)<br>bots that detect comments with toxic language,<br>sufficiently severe comments are reported to<br>the moderators [14]. Mentoring mechanisms for<br>new users have been explored to avoid behaviors<br>that might receive harsh responses [31].|
|GitHub|_Prior work:_ Cheriyan et al. [15] found offensive lan-<br>guage to be less prevalent on GitHub compared to other<br>platforms._Our results:_The most common types of toxi-<br>city we find are insulting, entitled, and arrogant com-<br>ments. A common trope is entitled and arrogant tool<br>users who are critical of the project and have unrea-<br>sonable expectations. Project members also write toxic<br>comments but typically in response to demands.|_Prior work:_Open-source contributors deciding<br>whether to work on a project consider the friend-<br>liness of project correspondence [76]. Some<br>newcomers disengage due to negative interac-<br>tions [94]. Some maintainers report stress and<br>burnout [79]._Our results:_Maintainers often in-<br>vest substantial time to respond to toxic com-<br>ments.|_Prior work:_GitHub provides moderation tools,<br>but no automation. Third-party bots for toxi-<br>city detection exist, but are rarely adopted.<sup>3</sup><br>_Our results:_ Responses are manual. The most<br>frequently used tools used in response to tox-<br>icity in our sample were_closing issues_,_locking_<br>_issues as too heated_, and_deleting issues_.|

how the complaints, questions, and requests for enhancement from users can feel like _“a constant stream of negativity”_ which can be _“mentally and emotionally exhausting”_ [54]. Another ex-open source community leader, when explaining why they quit, described how _“I had been told that I needed a ‘tough skin’ to work in the community, and I needed to ‘not take it personally’ when developers were abrasive during code review”_ [3]. Toxicity in open source is often written off as a naturally occurring if not necessary facet of open source culture. The aforementioned community leader describes how _“When I complained about the toxic environment, I was told it was ‘tradition’ to be blunt and rude in order to have a truly open dialogue.”_ 

The recent exodus from the Perl Foundation serves as a case study of the impacts of toxicity in open source [85]. Four highranking Perl community members stepped down due to communityrelated issues. One of them, when elected as community leader in April 2016, set the goal to make the mailing list _“a place on which we can have technical conversations without worrying about_ 

_abusive language or behavior”_ [107]; however, in April 2021, he stepped down explaining how the _“chain of continuous bullying and hostility I’ve been receiving”_ has caused him _“significant emotional distress”_ [108]. The Linux community is another example that is notorious for experiencing similar challenges with toxicity [24, 28]. 

To curb toxicity, many open source projects have adopted a _code of conduct_ , a document describing expected and unacceptable behavior [55, 98]. Some projects have also experimented with bots that aim to automatically detect toxicity to respond to suspected toxic text with a preconfigured message (e.g., _Safe-Space_<sup>4</sup> and _SentimentBot_ ,<sup>5</sup> typically using a general-purpose toxicity detector, such as Perspective [48]), though adoption is rare. 

Despite many anecdotes and plenty of discussions among practitioners, academic research on toxicity in open source is relatively sparse. One line of prior research touches on the negative 

> 4https://github.com/charliegerard/safe-space 

> 5https://github.com/behaviorbot/sentiment-bot 

effects of toxicity and impoliteness on existing and potential contributors and, by extension, project sustainability as a whole. Researchers have found evidence that impolite issue comments are associated with slower resolution times [23], that the unfriendliness of maintainers in issue and pull request comments is seen as a deterrent to newcomers [76, 94] and, more generally, that unhappiness and insufficient peer support increases the risk of disengagement [38, 62, 77]. Attracting and retaining contributors is a major challenge in open source [19], especially when it comes to underrepresented groups [7]. 

Another recent line of research focuses on the detection of toxicity in open source and related issues. Most closely related, we proposed a classifier to automatically detect toxicity on GitHub [79], though that classifier produces a high rate of false positives (as we will find in Sec. 3 and as Sarker et al. [86] noted as well). Recently, Cheriyan et al. [15] also proposed a learning-based detector of toxic language in online software communities, although they consider a narrower definition (only swearing and profanity). Egelman et al. [27] built a detector for the related concept of _pushback_ in code reviews in a corporate setting, with a similar motivation—to curb pushback before it “ _ultimately results in developers abandoning projects_ .” More broadly, researchers have also been exploring the role of emotions in software engineering [40, 63, 64, 71], including means to detect a range of emotions like anger or frustration [32, 34], though not for our notion of toxicity. 

However, even though multiple studies have focused on automated detection, their success has been mixed. Already previously researchers have hinted that toxicity in open source manifests differently than elsewhere online and that more domain adaptation for detection and interventions is needed. We go one step further and argue that what is missing primarily is _a deep understanding of the fundamental nature of toxicity in open source_ —what are its common forms, what scenarios it occurs in, who are its originators, and how these characteristics compare to other online platforms where toxicity occurs. Only given such understanding can we begin to design the most effective detection, prevention, and mitigation strategies. Yet some qualitative work is still missing. The only exception is the contemporary study by Ferreira et al. [28] of emails from the Linux Kernel Mailing List that were associated with rejected code changes. The authors found that “uncivil” comments frequently occur among these, most commonly in the form of “frustration, name calling, and impatience.” Our work adds to this emerging literature by expanding the scope beyond the Linux Kernel Mailing List, which is known as a contentious project, by looking more broadly at toxicity and issue discussions on GitHub. 

**Toxicity on Other Platforms.** Most past research on toxicity in online communities has been community-specific. While rarely made explicit, this seems to be either due to data availability or specific characteristics of toxicity on certain platforms. For example, Reddit has a phenomenon called _brigading_ in which users from one subcommunity on the site post antagonistically in another community in a coordinated fashion, overwhelming that community and its moderators [20, 52]. In addition, Reddit relies on community moderation by volunteers and offers _shadow banning_ as a key tool that allows moderators to hide a user’s content from a subcommunity without making this transparent to the user. It is not obvious that 

[Gambar: paper/images/Did_You_Miss_My_Comment_or_What_-_Understanding_Toxic_604efc/hal-0004-06.png]

<!-- Start of picture text -->
Potent i ally Tox i c Issues<br>Toxicity Detector  Manual  Conf i rmed<br>(Issues, Comments), Tox i c Issues/<br>Code of Conduct, Labeling Comments<br>Too Heated, Deleted<br>Sample<br>Curation<br>Tox i c i ty<br>Character i st i cs: Qualitative  Sample of<br>Nature, Target,  Analysis Tox i c Issues<br>Author, ...<br>+ Context<br><!-- End of picture text -->

**Figure 2: Flowchart of methodology for data collection and analysis process.** 

studies on toxicity and interventions in Reddit generalize to other online communities, which do not seem to face brigading (widely) and do not have shadow banning as a tool, including GitHub. 

To give an overview of the diversity of toxicity observed across platforms, resulting harms, and possible interventions attempted, we summarize representative studies of 4 popular online platforms in Table 1. It becomes clear that Reddit is not an outlier but that all platforms differ in substantial ways. We therefore argue that all interventions should be tailored to the specifics of a platform, and to that end, it becomes necessary to first understand characteristics of toxicity on a given platform—which we do for GitHub in this paper. 

## **3 RESEARCH DESIGN** 

To understand toxicity in open source, we curate a sample of existing toxic issues and qualitatively analyze them (cf. Fig. 2). 

**Considerations for Ethical Research Design.** Toxicity in open source is a challenging topic to study. While some developers openly speak about their experience with toxicity (and associated stress and burnout), those discussions tend to be generic, abstracting from concrete instances. In previous research, we tried contacting developers who publicly spoke about toxicity, asking for examples, but they largely preferred not to discuss concrete instances or had already deleted them. 

Toxic comments are usually unpleasant interactions, so we intentionally discarded research designs that relied on interviewing or surveying developers, especially those who had not already publicly discussed their experiences with toxicity, since it could bring back unpleasant memories and cause additional stress, in addition to the stress that the toxic interactions may have already caused in the first place. In line with the _Belmont Report_ ’s ethical principle of _Beneficence_ for human subject research [30], we considered potential risks to be too high for an initial study on toxicity. Instead, we decided to work entirely with public artifacts (existing issue discussions and public information about participants and projects) without contacting participants. 

Note that there are inherent tradeoffs in our decision (as in all research design): Working with public artifacts allows us to sample more deliberately and analyze toxic issues as project outsiders perceive them, but our results are necessarily based on external observations and interpretations. For example, while we can usually gather enough context to understand the trigger of toxicity and 

understand the roles of participants, we cannot judge the perceived harm caused by toxicity in most cases. 

**Curating a Sample of Toxic Issues.** We curated a dataset of toxic issues from which we sample for our subsequent qualitative analysis. Since toxicity is relatively rare (Raman et al. estimate 6 in 1000 issues to be toxic [79], likely an overestimate, see below), analyzing a random sample of GitHub issues to find sufficient toxic ones is not feasible. However, since we do not yet have a highly accurate and unbiased detector for all forms of toxicity, any search strategy we could use to identify toxic issues may bias the kind of issues we detect. This is a known limitation not only of our research, but of most similar research on detecting hate speech and related phenomena [78]. 

To ensure diversity of our sample (though not necessarily representativeness), we combine four different strategies to search in issue comments posted before June 2020. We then stratify a final sample for qualitative analysis the from results of these strategies. While each strategy is biased and noisy, each generally picks up on different signals and thus the combination provides a more diverse picture. The four strategies are: 

- _Language-based toxicity detector:_ We use our toxicity detector from prior work to classify (1) all 13.4 million issues and (2) all 14.5 million issue comments posted on GitHub from March to May 2020 [79], mined from GHTorrent [37]. Our classifier is based on two off-the-shelf machine learning models for toxicity and politeness developed in other domains, noticeably biased toward text with strong language. We consider only issues in English. 

- _Code of conduct:_ In the same issue comments, we perform a textual search for “code of conduct” which is often invoked when reacting to toxic comments. 

- _Locked issues:_ As in our previous work [79], we identify GitHub issues that have been locked as ‘too heated’ before June 2020. We use the GitHub API to identify such locked issues among the 200 most recent issues in the over 600,000 GitHub projects with five or more stars. 

• _Deleted issues:_ In addition, we recover many deleted issues— those issues recorded in GHTorrent but no longer available through the GitHub API for the same 600,000 projects. Since all strategies turned up many issues that were not toxic, we then performed manual labeling on a random subset of all candidate toxic issues. To facilitate this labeling, we built a simple internal tool that showed us one issue at a time and provided buttons to label comments. To assure the reliability of our labels, we asked multiple authors to independently label issues; inter-rater reliability as measured by Cohen’s unweighted kappa coefficient was 0.82 for 149 comments with two independent labels and Fleiss’ kappa coefficient was 0.72 for 43 comments with three independent labels—typically interpreted as substantial to near-perfect agreement [60]. Similar to prior observations on labeling pushback [27], this supports the assumption that external observers are very likely to agree on whether a given issue comment is toxic or not, justifying our strategy of manual labeling by researchers not involved in the original discussion. 

In Table 2, we report how many issues we labeled per strategy (some issues were detected by multiple strategies) and how many 

**Table 2: Issues detected and labeled with different strategies to build our sample, with the number of issues labeled as toxic and the false positive rate (FPR) of each strategy.** 

|Strategy|#detect.|#labeled|#toxic|FPR|
|---|---|---|---|---|
|Toxicity model (issue)|168,293|494|82|.83|
|Toxicity model (comment)|42,911|225|69|.69|
|Code of conduct|668|179|33|.82|
|Locked issue (too heated)|2,530|165|40|.76|
|Deleted issue|60,959|1,644|29|.98|

of those we labeled as toxic.<sup>6</sup> Note, that we distinguish between issues where the language-based classifier detects toxicity in the initial issue posting and those where it detects toxicity in subsequent comments. It shows that all strategies have high rates of false positives; we argue that much better detection strategies are needed before they can be deployed as mitigation strategies, and we hope that this research can help build improved future detectors. 

We assemble our final dataset of 100 toxic issues as a stratified sample from issues manually labeled as toxic. We pick 20 random issues from each group in Table 2, discarding duplicates (when an issue is identified by multiple strategies) and limiting the sample to at most two toxic issues per repository to maintain project diversity. **Qualitative Analysis of Sampled Issues.** To understand the important characteristics of open source toxicity, we qualitatively analyzed the 100 issues in our sample and their context, using _thematic analysis_ [8], following the trustworthiness criteria by Lincoln and Guba [56] as demonstrated by Nowell et al. [69]. As we describe next, this was an iterative and reflective process, constantly moving back and forth between stages of engagement with the data, coding, memoing, searching for themes, and refining, as recommended during qualitative analysis [18]. 

Overall, our analysis consisted of several phases. We started by immersing ourselves in the data, carefully reading issue threads to understand the problems discussed, the project context, and the relationship of the authors of toxic comments with those projects as well as their past public activities (including past issues) on GitHub. This typically took 15 to 30 minutes per issue, was conducted in groups of two or three researchers, and involved exploring, besides the issue threads themselves, also the project homepages and user profile pages of the discussants. As we were engaging with the data, we kept posing sensitizing questions regarding what we were observing (what, who, how, where, why, what for, etc.) and, guided by these, generated an initial set of codes to describe the toxic interactions through an otherwise inductive, data-driven process [43]. We also wrote down brief analytic memos [61] summarizing emergent patterns and the possible connections among the codes. 

After analyzing 35 issues this way, we paused to sort and collate the codes we had assigned so far into a coding manual with detailed definitions and examples. In the manual, we organized the codes into higher-level categories following the sensitizing questions above to cover the key characteristics identified up to this point—nature of toxicity, nature of the comment, language severity, triggers, authors, position in discussion, project size, and domain, 

> 6Based on these numbers, we roughly extrapolate that there are at least 400 toxic issues _each day_ on GitHub; or at least 1.3 toxic comments per 1000 comments. 

ICSE ’22, May 21–29, 2022, Pittsburgh, PA, USA 

resolution, and identifiable harms. We then revisited all 35 issues using focused coding [22] to make sure our codes were applied consistently. A single researcher then analyzed and coded the remaining 65 issues in the same way, involving other researchers for difficult and ambiguous cases, and extending the coding frame iteratively for new observations, when needed. 

For the interpretive categories,<sup>7</sup> in particular those related to the nature of the toxicity, we then searched for themes using _card sorting_ [88]. This involved printing each issue discussion and sorting and resorting them into different themes, discussing theme boundaries and subthemes, again in groups of two or three researchers. 

Finally, we systematically searched for relationships between the emerging themes across combinations of all nine categories of our coding frame, further exploring observations we had written down in our analytic memos, e.g., whether toxicity by experienced developers tends to use less severe language than toxicity by new accounts. We used exploratory data analysis and visualization to help with this process, like those in Figure 3. 

**Reporting and Data Sharing.** Throughout the following result sections, we refer to the issues using the identifiers I1—I100 and illustrate our findings with slightly sanitized quotes. Note that while we did not observe any examples of overt hate speech, examples contain insults, entitlement, and personal criticisms, sometimes with explicit wording. Even though all issue discussions were public, we intentionally do not include direct links to them (1) to protect the parties involved and (2) because some of them have since been deleted. We will share our replication package with links only upon request for research purposes. 

**Threats to Validity and Credibility.** Our research suffers from the usual threats to be expected for this kind of research design. Qualitative analysis allows us to engage in-depth with individual issue discussions in ways that are difficult to automate, but we cannot generalize beyond the sampled issues without further validation. As discussed above, this was unavoidable—it is not practically feasible to draw a random sample of toxic issues. However, our stratified sample is still large and diverse enough to uncover what we expect are common forms of toxicity across GitHub in general. Importantly, each strategy we use to identify potentially toxic issues has unavoidable biases that overlap with criteria we subsequently analyze; however different strategies have different biases. For example, we detect deleted and locked issues only in the 600,000 most-starred projects, hence not finding issues in the smallest projects, whereas detection based on linguistics and code of conduct analyze _all_ comments within a 3-month window; the former are not biased toward specific words as the latter are. All this supports diversity in our sample, but prevents statistical generalization. 

Regarding construct validity, we used the same definition of toxicity that was used by recent related work including research papers on toxicity and toxicity detecting APIs, and we assured interrater reliability during labeling. However, toxicity is a complex topic and different people may perceive different text as toxic, possibly based on context that is not shared with everybody. As explained, we intentionally did not ask the original authors or recipients for confirmation. As with all qualitative research, our analysis relies on some judgment. 

7Some categories are not interpretive, e.g., position in discussion and author affiliation. 

[Gambar: paper/images/Did_You_Miss_My_Comment_or_What_-_Understanding_Toxic_604efc/hal-0006-08.png]

<!-- Start of picture text -->
Miller et al.<br><!-- End of picture text -->

[Gambar: paper/images/Did_You_Miss_My_Comment_or_What_-_Understanding_Toxic_604efc/hal-0006-09.png]

<!-- Start of picture text -->
Insulting<br>Entitled<br>Arrogant Target of Toxicity<br>Trolling Severe At Code<br>Unprofessional NoYes At PeopleOther<br>Other<br>0 20 40 0 20 40<br>Frequency Frequency<br>Nature of Toxicity<br><!-- End of picture text -->

[Gambar: paper/images/Did_You_Miss_My_Comment_or_What_-_Understanding_Toxic_604efc/hal-0006-10.png]

<!-- Start of picture text -->
Entitled 5 12 28 Insulting<br>2 46  9 Arrogant<br><!-- End of picture text -->

**Figure 3: Comparing the nature of toxicity to the severity of the language (left) and the target of the toxicity (right), and analyzing the overlap between insulting, entitled and arrogant comments (bottom).** 

## **4 TOXICITY OBSERVED ON GITHUB** 

During our analysis, we observed a range of forms of toxicity on GitHub. We start with a discussion of the nature, severity, and target of toxicity, as these are some distinctive characteristics compared to other platforms (cf. Sec. 2). We refer to different kinds of toxicity (e.g., trolling vs. doxxing) as the **nature** of toxicity. We observed many insults, some trolling, entitlement, and arrogance, and several comments that were not overtly toxic but were certainly unprofessional. Issue discussions do not always fit neatly into a single category; for 38 issues we assign multiple. For example, a comment may be entitled and insulting at the same time. Overlap is particularly common among insulting, entitled, and arrogant comments, as shown in Figure 3 (bottom). While toxic comments are sometimes followed by other toxic comments (see Sec. 8), here we consider only the first toxic comment in an issue discussion. We consider language to be **severe** if it contains expletives (e.g., cursing, swearing), which was the case for about half of our sample. Finally, we consider whether toxic comments were addressed at people or the project in general as the **target** of toxicity, with half of our sample containing toxicity targeted at specific people. 

**Insulting.** Over half of our sample contained insults (55 cases), i.e., disrespectful or scornful expressions, often using curse words or intentionally offensive language. Toxic insulting comments tend to be targeted at people rather than at the code itself (Fig. 3; 37 of 55 insults in our sample). A frequent example of this category is a user lashing out at the project members in frustration about a problem with the code itself or friction during the debugging process. For example, a user of a GUI crypto wallet with a built-in crypto miner noticed the presence of the miner and interpreted it as malware (a misunderstanding, the presence, deactivated by default, was mentioned as an intentional feature in the readme). The user threw explicit curse words at the maintainers of the project and accused them of being _“criminal crooks”_ for trying to _“infect other computers with malware”_ (I12). 

The insults are often written in an aggressive or emotionally charged manner or are accompanied by criticisms of the project itself. For example, a project member was unhappy with the colors of a project, reporting _“colors are horrible for […], just look at this s**t”_ (I23). Even after a contributor provided a link to the documentation, the user remained unsatisfied and unapologetic. 

While there are strong insults with explicit curse words, fewer use severe language than do not (Fig. 3; 24 of 55 insults). 

**Entitled.** Entitled comments are a frequent source of toxicity in our sample (25 issues in our sample), a form of toxicity not previously observed as a common problem on other platforms. Entitled comments make demands of people or projects as if the author had an expectation due to a contractual relationship or payment. Examples include complaining that software does not meet the author’s quality standards, features are not added quickly enough, insisting their requests are given priority, or demanding bugs be resolved quickly. It often contains severe language (Fig. 3), and this form of entitlement is often perceived (and called out) as toxic by maintainers. 

In multiple cases, the user was dissatisfied with some aspect of the initial response to their issue, and continued the discussion or raised demands when the maintainers considered it settled. For example, a user complained about the language used in the documentation, several contributors had a discussion, made changes, and closed the issue, upon which the original user, still unhappy, opened a new issue saying _“I file an issue, maintainers close, reopen, again close - whilst ignoring the essence of the issue”_ (I43). Similarly, a user, upon being told that their suggestion was based on a misunderstanding of the project, began aggressively criticizing the contributor for how they addressed the issue, saying _“Like just add the flavor text or show me how to or something. Don’t just fu**ing close people’s tickets they would like some help on”_ (I37). 

Entitlement is commonly targeted at people (Fig. 3), making demands of individuals or insulting them for not doing what they wanted them to do or for not doing it fast enough. 

**Arrogant.** Arrogance was another common form of toxicity (21 issues in our sample) that caused conflicts in some discussions. We consider comments as _arrogant_ when the author imposes their view on others from a position of perceived authority or superiority (earned or not) and demands that others act as recommended (in contrast to entitled comments making demands based on some expectation of product or service quality). 

The vast majority of arrogant comments in our sample were directed at specific people. They tend to be triggered by technical disagreements, where the author speaks down to others about their opinion regarding the technical debate at hand. For example, during a discussion in an application repository about the app being locked in portrait mode, there was a debate about whether it was legally required for accessibility reasons. One of the users in the discussion was unfamiliar with some of the legislation being discussed and asked for more information, a second user responded saying _“Never hear about [standard]? A baseline for developers. Use Google.”_ (I48). 

**Trolling.** Trolling is a form of toxicity also often seen on other platforms, where users simply engage in destructive discussions. We observed 17 trolling comments in our sample. While trolling comments tend to have more severe language and tend to target the project itself, they seem to have a shorter life span. For example, a user was generally unhappy with a project and wrote _“Worst. App. Ever. Please make it not the worst app ever. Thanks”_ (I2), followed by a pull request that deleted all the code in the repo; after the maintainer closed the issue, the user responded _“Merge my PR damnit”_ and nothing else happened. 

[Gambar: paper/images/Did_You_Miss_My_Comment_or_What_-_Understanding_Toxic_604efc/hal-0007-10.png]

<!-- Start of picture text -->
Insulting Politics/Ideology<br>Repeat Issuer<br>Arrogant<br>Error<br>Project Member<br>Entitled<br>Trolling Technical Disagreement Experienced Dev.<br>Unprofessional Past Interactions New Account<br><!-- End of picture text -->

**Figure 4: Comparing the trigger of toxicity with the nature and author.** 

**Unprofessional.** Finally, there are many comments (23 in our sample) that we categorize as _unprofessional_ , which are not overtly toxic and probably not intended to be toxic, but that nonetheless can create an unwelcoming, impolite, or unprofessional atmosphere that may be perceived by others as toxic. Examples include selfdirected pejorative terms (e.g., _“It seems like I have been acting like a re**rd. Sorry. […]”_ (I19)), self-deprecating humor, and jokes and puns with explicit vocabulary or terms broadly perceived as politically incorrect or unacceptable in a professional setting. In line with prior research we suspect that the unprofessional comments may make some participants or observers uncomfortable, to the point where they may discourage others from joining the discussion or the community [23, 76]. 

## **5 TRIGGERS OF TOXICITY** 

With **triggers** we refer to reasons why somebody may have posted a toxic comment, e.g., in response to a technical problem or a disagreement with another participant, as best we were able to infer from the content and context of the toxic comment, which often refers to a specific complaint or conflict. In this context, it often differs whether a discussion is opened directly with a toxic comment or whether a toxic comment is posted in response to an evolving discussion, which we discuss as **position** . 

**Failed Use of Tool/Code or Error Message.** Many toxic comments (34 in our sample) report trouble with using the software, often including a more or less vague description of the problem or an error message. The author is usually visibly upset about not being able to use the tool, often complaining about wasted time. 

Some comments actually report the problem in some detail to help the project or receive help with their immediate problem, but still include toxicity, typically expressing frustration. For example, as one such user of a popular library puts it, _“I just tried reinstalling your buggy, sh**ty software for the third time. Maybe you guys can get one that works right and stick to it without changing it all the time”_ (I78). Yet, in other cases, users simply vent about problems without seeking help or any attempt to provide constructive feedback to the project. 

[Gambar: paper/images/Did_You_Miss_My_Comment_or_What_-_Understanding_Toxic_604efc/hal-0008-01.png]

<!-- Start of picture text -->
Miller et al.<br><!-- End of picture text -->

Issues raised in response to problems are not necessarily toxic from the start. In several cases, toxicity emerged later from discussions, when the maintainers did not immediately respond or solve the problem with the information provided (12 out of 29 cases in our sample). In some cases, the users respond with toxic messages when asked for more information or asked to follow the issue template, for example _“Yeah, not really sorry i’m lazy, and it’s more to help you then me. It’s simple to understand: […]. don’t need a ret**ded format to understand that! thanks”_ (I93). 

As shown in Figure 4, toxicity triggered by failed tool use is often entitled, insulting, unprofessional, or just trolling (destructive complaint without any intention to help, e.g., _“It doesn’t work. F*** this”_ I1). 

**Technical Disagreement.** We frequently observed toxicity arising when users had differing views on some technical component of the project, bug fix, feature, or other technical decision (Fig. 4, 22 issues in our sample, particularly arrogant comments). For example, a user of a tool was arguing with the project owner that Windows XP should be supported. After technical back and forth the user eventually insults the maintainer personally, saying _“Your [project] is good, seems you’re a good programmer, but as a sysadmin/engineer you’re… er… well, ‘not so good”’_ (I49). 

**Politics/Ideology.** We fairly frequently (31 issues in our sample) observed toxicity arising over politics or ideology differences, e.g., referring to specific beliefs about open source culture, processes, or the involvement of specific companies (especially Microsoft was a frequent target in our sample). These are often associated with insulting, entitled, and trolling comments (Fig. 4). For example, a user wrote a hostile issue in a Microsoft project titled _“WHY⁉⁈⁈⁉⁉⁉”_ which simply said _“Revenue. F**k you guys”_ (I28). These kinds of comments could be either opening comments (18 of 31 in our sample) or be posted in response to a discussion (13 of 31 in our sample). 

**Past Interactions.** Finally, we observed several cases (6 issues in our sample) where toxic comments were posted that referred to past interactions of the author with the project, without continuing to discuss the previous technical issue, but shifting to personal attacks, complaints, or meta discussions about process. For example, a user was unsatisfied with the response time on an existing issue so they created a new one asking _“did you miss my comment or what?”_ (I29). These comments were often posted in a new issue after the old one was not answered or closed, and they often occur in the opening comment of the new issue (4 of 6 in our sample). 

## **6 AUTHORS OF TOXICITY** 

Issue discussions are a central place where external users of a project communicate with project members, where external users may help other users, and where project members may have public technical discussions among themselves.<sup>8</sup> We observed that the authors of toxic comments have different roles. 

Through our analysis, we identified four main types of **authors** . First, we distinguish between project members and authors external to the project. We consider all contributors to the project _project members_ , which includes all GitHub accounts that previously contributed code to the repository (e.g., including casual contributors 

8https://guides.github.com/features/issues/ 

[Gambar: paper/images/Did_You_Miss_My_Comment_or_What_-_Understanding_Toxic_604efc/hal-0008-11.png]

<!-- Start of picture text -->
New Account<br>Repeat Issue Reporter<br>Project Member<br>Experienced Developer<br>0 20 40<br>Frequency<br>Severe Language: Yes No<br>Author<br><!-- End of picture text -->

**Figure 5: Comparing author and severity of the toxicity.** 

who only submitted a handful of pull requests). This view of project members is consistent with perceptions of who constitutes project members in an open source community [99]. Second, among nonmembers, we identify _new accounts_ as often anonymous accounts with minimal activity, _repeat issue reporters_ as accounts that have repeatedly opened issues but have little or no public development activity on GitHub, and _experienced open-source contributors_ as accounts with many public code contributions to other projects on GitHub. In addition, 12 toxic comments were posted by deleted accounts, hence we do not have enough context to classify them. 

**New Account.** We observed 13 toxic comments in our sample from accounts that have no or at most one prior activity on GitHub. These accounts are seemingly created just for the purpose of posting an issue; they typically have no identifiable information in their profile and act anonymously. New accounts engage in anonymous trolling but also all other kinds of toxicity (insults, entitled, unprofessional). The majority of toxic messages of new accounts seem triggered by the failed use of a tool, often seemingly from the perspective of end users with limited technical knowledge. Toxicity from new accounts is often observed right in the opening message of the issue and tends to use severe language (Fig. 5). For example, a new user was trying to download an application but was having issues and wrote an issue titled _“Cant even install the fu**ing app”_ in which they complained that they could not find the download, upon which another user pointed them to the project’s release page (I81). 

**Repeat Issue Reporter.** We observed 39 toxic comments in our sample that were authored by accounts that had previously opened other issues, but that had no public code contributions on Github. These accounts typically request help through multiple issues, often across multiple projects, but rarely contribute beyond writing issues. 

Toxic comments from repeat issue reporters tend to appear in large and active projects, and tend to be triggered by the failed use of a tool or political/ideological disagreements (Fig. 4). Their authors also frequently write comments that are insulting, arrogant, trolling, or entitled, often with severe language (Fig. 5). For example, a six-year old account with a clear name, profile picture, and contact email has created hundreds of issues over the years, before posting an issue _“sh**ty package”_ (with no context or further content) to a mid-sized repository of a web UI component (I26). 

**Experienced Contributors.** We observed 16 toxic comments authored by experienced open-source contributors in projects to which they have not contributed code previously. One might expect experienced open-source contributors to have more empathy for other open-source maintainers. Experienced developers tended to 

use less severe language (Fig. 5), but they participated in all nature of toxicity, including trolling, within our sample. For example, when an experienced contributor was upset that a new package manager update did not include Python 2, a project member responded with a workaround, to which the author then responded _“and I recommend you quit! There are many more where python2 is used […] and you deleted it from the repository. Do you think at all with your head or do you have a hamburger head place?”_ (I82). 

**Project Member.** Finally, many toxic comments were authored by members of the project (19 in our sample), usually when replying to issue discussions. Toxicity from project members disproportionately occurs in smaller projects in reaction to a demand, complaint, or perceived affront from another user (which we did not consider toxic according to our definition). Project member toxicity also tends to be less severe (Fig. 5), mostly _unprofessional_ comments or _insults_ targeted at code, including occurrences of self-directed pejorative terms. A common scenario is that external users have high demands and expectations on the project members’ time, and in response the project members can be dismissive in ways that can be perceived as toxic. However, project members tend to not engage in ‘unprovoked’ attacks. For example, during a fight about a naming conflict between two libraries a project member defended the project by arguing _“you can be mad all you want, but let’s be realistic here… this project you’re fighting for so passionately, doesn’t have as many stars as I have thumbs down for telling you that you’re being ridiculous”_ (I84). Out of the 19 toxic comments written by project members, four occurred in projects that had a code of conduct either linked in their README or on their project website. 

## **7 PROJECT CHARACTERISTICS** 

We observed project characteristics that may associate with toxicity, especially popularity and domain, which could point to different processes and cultural norms (as observed previously, e.g., for game vs. application engineers [65] and between software ecosystems [6]). 

**Project Size.** We found that the vast majority of toxic comments were written in popular repositories<sup>9</sup> with high levels of activity. However, 17 comments were from small and inactive projects, including what appeared to be homework assignments. 

In less popular projects, the nature of toxicity is often insulting, trolling, or unprofessional, mostly directly in the opening comment, but we found no entitled comments, possibly because users have lower expectations in the first place. Several toxic comments in small projects appeared to be trolling or jokes among friends, e.g., _“Dear Mr. [project owner name], Could you perhaps please get your s**t together and reincorporate the brilliant switch statement once again, bi**h. XoXo, [author username]”_ (I10). 

**Project Domain.** Toxicity occurred often in projects we consider as libraries or end-user-focused applications, which likely also are the most common kinds of projects on GitHub. In contrast, discussions in gaming projects were often reported by the used language-based toxicity detector (cf. Sec. 3), but actual toxicity in gaming projects made up only a small fraction of toxic comments (13 in our dataset). 

> 9We used a threshold of 20 stars for our labels, but classification usually agrees on many measures of activity and attention, like total comments, recent commits, number of issues, or downloads, where available. 

However, toxicity in projects related to gaming and to mobile apps tends to use more severe language, e.g., more cursing, in our dataset. Projects targeted at end-users had a higher proportion of toxic comments directly in the opening issue, rather than evolving from the discussion. 

## **8 AFTER TOXICITY: HARMS & REACTIONS** 

We observed a range of reactions from project maintainers and others who publicly react to toxic comments in open source, which may help understand possible mitigation strategies and opportunities for automated support. Their reactions also give us some, albeit very limited, insight into potential harms caused by the toxic comments. **Tools to curb discussions.** GitHub currently offers several mechanisms to curb discussions and sanitize toxic comments after the fact, many of which were often used in our sample, often in combination: 

- _Closing issues:_ Maintainers can mark an issue as closed, which removes them from the list of open issues shown in the repository. Users can still comment on closed issues. This was used for 45 issues in our sample. 

- _Locking issues:_ Maintainers can lock an issue (optionally selecting a reason) to limit further commenting to maintainers only. This was used for 26 issues in our sample, though we sampled based on the lock reason ‘too heated” and hence cannot generalize frequency in practice. 

- _Deleting issues:_ The original author of the issue and maintainers of the repository can delete the entire issue. Our sampling strategy covered 20 deleted issues (by construction). 

- _Deleting and editing comments:_ A comment’s author and the repository’s maintainer can edit and delete the comment. Editing can be used to remove toxic wording from a comment, though the history of the text is still accessible. This was used rarely in our sample. 

- _Hiding comments:_ Maintainers can hide comments, selecting from a list of reasons (‘abusive’ relates to toxic comments). Those comments are folded in the user interface and only visible if a user explicitly unfolds them. This is a recent GitHub feature and was almost never used in our sample. 

- _Blocking users:_ Maintainers can block accounts from interacting with the repository. This option is sometimes invoked as a threat (2 cases), but we found only one discussion where maintainers actually blocked a user. 

- _Invoking the code of conduct:_ While not a built-in GitHub feature, a common response to toxicity is to post a link to the project’s code of conduct (or quote sections) to call out toxic behavior. This was used in 21 issues in our sample. 

Note that locked issues, deleted issues, and comments invoking the code of conduct may be overrepresented in our sample because of how our sample was stratified (cf. Sec. 3). 

**Reactions.** When faced with a toxic issue or comment, maintainers have a choice of how to react, if at all. They can engage or use the tools above to lock the issue without further discussion. In many cases, others engage in the discussion before maintainers do. 

While every case is different, we found a number of common patterns. In a majority of cases (58 in our sample), maintainers and others tried to engage in subsequent discussions about the issue 

raised, which turned constructive in 32 cases and escalated into more toxicity in 19 cases. Beyond closing, locking, and discussions, only in 7 cases was there no visible reaction. 

When maintainers invoked the code of conduct, the author of the toxic comment usually did not engage any further. However, there were also a few cases where the author pushed back on being policed in their speech, e.g., _“Again. No discussion allowed. No critique allowed. Just pushing fingers into the ears and singing. To avoid hearing about the impending doom, to avoid hearing the truth about the quality of this project”_ (I24), which were usually shut down by locking the discussion. In one case, a user called out for violating the code of conduct responded insisting _“I will neither change my language, nor my tone or style. Both, language and tone, are perfectly valid, given the circumstances. I will remain myself, and will repel this attack to my individuality”_ (I43), referring to invoking the code of conduct as _“CoC-Fascism,”_ upon which projects members banned the user. 

Locking the discussion was usually effective, and we only saw a few cases where the author opened another issue. If they did, it was likely opening with a toxic comment. 

**Harms.** Our method does not allow us to reliably measure harms that toxic comments cause, especially indirect harms on bystanders and potential future contributors who decide not to engage with the repository or open source in general (cf. Sec. 2). Nonetheless, we can infer _some_ harms from reactions. 

In almost all cases, a maintainer reacts to the toxic issue or comment, even if just to close or lock the issue. That is, maintainers need to use some of their time for extra work. 

Furthermore, in many cases, maintainers and others respond patiently after insults, entitled demands, and other toxic comments, trying to help users even if their behavior is questionable. Maintainers often engage to explore whether there is truly an issue behind strongly worded complaints. Even when maintainers invoke the code of conduct, they usually do so in a custom comment tailored to the specific case. All this requires substantial effort which can be emotionally taxing to developers over time and cause fatigue, as many practitioners attest to (cf. Sec. 2). 

## **9 DISCUSSION AND IMPLICATIONS** 

**#1. Toxicity presents differently on GitHub:** The nature of toxicity observed in our GitHub sample has unique characteristics compared to other platforms, both generic ones like Reddit and Wikipedia as well as software-specific ones like Stack Overflow (cf. Sec. 2). While insults, arrogance, and trolling were observed in our sample, we did not observe more severe uses of language that are common on other platforms like hate speech and offensive cursing, leading us to hypothesize that toxicity on GitHub tends to use milder language compared to other popular platforms like Twitter or Reddit. In contrast to arrogant, insulting, and trolling comments, entitled comments seem to be a phenomenon more specific to open source and the dynamics of free-to-use software, with seemingly free support despite no contractual obligations. 

**#2. Open-source experience does not prevent toxicity:** Despite high-profile known cases in the Linux community [24, 28], we were surprised that most toxicity on GitHub does not stem from trolls and anonymous users, and that experienced open-source 

developers and even project maintainers authored many toxic comments as well—albeit usually not the most severe ones, languagewise.<sup>10</sup> On the one hand, this is concerning because all toxicity can foster an unwelcoming climate, threatening diversity and sustainability. On the other hand, it shows that also maintainers are humans that face emotions as part of their work and may often be exposed to stress [54, 79], e.g., from constant demands for user support. Since maintainer toxicity in our sample was frequently in response to another comment, often in frustration, future work could consider more closely studying the specific kinds of interactions that frustrate members, where toxic messages might be used as an indicator of frustration. 

Given that intergroup conflict on many platforms can be traced to a few individuals (e.g., 74% of Reddit conflicts started by _<_ 1% of communities [52]), future research should also investigate whether a few accounts (maintainers, experienced developers, or repeat issue reporters) repeatedly engage in toxicity and cause an outsized number of toxic interactions. This could inform future mitigation strategies, such as blocking or shadow-banning repeat offenders. More research is needed to understand whether toxicity from maintainers is frequent (in our sample) because maintainers actually engage in toxic behavior frequently or because maintainer messages are just more common among all GitHub comments. 

**#3. Research into toxicity harms needed:** Our research can only provide limited insights into the harms of toxicity. Even though toxic messages appear to be fairly rare, some harms clearly exist as documented in blog posts and talks by open-source practitioners (cf. Sec. 2), but further research is needed to understand the severity and pervasiveness of harms. 

While some forms of toxicity seem more obviously harmful (wasting maintainers’ time, causing negative emotions and stress) and are often called out clearly, others, especially unprofessional comments, are less obvious in how they affect participants directly or the project indirectly. Past research has shown that prospective contributors are attentive to the tone of discussions in a new project [76]. Also, while toxic comments directed at code are quite common in our sample (in line with results from prior work on anger detection in collaborative software development [34]), research is needed to determine whether people perceive or react to toxicity differently when it’s directed at their code rather than at themselves directly. Future work on perceived harms and the association of unprofessional toxic language to sustainability could provide more evidence on mitigating different forms of toxicity. 

Our dataset (and the method used to build it) can provide a starting point for engaging with community members about perceived harms. A more reliable detector could provide an important path to enable more quantitative research designs at scale. 

**#4. Opportunities to build open-source-specific detectors:** Offthe-shelf language-based _detectors_ of toxicity trained on data from other platforms can now be confidently expected not to generalize well to GitHub. The milder language in insults makes them more difficult to detect by looking for ‘bad words,’ which tend to reveal more comments of an unprofessional or trolling nature. Entitlement and arrogance are often toxic not through the use of strong words 

10This does not seem unique to GitHub; studies on Wikipedia similarly have found toxicity from established members [106]. 

but through the message they are conveying and may require tools trained specifically on a corpus of toxic open-source discussions. Possible features to look for might include references to timing, urgency, and priority. 

In addition, several other discussed characteristics may be useful as contextual features in a classifier, such as the position of the comment, the role and history and anonymity of the author, the size and domain of the project, and even the content of the prior discussion. Given the common triggers of errors and technical disagreements, tailoring detectors to understand technical discourse may be helpful to provide context. Using information about the past toxic interactions of a user for detecting future toxicity may also be effective, given how some repeat issue reporters and maintainers may have distinct communication patterns. 

**#5. Tailored interventions are promising:** Our results suggest that some common manual interventions are effective at curbing toxic discussions. Right now, maintainers use multiple tools and often write custom messages to deal with toxicity. We suspect there is potential for streamlining manual and automated interventions. 

Toxicity manifests in many different ways, and not all may be reliably detected by a tool. Classic detection-based interventions like automatically asking _“This message looks similar to others previously reported as toxic. Would you like to edit it?”_ (as deployed on Instagram and NextDoor) may be feasible for strong language (including unprofessional jokes), emotional language, and arrogance. For entitled messages from new users and repeat issue reporters, a message about open-source cultural norms may be more fitting. 

Beyond detection-based approaches, there are many other possible technology-supported interventions. For example, a platformwide system for reporting toxic behavior bans users after a certain number of warnings (strikes) and tools that automate the repetitive task of responding to toxic users (close, lock, post prepared message) could reduce time and emotional involvement. 

Similarly, a substantial number of toxic comments in our sample relate to users’ frustration with attempting to use the project or maintainers’ frustration with such requests. It is worth exploring whether projects that (a) manage other support channels (e.g., forums, Slack [12] or Gitter [72, 91], Stack Exchange [33, 100]), (b) convey clear expectation for communication standards in support requests, or (c) raise the cost for support requests (e.g., enforcing reporting templates) attract fewer toxic interactions or just move them elsewhere. 

More exchange about possible solutions and best practices is needed to share and adopt effective practices, ideally based on empirical evidence of their effectiveness and costs. 

## **10 CONCLUSIONS** 

In this paper, we explore online toxicity in open-source communities on GitHub. We find that the frequently present types of toxicity in open-source communities are different than those reported on other online platforms like Reddit or Wikipedia. Within open source, entitled and demeaning complaints, arrogance, and insults are common forms of toxicity. Since the prevalent forms of toxicity in open source differ compared to other platforms, tools and interventions built to address toxicity are unlikely to be effective out of the box in open-source communities. For example, tools meant to identify 

and remove hate speech on a platform like Facebook would likely not have the same impact on toxicity in open source since this form of toxicity seems rare on GitHub. 

Future work should investigate the harms of various common forms of toxicity in open source (e.g., entitlement and arrogance) on contributors and evaluate the role of project members and experience. Additionally, future work should design, build, and evaluate open source specific tools and interventions for detecting and addressing toxicity. 

## **11 ACKNOWLEDGEMENTS** 

First and foremost, special thanks are given to Chanel for being an exemplary canine researcher and for providing emotional support, motivation, and inspiration on a daily basis. We greatly appreciate earlier efforts by Minxuan Cao and Naveen Raman in identifying toxic comments and building an initial classifier, work that in many ways encouraged this more qualitative exploration. We would also like to thank Huilian Sophie Qiu for helping with the exploratory data analysis. 

This material is based upon work supported by the National Science Foundation Graduate Research Fellowship Program under Grant Numbers DGE1745016 and DGE2140739. Any opinions, findings, and conclusions or recommendations expressed in this material are those of the author(s) and do not necessarily reflect the views of the National Science Foundation. Kaestner and Vasilescu’s work was supported in part by the National Science Foundation (awards 1901311 and 2107298) and the Sloan Foundation. This work was also supported in part by a Google Faculty Research Award.
