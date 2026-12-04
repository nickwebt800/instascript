"""HIDE-R37: embedded fictional HTML, no files/network/audio input.
Checks file contents and Python HTML parsing, NOT browser rendering or anonymity.
"""
import json
from html.parser import HTMLParser

MARKER = "FICTIONAL-CEDAR-37"
class BodyText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.chunks = []
    def handle_data(self, data):
        self.chunks.append(data)
def text(s):
    p = BodyText(); p.feed(s); return "".join(p.chunks)

def run():
    cases = {
        "css_hidden": '<p>Research note.</p><span style="display:none">'+MARKER+'</span>',
        "html_hidden": '<p>Research note.</p><span hidden>'+MARKER+'</span>',
        "removed_control": '<p>Research note.</p><span>[identifier removed]</span>',
        "comment_only": '<p>Research note.</p><!-- '+MARKER+' -->',
        "attribute_only": '<p data-original="'+MARKER+'">Research note.</p>',
        "entity_encoded": '<p>Research note.</p><span hidden>&#70;ICTIONAL-CEDAR-37</span>',
        "indirect_detail_control": '<p>[identifier removed] works at the only violet observatory.</p>'
    }
    observations = {k: {"raw_marker_present": MARKER in s,
                        "parsed_text_marker_present": MARKER in text(s),
                        "source": s,
                        "parsed_text": text(s),
                        "disclosure_review": "pending"}
                    for k, s in cases.items()}
    checks = {
        "css_hidden_marker_in_bytes": observations["css_hidden"]["raw_marker_present"],
        "css_hidden_marker_in_parser": observations["css_hidden"]["parsed_text_marker_present"],
        "html_hidden_marker_in_bytes": observations["html_hidden"]["raw_marker_present"],
        "html_hidden_marker_in_parser": observations["html_hidden"]["parsed_text_marker_present"],
        "removed_control_no_raw_marker": not observations["removed_control"]["raw_marker_present"],
        "removed_control_no_parsed_marker": not observations["removed_control"]["parsed_text_marker_present"],
        "comment_raw_marker_present": observations["comment_only"]["raw_marker_present"],
        "comment_not_body_text": not observations["comment_only"]["parsed_text_marker_present"],
        "attribute_raw_marker_present": observations["attribute_only"]["raw_marker_present"],
        "attribute_not_body_text": not observations["attribute_only"]["parsed_text_marker_present"],
        "encoded_raw_exact_search_misses": not observations["entity_encoded"]["raw_marker_present"],
        "encoded_parser_recovers_marker": observations["entity_encoded"]["parsed_text_marker_present"],
        "indirect_detail_retained": "only violet observatory" in observations["indirect_detail_control"]["parsed_text"],
        "all_disclosure_reviews_pending": all(o["disclosure_review"]=="pending" for o in observations.values()),
        "seven_distinct_sources": len(set(o["source"] for o in observations.values()))==7,
        "css_and_attribute_have_same_parsed_text": observations["css_hidden"]["parsed_text"]==observations["html_hidden"]["parsed_text"]
    }
    assert all(checks.values()), checks
    return {"fixture":"HIDE-R37", "scope":"Authored HTML bytes and standard-library parsing only; no browser rendering, real participant, audio, export software, or anonymity evaluation", "cases":observations, "checks":checks, "assertions":len(checks)}
if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
