const revealTargets = document.querySelectorAll(".reveal");
const animatedGroups = document.querySelectorAll("[data-animate-group]");

const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        revealObserver.unobserve(entry.target);
      }
    });
  },
  {
    threshold: 0.18,
    rootMargin: "0px 0px -10% 0px",
  },
);

revealTargets.forEach((target) => revealObserver.observe(target));

const runSequence = (group) => {
  if (group.dataset.played === "true") {
    return;
  }

  const nodes = [...group.querySelectorAll("[data-sequence]")].sort(
    (left, right) => Number(left.dataset.sequence) - Number(right.dataset.sequence),
  );

  nodes.forEach((node, index) => {
    window.setTimeout(() => {
      node.classList.add("is-visible");
    }, index * 160);
  });

  group.dataset.played = "true";
};

const sequenceObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        runSequence(entry.target);
        sequenceObserver.unobserve(entry.target);
      }
    });
  },
  {
    threshold: 0.3,
    rootMargin: "0px 0px -12% 0px",
  },
);

animatedGroups.forEach((group) => sequenceObserver.observe(group));
