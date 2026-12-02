// A case study describes a body of work, which may span several repositories.
// Keep narrative content in the case-study HTML; this map owns only the
// relationship between a case study and its public GitHub repositories.
export const caseStudies = [
  {
    slug: "black-relay",
    title: "Black Relay",
    path: "/case-studies/black-relay/",
    repos: ["Arrowhead-Research/black-relay-2026"],
  },
  {
    slug: "node-hub",
    title: "Node Hub",
    path: "/case-studies/node-hub/",
    repos: [
      "node-hub",
      "atlas-scientific-sensor-pi-api",
      "rpi-wireguard-vpn-router",
    ],
  },
  {
    slug: "resume-as-code",
    title: "Résumé as Code",
    path: "/case-studies/resume-as-code/",
    repos: ["resume"],
  },
];

export function caseStudiesForRepo(repoName) {
  return caseStudies.filter(({ repos }) => repos.some((name) => name.toLowerCase() === repoName.toLowerCase()));
}
