# Building the Black Relay Detection Stack

If you are reading this, I assume you are interested in safehouses, building with AI, or both. Maybe you already know something about either subject. My understanding of safehouses was mostly limited to what I had seen in movies, so getting into the details of building a modern safehouse security system was interesting. Even more interesting was leading a fully remote, asynchronous development team whose members worked primarily through their own AI-driven workflows, on a short deadline.

There is plenty to unpack about both the system and the development experience. But first, I want to explain how I ended up doing this and what Arrowhead Research is trying to accomplish. They have a very cool mission, and I think it deserves some attention up front—before I lose some of you in the technical details.

I found my way to Black Relay through an old Army buddy, Josh Noll. We had been talking about my transition out of the Army and into a technical role in the civilian sector. After a couple of conversations, he brought up Black Relay, which he had participated in the year before. He talked it up and suggested I give it a shot. I had never heard of Arrowhead Research or Black Relay, but I trusted Josh and dove in headfirst, volunteering to lead one of the workstreams.

You can read [Arrowhead’s official mission statement here](https://arrowheadresearch.org/). In short, they describe their mission as giving military servicemembers the resources, mentorship, and community to turn operational experience and technical curiosity into working solutions. Servicemembers are close to some very specific problems and often have ideas about how to solve them, but they do not necessarily have the equipment, support, or opportunity to try.

After participating in Black Relay, I appreciate that mission more than ever. But what I witnessed there—and what I believe is possible through events like it—goes beyond that description.

First, this kind of event attracts people with technical talent, or at least the interest and ambition to develop it. Many of them already have opportunities to do highly technical work in the military. Whether they can talk about that work is another matter.

In my role at U.S. Army Recruiting Command, I have been fortunate to work on projects I can describe in detail. I can explain the data pipelines and applications I built to help the commanding general understand attrition between signing a contract and arriving at a unit. I can also talk about changing our underlying data processing framework to reduce pipeline latency from six hours to six minutes. While the details here would put my wife to sleep, the fact I can talk about them to future employers is a luxury.

Some servicemembers doing incredibly interesting, innovative, and consequential work cannot discuss the specifics because their work is classified. When it comes time to transition, years of engineering experience can be difficult to explain or demonstrate outside that setting. Arrowhead gives them an opportunity to build something unclassified that they can point to, discuss in detail, and share.

That matters when you think about the length of a military career. Someone who joins at eighteen might leave after twenty years at thirty-eight, with plenty of time to pursue another career. They may have substantial technical experience, but what happens when their best examples sit behind a classification marking? A public project does not completely erase that problem, but it gives them something concrete to talk about.

The second benefit I see in Black Relay is the connections it creates between technical people who might otherwise never meet. The Army is a big organization, and your view of what is possible can be shaped pretty heavily by the part of it you happen to serve in. Someone in a conventional assignment may have technical interests, few resources to explore them, and no obvious path toward doing that work professionally. At an event like Black Relay, they might meet someone doing a job they did not know existed—possibly a job they would want.

That makes this an opportunity to find a path within the Army, too. Bringing builders from different communities together can expose them to opportunities that are difficult to discover from their own units. You get to work alongside people, see how they approach problems, and learn what they do day to day.

As I transition, I have been thinking more about what it means to leave the organization better than I found it. The Army has been a big part of my life. It has given me close friends, incredible experiences, and skills I can carry into my next career. I know that is not everyone’s experience in the service, but I hope Arrowhead can help more people find those opportunities, particularly within the military’s technical workforce. It is a relatively small community that is not always well understood, and I am glad Arrowhead is stepping up to support it.

For the technical readers, if I have not lost you by now, you are in luck. This is where I start digging into Black Relay 2026.

The goal was to build a portable safehouse security system: something a small team could carry, set up, operate, and recover across locations with different infrastructure. The problem was split into four workstreams: fabrication and power, networking and survivability, detection, and TAK end-user devices.

I volunteered to lead Detection. Our part included cameras, RF sensing, physical sensors, and the services that would bring their outputs together for the people operating the system.

Overall, it was a great event. We got the system working and even caught the red team on camera trying to break in through the back door. There is plenty I could write about the hardware and software, but three parts of the experience stuck with me: how documentation and oversight need to change when everyone is building with agents, how responsibilities shift when a remote team comes together in person, and how much preparation sits between a working system and one that is ready to employ.

## Documentation needs to be agent-first once human decisions are finalized

Deliberate documentation has always been part of leading a technical team. My first lesson from Black Relay was about what that documentation needs to look like when contributors are each developing through their own agentic workflows.

As an internal team and as a project team, we made architectural decisions and communicated them in typical ways I have seen used in project management in the past -- so I thought I was doing everything right. We built PowerPoint slides showing the proposed system, subsystem responsibilities, and interfaces. Those were useful for making decisions when everyone was on a call and to document the design and decisions. What I underestimated was the distance between a person understanding a presentation and that person’s agent having the context needed to implement its part consistently.

I had built a PowerPoint for people, but never translated it into something their agents could use. I should have checked the architecture and decisions into Git alongside clear instructions for the agents, then added checks to ensure the implementations followed that guidance. Instead, I left too much of the connection between the presentation and the code up to each contributor’s workflow.

One example surfaced as we were employing the camera system. We had used AI to help generate the contract between systems, and that contract included a field describing a camera feed as “stale.” We did not give the field enough attention. The documentation left room for interpretation about what it meant and how a consumer should use it.

The TAK implementation incorporated that field into its logic for deciding which cameras were online. We ended up with cameras appearing offline even though they were online and streaming. We discovered this late, while putting the system into use. There was no time to investigate it fully, but we could still access the camera feeds, so we worked around the issue and kept going.

We did not complete a root-cause analysis, so I cannot attribute the behavior to a specific implementation decision. But it exposed a weakness in how we had documented the contract. The human understanding of the system had not been captured precisely enough to constrain the agents implementing it.

“Stale” sounds straightforward until another system has to make an operational decision from it. Was the status update old? Was the video unavailable? Had there simply been no recent detection? Should any of those conditions make a camera appear offline?

A schema can tell an agent that a field is a Boolean. It cannot, by itself, explain which of those meanings we intended.

Next time, I would build more of the architectural context into the repository before parallel development got underway. That would include diagrams maintained in Mermaid or D2, a prepared top-level `AGENTS.md`, and contracts with explicit definitions and examples of expected behavior. The slides would still have a purpose, but they would point back to material that contributors and their agents could use during development.

For many of you who work frequently with agentic workflows, this may seem obvious. My primary goal was to document the decisions and boundaries without being too prescriptive about people’s workflows. I think the distinction I was missing is that prescribing and limiting a human workflow can feel annoying, while prescribing and limiting an agentic workflow is more likely to be seen as “optimal” than simply letting an agent lose time trying to solve a problem on its own.

I would also make oversight more deliberate. A team-level agentic reviewer could examine changes across subsystems, with a wider view than an agent implementing one component. Quality gates could check that publishers and consumers still agree on their contracts and that changes respect the intended development boundaries.

Those checks would only be as good as the expectations we gave them. An ambiguous requirement can survive a passing test if the test encodes the same assumption. The work starts with making the meaning explicit, then using review and tests to keep the implementations aligned with it.

## Someone has to own the whole timeline

The second lesson came from bringing a remote development effort into an in-person build event.

Before the event, people could work independently on their assigned parts. That was necessary for a volunteer team spread across different locations and schedules. We also had a system integration workstream, so integration had an assigned place in the organization.

The complication was that those team members could not attend the event. Once we were together, each team was understandably focused on getting its own vertical working. There were hardware issues to troubleshoot, configurations to adjust, and services to connect. Everyone had something immediately in front of them that needed attention.

What we did not clearly replace was the role of someone present keeping the entire effort on an integration and emplacement timeline. The responsibility existed in our remote organization, but the people assigned to it were absent, and we did not adequately reassign it for the event.

A subsystem lead needs to care about whether their component works. Someone also needs to keep asking whether the complete path works, what remains between the current state and field employment, and where effort needs to move next.

Looking back, I would explicitly assign an on-site integration lead before the event, with a backup if attendance changed. That person would need a clear view of dependencies and enough authority to help prioritize work across the teams. They would also need to be protected from becoming fully consumed by one subsystem’s troubleshooting.

I would define a few shared milestones around complete capabilities. Can a field node publish an event? Does it reach the central service? Can the operator tool consume it and present the expected result? Can we move that path into the actual site?

That would turn “progress” on its head: it would no longer be defined by whether an individual system is ready, but by how effectively we can move an event from a sensor to TAK. Prioritizing these integration tasks could help us spend less time improving extraneous features within our own systems—features that may seem relevant to us but may be unnecessary for the deliverable.

## “It works” is not a packing plan

The third lesson followed directly from that focus on integration.

We had access to the safehouse layout before arriving. We could have used it to assign devices to locations, decide which sensors we intended to install, prepare their configuration, and pack the equipment around an installation sequence.

We did not take enough advantage of that information. Getting the system working together occupied our attention, and deployment preparation became something we would finish afterward.

I had mentally categorized packing as “something we’ll figure out.” The equipment did not share my optimism.

The physical sensors were a good example. During setup, we had trouble re-enrolling some sensors that had been used in testing. The system supported re-enrollment, and we had unused duplicates available. This was not a fundamental inability to support the sensors, but troubleshooting took time while we were also trying to install and employ everything else.

We did not enroll all of them before the test. The physical system still provided adequate coverage, but there was avoidable work happening at the point of employment.

The original requirements did not impose a setup deadline. The thirty-minute limit applied to teardown. Even without a formal setup limit, though, we were spending too much time on configuration that could have been settled earlier.

For another build, I would treat deployment preparation as part of the engineering effort from the beginning. With the layout available, we could select the devices intended for each location, enroll and configure them, label the equipment, and document what belonged where. We could then pack it in a way that supported installation and rehearse the sequence.

That rehearsal would need to start from the packed kit. A bench test with everything already connected would miss the very work we needed to practice: finding the right equipment, placing it, powering it, connecting it, and confirming that it was contributing to the operator’s view.

Some decisions would still change at the site. That is expected. Better preparation would have left us more time to deal with those changes instead of working through basic setup.

## What I would bring to the next one

I would begin the next build with a better shared foundation for the agents doing the work, a clear plan for who owns integration at the event, and a deployment process developed alongside the system itself.

Those changes all fall within what I can influence as a team lead. I cannot remove every ambiguity or predict every field problem. I can make the architectural intent easier to retrieve, give someone responsibility for the complete system, and ensure we use what we know about the destination before we get there.

I am glad we attempted the scope we did. Agents helped make that scope feel achievable and helped us work through implementation and integration. I cannot put a defensible productivity multiplier on the experience, but I can point to the system we built and the specific ways I would improve the process.

Most of all, I am glad we got together and built something. People who had been working separately brought their pieces into the same place, worked through the problems, and put the result into use. We came away with public work we can share, people we can call, and lessons grounded in something we actually attempted.

I plan on staying involved in some capacity moving forward - the event was definitely worthwhile and I appreciate all Arrowhead, Code Metal, and the other sponsors did to make it happen. Till next year.
