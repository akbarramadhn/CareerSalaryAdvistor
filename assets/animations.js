(() => {
    const parentWindow = window.parent;
    const doc = parentWindow.document;

    if (parentWindow.__careerAnimationInitialized) return;

    parentWindow.__careerAnimationInitialized = true;

    const observedElements = new WeakSet();
    let revealObserver = null;

    function prepareHeadings(root = doc) {
        root.querySelectorAll(".word-reveal").forEach((heading) => {
            if (heading.dataset.wordsReady === "true") return;

            const originalText = heading.textContent.trim();

            if (!originalText) return;

            heading.dataset.wordsReady = "true";

            heading.innerHTML = originalText
                .split(/\s+/)
                .map((word, index) => `
                    <span
                        class="reveal-word"
                        style="transition-delay:${index * 75}ms"
                    >
                        ${word}
                    </span>
                `)
                .join(" ");
        });
    }

    function prepareCards(root = doc) {
        root.querySelectorAll(
            ".feature-card, .metric-card, .fuzzy-panel, .recommendation"
        ).forEach((card) => {
            card.classList.add("reveal-card");
        });
    }

    function observeElements(root = doc) {
        if (!revealObserver) return;

        root.querySelectorAll(
            ".word-reveal, .reveal-card"
        ).forEach((element) => {
            if (observedElements.has(element)) return;

            observedElements.add(element);
            revealObserver.observe(element);
        });
    }

    function initialize(root = doc) {
        prepareHeadings(root);
        prepareCards(root);
        observeElements(root);
    }

    if ("IntersectionObserver" in parentWindow) {
        revealObserver = new parentWindow.IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add("is-visible");
                    } else {
                        entry.target.classList.remove("is-visible");
                    }
                });
            },
            {
                threshold: 0.12,
                rootMargin: "0px 0px -25px 0px"
            }
        );
    }

    initialize();

    if (revealObserver) {
        const mutationObserver = new parentWindow.MutationObserver(
            (mutations) => {
                mutations.forEach((mutation) => {
                    mutation.addedNodes.forEach((node) => {
                        if (node.nodeType === 1) {
                            initialize(node);
                        }
                    });
                });
            }
        );

        mutationObserver.observe(doc.body, {
            childList: true,
            subtree: true
        });

        parentWindow.__careerMutationObserver = mutationObserver;
    }
})();