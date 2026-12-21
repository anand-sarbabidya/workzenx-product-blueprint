# Segment and operating-model relevance classification rules

Date: 2026-12-21

These rules govern [segment_category_relevance.csv](../data/segment_category_relevance.csv).

| Class | Meaning | Minimum evidence |
| --- | --- | --- |
| Essential | Examined evidence shows the category is required for the segment or model to perform its defining operation | Direct source tying the capability to that segment or model. No Essential rows were assigned in this batch because examined sources did not use that strength of requirement language. |
| Commonly required | Sources associate the category with typical operation of the segment or model, without proving universality | Official, textbook, or consistent category-and-segment evidence |
| Specialized | A documented characteristic creates a distinct functional need | Source describing the distinguishing characteristic |
| Optional | The category may apply, but the segment definition does not make it characteristic | Definition or limited association |
| Not applicable | The segment or model does not perform the function the category addresses | Segment definition or inclusion boundary |
| Insufficient evidence | The class cannot be assigned from examined sources | Default when evidence is missing |

Rules applied in this batch:

- Do not assume every segment requires every category.
- Do not upgrade a vendor blog to Essential.
- Cross-industry rows may mark hospitality-specific categories Not applicable when the research is bounded to standalone horizontal products.
- Operating-model rows stay Insufficient evidence when the model changes configuration or purchasing without proving category necessity.
- Relevance rows are provisional research classifications, not finalized workzenX requirements.
