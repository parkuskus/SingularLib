"use client";
import React, { useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import "@/styles/BookPopup.css";

export interface BookPopupProps {
    title: string;
    author?: string;
    year?: number | string;
    cover?: string;
    onClose: () => void;
}

function renderJustifiedText(raw: string) {
    const paragraphs = raw.trim().split(/\n\s*\n/); // split on blank lines
    return (
        <div className="prose max-w-none mt-4 mb-6">
            {paragraphs.map((p, i) => {
                const paragraphText = p.replace(/\n+/g, " ").trim(); // collapse single newlines to spaces
                return (
                    <p
                        key={i}
                        className="text-justify text-sm leading-relaxed break-words mb-4"
                        style={{ hyphens: "auto", textAlign: "justify" }}
                    >
                        {paragraphText}
                    </p>
                );
            })}
        </div>
    );
}

export default function BookPopup({ title, cover, onClose }: BookPopupProps) {
    const scrollRef = useRef<HTMLDivElement | null>(null);
    const hideTimeoutRef = useRef<number | null>(null);
    const [showScroll, setShowScroll] = useState(false);

    // header shrink state
    const [isShrunk, setIsShrunk] = useState(false);
    const tickCountRef = useRef(0); // counts wheel "ticks"
    const lastTouchYRef = useRef<number | null>(null);
    const prevScrollTopRef = useRef(0);

    // constants (pixels) — h-48 (12rem) => 192px; shrink to 96px (6rem)
    const INITIAL_HEADER_PX = 192;
    const SHRUNK_HEADER_PX = 48;
    const TICKS_TO_SHRINK = 10;

    // keyboard detect
    useEffect(() => {
        const onKey = (e: KeyboardEvent) => {
            if (e.key === "Escape") onClose();
        };
        document.addEventListener("keydown", onKey);
        const prevOverflow = document.body.style.overflow;
        document.body.style.overflow = "hidden"; // prevent background scroll while modal open
        return () => {
            document.removeEventListener("keydown", onKey);
            document.body.style.overflow = prevOverflow;
        };
    }, [onClose]);

    // scroll / wheel / touch detect for showing scroll handle
    useEffect(() => {
        const el = scrollRef.current;
        if (!el) return;

        const showThenHide = () => {
            setShowScroll(true);
            if (hideTimeoutRef.current) window.clearTimeout(hideTimeoutRef.current);
            // hide after 900
            hideTimeoutRef.current = window.setTimeout(() => {
                setShowScroll(false);
                hideTimeoutRef.current = null;
            }, 900);
        };

        const onScroll = () => {
            // fallback: if user scrolled enough vertically, consider header shrunk
            const scTop = el.scrollTop;
            const scDelta = scTop - prevScrollTopRef.current;
            prevScrollTopRef.current = scTop;

            // if scrolled down enough, set shrunk
            const shouldByScroll = scTop > INITIAL_HEADER_PX / 2;
            if (shouldByScroll) {
                tickCountRef.current = TICKS_TO_SHRINK; // ensure ticks reflect state
            } else if (scTop === 0) {
                tickCountRef.current = 0;
            }
            setIsShrunk(tickCountRef.current >= TICKS_TO_SHRINK || shouldByScroll);

            showThenHide();
        };

        // wheel counting for "ticks"
        const onWheel = (e: WheelEvent) => {
            if (e.deltaY > 0) {
                tickCountRef.current = Math.min(TICKS_TO_SHRINK, tickCountRef.current + 1);
            } else if (e.deltaY < 0) {
                tickCountRef.current = Math.max(0, tickCountRef.current - 1);
            }
            setIsShrunk(tickCountRef.current >= TICKS_TO_SHRINK || el.scrollTop > INITIAL_HEADER_PX / 2);
            showThenHide();
        };

        // touch handling (count vertical moves as ticks)
        const onTouchStart = (e: TouchEvent) => {
            lastTouchYRef.current = e.touches[0]?.clientY ?? null;
        };
        const onTouchMove = (e: TouchEvent) => {
            const y = e.touches[0]?.clientY ?? null;
            if (y == null || lastTouchYRef.current == null) return;
            const delta = lastTouchYRef.current - y;
            // small threshold to avoid noise
            if (Math.abs(delta) > 10) {
                if (delta > 0) {
                    tickCountRef.current = Math.min(TICKS_TO_SHRINK, tickCountRef.current + 1);
                } else {
                    tickCountRef.current = Math.max(0, tickCountRef.current - 1);
                }
                setIsShrunk(tickCountRef.current >= TICKS_TO_SHRINK || el.scrollTop > INITIAL_HEADER_PX / 2);
                lastTouchYRef.current = y;
            }
            showThenHide();
        };
        const onTouchEnd = () => {
            lastTouchYRef.current = null;
        };

        el.addEventListener("scroll", onScroll, { passive: true });
        el.addEventListener("wheel", onWheel, { passive: true });
        el.addEventListener("touchstart", onTouchStart, { passive: true });
        el.addEventListener("touchmove", onTouchMove, { passive: true });
        el.addEventListener("touchend", onTouchEnd, { passive: true });

        // start hidden
        setShowScroll(false);

        return () => {
            el.removeEventListener("scroll", onScroll);
            el.removeEventListener("wheel", onWheel);
            el.removeEventListener("touchstart", onTouchStart);
            el.removeEventListener("touchmove", onTouchMove);
            el.removeEventListener("touchend", onTouchEnd);
            if (hideTimeoutRef.current) window.clearTimeout(hideTimeoutRef.current);
        };
    }, []);

    const rawText = `CONTENTS

CHAPTER I

CHAPTER II

CHAPTER III

CHAPTER IV
CHAPTER V
CHAPTER VI
CHAPTER VII
CHAPTER VIII
CHAPTER IX
CHAPTER X
CHAPTER XI
CHAPTER XII
CHAPTER XIII
CHAPTER XIV
CHAPTER XV
CHAPTER XVI
CHAPTER XVII
CHAPTER XVIII
CHAPTER XIX
CHAPTER XX
CHAPTER XXI
CHAPTER XXII
CHAPTER XXIII
CHAPTER XXIV
CHAPTER XXV
CHAPTER XXVI
CHAPTER XXVII
CHAPTER XXVIII
CHAPTER XXIX
CHAPTER XXX
CHAPTER XXXI
CHAPTER XXXII
CHAPTER XXXIII
CHAPTER XXXIV
CHAPTER XXXV
CHAPTER XXXVI
CHAPTER XXXVII
CHAPTER XXXVIII
CHAPTER XXXIX
CHAPTER XL
CHAPTER XLI
CHAPTER XLII
CHAPTER XLIII
CHAPTER XLIV
CHAPTER XLV




THE BLUE CASTLE




CHAPTER I


If it had not rained on a certain May morning Valancy Stirling’s whole
life would have been entirely different. She would have gone, with the
rest of her clan, to Aunt Wellington’s engagement picnic and Dr. Trent
would have gone to Montreal. But it did rain and you shall hear what
happened to her because of it.

Valancy wakened early, in the lifeless, hopeless hour just preceding
dawn. She had not slept very well. One does not sleep well, sometimes,
when one is twenty-nine on the morrow, and unmarried, in a community
and connection where the unmarried are simply those who have failed to
get a man.

Deerwood and the Stirlings had long since relegated Valancy to hopeless
old maidenhood. But Valancy herself had never quite relinquished a
certain pitiful, shamed, little hope that Romance would come her way
yet—never, until this wet, horrible morning, when she wakened to the
fact that she was twenty-nine and unsought by any man.

Ay, _there_ lay the sting. Valancy did not mind so much being an old
maid. After all, she thought, being an old maid couldn’t possibly be as
dreadful as being married to an Uncle Wellington or an Uncle Benjamin,
or even an Uncle Herbert. What hurt her was that she had never had a
chance to be anything but an old maid. No man had ever desired her.

The tears came into her eyes as she lay there alone in the faintly
greying darkness. She dared not let herself cry as hard as she wanted
to, for two reasons. She was afraid that crying might bring on another
attack of that pain around the heart. She had had a spell of it after
she had got into bed—rather worse than any she had had yet. And she was
afraid her mother would notice her red eyes at breakfast and keep at
her with minute, persistent, mosquito-like questions regarding the
cause thereof.

“Suppose,” thought Valancy with a ghastly grin, “I answered with the
plain truth, ‘I am crying because I cannot get married.’ How horrified
Mother would be—though she is ashamed every day of her life of her old
maid daughter.”

But of course appearances should be kept up. “It is not,” Valancy could
hear her mother’s prim, dictatorial voice asserting, “it is not
_maidenly_ to think about _men_.”

The thought of her mother’s expression made Valancy laugh—for she had a
sense of humour nobody in her clan suspected. For that matter, there
were a good many things about Valancy that nobody suspected. But her
laughter was very superficial and presently she lay there, a huddled,
futile little figure, listening to the rain pouring down outside and
watching, with a sick distaste, the chill, merciless light creeping
into her ugly, sordid room.

She knew the ugliness of that room by heart—knew it and hated it. The
yellow-painted floor, with one hideous, “hooked” rug by the bed, with a
grotesque, “hooked” dog on it, always grinning at her when she awoke;
the faded, dark-red paper; the ceiling discoloured by old leaks and
crossed by cracks; the narrow, pinched little washstand; the
brown-paper lambrequin with purple roses on it; the spotted old
looking-glass with the crack across it, propped up on the inadequate
dressing-table; the jar of ancient potpourri made by her mother in her
mythical honeymoon; the shell-covered box, with one burst corner, which
Cousin Stickles had made in her equally mythical girlhood; the beaded
pincushion with half its bead fringe gone; the one stiff, yellow chair;
the faded old motto, “Gone but not forgotten,” worked in coloured yarns
about Great-grandmother Stirling’s grim old face; the old photographs
of ancient relatives long banished from the rooms below. There were
only two pictures that were not of relatives. One, an old chromo of a
puppy sitting on a rainy doorstep. That picture always made Valancy
unhappy. That forlorn little dog crouched on the doorstep in the
driving rain! Why didn’t _some one_ open the door and let him in? The
other picture was a faded, passe-partouted engraving of Queen Louise
coming down a stairway, which Aunt Wellington had lavishly given her on
her tenth birthday. For nineteen years she had looked at it and hated
it, beautiful, smug, self-satisfied Queen Louise. But she never dared
destroy it or remove it. Mother and Cousin Stickles would have been
aghast, or, as Valancy irreverently expressed it in her thoughts, would
have had a fit.

Every room in the house was ugly, of course. But downstairs appearances
were kept up somewhat. There was no money for rooms nobody ever saw.
Valancy sometimes felt that she could have done something for her room
herself, even without money, if she were permitted. But her mother had
negatived every timid suggestion and Valancy did not persist. Valancy
never persisted. She was afraid to. Her mother could not brook
opposition. Mrs. Stirling would sulk for days if offended, with the
airs of an insulted duchess.

The only thing Valancy liked about her room was that she could be alone
there at night to cry if she wanted to.

But, after all, what did it matter if a room, which you used for
nothing except sleeping and dressing in, were ugly? Valancy was never
permitted to stay alone in her room for any other purpose. People who
wanted to be alone, so Mrs. Frederick Stirling and Cousin Stickles
believed, could only want to be alone for some sinister purpose. But
her room in the Blue Castle was everything a room should be.

Valancy, so cowed and subdued and overridden and snubbed in real life,
was wont to let herself go rather splendidly in her day-dreams. Nobody
in the Stirling clan, or its ramifications, suspected this, least of
all her mother and Cousin Stickles. They never knew that Valancy had
two homes—the ugly red brick box of a home, on Elm Street, and the Blue
Castle in Spain. Valancy had lived spiritually in the Blue Castle ever
since she could remember. She had been a very tiny child when she found
herself possessed of it. Always, when she shut her eyes, she could see
it plainly, with its turrets and banners on the pine-clad mountain
height, wrapped in its faint, blue loveliness, against the sunset skies
of a fair and unknown land. Everything wonderful and beautiful was in
that castle. Jewels that queens might have worn; robes of moonlight and
fire; couches of roses and gold; long flights of shallow marble steps,
with great, white urns, and with slender, mist-clad maidens going up
and down them; courts, marble-pillared, where shimmering fountains fell
and nightingales sang among the myrtles; halls of mirrors that
reflected only handsome knights and lovely women—herself the loveliest
of all, for whose glance men died. All that supported her through the
boredom of her days was the hope of going on a dream spree at night.
Most, if not all, of the Stirlings would have died of horror if they
had known half the things Valancy did in her Blue Castle.

For one thing she had quite a few lovers in it. Oh, only one at a time.
One who wooed her with all the romantic ardour of the age of chivalry
and won her after long devotion and many deeds of derring-do, and was
wedded to her with pomp and circumstance in the great, banner-hung
chapel of the Blue Castle.`.trim();

    const modal = (
        <div
            className="fixed inset-0 z-[9999] flex items-center justify-center p-6"
            aria-modal="true"
            role="dialog"
        >
            {/* overlay (semi-transparent) */}
            <div
                className="absolute inset-0 bg-black/60"
                onClick={onClose}
                data-testid="modal-overlay"
            />

            {/* modal box
                - single max-height on wrapper so it never touches top/bottom
                - use flex-col so image is fixed height and content uses remaining space
                - content uses flex-1 + overflow-auto so it can scroll fully
            */}
            <div
                className="relative z-10 w-full max-w-[calc(100vw-24rem)] mx-auto bg-white rounded-lg shadow-xl overflow-hidden max-h-[calc(100vh-6rem)] flex flex-col"
                onClick={(e) => e.stopPropagation()} 
                role="document"
            >
            <div
                className="w-full bg-cover bg-center shrink-0"
                style={{
                    backgroundImage: `url(${cover ?? "/images/cover-placeholder.jpg"})`,
                    height: isShrunk ? `${SHRUNK_HEADER_PX}px` : `${INITIAL_HEADER_PX}px`,
                    transition: "height 320ms ease"
                }}
            />

            {/* make the content scrollable when it's too tall */}
            <div ref={scrollRef} className={`book-popup-scroll scrollbar-fade ${showScroll ? 'show-scroll' : 'hide-scroll'}`}>
                <h2 className="lg:text-4xl md:text-3xl font-bold text-gray-900 mb-6 text-center">{title}</h2>

                {renderJustifiedText(rawText)}

                <div className="flex justify-center">
                <button
                    onClick={onClose}
                    className="inline-flex items-center px-4 py-2 bg-violet-600 text-white rounded hover:bg-violet-700"
                >
                    Close
                </button>
                </div>
            </div>
            </div>
        </div>
    );

    if (typeof document === "undefined") return null;
    return createPortal(modal, document.body);
}