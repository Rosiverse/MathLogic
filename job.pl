% sector requirements: each sector has required skills
sector_requirements(frontend, [html, css, javascript, react]).
sector_requirements(backend, [python, java, sql, api]).
sector_requirements(database, [sql, oracle, mysql, nosql]).
sector_requirements(api, [rest, soap, json, http]).
sector_requirements(fullstack, [html, css, javascript, python, sql]).
sector_requirements(programming, [cplusplus, java, python, algorithms]).

required_experience(1).  % minimum years required

% count matched skills
count_matching_skills([], _, 0).
count_matching_skills([H|T], CandidateSkills, Count) :-
    member(H, CandidateSkills),
    count_matching_skills(T, CandidateSkills, Count1),
    Count is Count1 + 1.
count_matching_skills([H|T], CandidateSkills, Count) :-
    \+ member(H, CandidateSkills),
    count_matching_skills(T, CandidateSkills, Count).

% minimum match threshold (e.g., 2 skills)
minimum_match_threshold(2).

% skill match check with threshold
has_minimum_skills(Sector, CandidateSkills) :-
    sector_requirements(Sector, RequiredSkills),
    count_matching_skills(RequiredSkills, CandidateSkills, Count),
    minimum_match_threshold(Threshold),
    Count >= Threshold.

% calculate total possible skills for sector
total_required_skills(Sector, Total) :-
    sector_requirements(Sector, Skills),
    length(Skills, Total).

% calculate skill match percentage (for suggestions/ranking)
skill_match_percentage(Sector, CandidateSkills, Percentage) :-
    sector_requirements(Sector, RequiredSkills),
    count_matching_skills(RequiredSkills, CandidateSkills, MatchCount),
    length(RequiredSkills, Total),
    Percentage is (MatchCount / Total) * 100.

% experience check
meets_experience(Years) :-
    required_experience(Min),
    Years >= Min.

% final eligibility rule combining threshold skills and experience check
eligible_candidate(Name, Experience, Skills, Sector) :-
    meets_experience(Experience),
    has_minimum_skills(Sector, Skills).
