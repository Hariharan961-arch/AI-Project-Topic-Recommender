import numpy as np
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.preprocessing import TextPreprocessor


class ProjectTopicRecommender:

    def __init__(
        self,
        dataset_path="data/projects.csv"
    ):
        """
        Initialize the recommendation system.
        """

        # ---------------------------------------------
        # LOAD DATASET
        # ---------------------------------------------

        self.projects = pd.read_csv(
            dataset_path
        )

        # ---------------------------------------------
        # CHECK REQUIRED COLUMNS
        # ---------------------------------------------

        required_columns = [
            "title",
            "domain",
            "description",
            "tech_stack",
            "difficulty",
            "duration"
        ]

        missing_columns = [
            column
            for column in required_columns
            if column not in self.projects.columns
        ]

        if missing_columns:

            raise ValueError(
                "Missing columns in projects.csv: "
                + ", ".join(missing_columns)
            )

        # ---------------------------------------------
        # NLP PREPROCESSOR
        # ---------------------------------------------

        self.processor = TextPreprocessor()

        # ---------------------------------------------
        # HANDLE MISSING DATA
        # ---------------------------------------------

        for column in required_columns:

            self.projects[column] = (
                self.projects[column]
                .fillna("")
                .astype(str)
            )

        # ---------------------------------------------
        # CREATE INTEREST TEXT
        # ---------------------------------------------

        self.projects["interest_text"] = (
            self.projects["title"]
            + " "
            + self.projects["domain"]
            + " "
            + self.projects["description"]
        )

        # ---------------------------------------------
        # CREATE SKILL TEXT
        # ---------------------------------------------

        self.projects["skill_text"] = (
            self.projects["tech_stack"]
        )

        # ---------------------------------------------
        # CLEAN TEXT
        # ---------------------------------------------

        self.projects[
            "clean_interest_text"
        ] = (
            self.projects[
                "interest_text"
            ].apply(
                self.processor.clean_text
            )
        )

        self.projects[
            "clean_skill_text"
        ] = (
            self.projects[
                "skill_text"
            ].apply(
                self.processor.clean_text
            )
        )

        # ---------------------------------------------
        # TF-IDF VECTORIZERS
        # ---------------------------------------------

        self.interest_vectorizer = (
            TfidfVectorizer(
                max_features=1000
            )
        )

        self.skill_vectorizer = (
            TfidfVectorizer(
                max_features=500
            )
        )

        # ---------------------------------------------
        # CREATE PROJECT VECTORS
        # ---------------------------------------------

        self.interest_vectors = (
            self.interest_vectorizer
            .fit_transform(
                self.projects[
                    "clean_interest_text"
                ]
            )
        )

        self.skill_vectors = (
            self.skill_vectorizer
            .fit_transform(
                self.projects[
                    "clean_skill_text"
                ]
            )
        )

    # =================================================
    # CREATE STUDENT PROFILE
    # =================================================

    def create_student_profile(
        self,
        interests,
        skills,
        experience_level
    ):

        return {
            "interests": " ".join(
                interests
            ),
            "skills": " ".join(
                skills
            ),
            "experience": experience_level
        }

    # =================================================
    # EXPERIENCE MATCHING
    # =================================================

    def calculate_experience_score(
        self,
        student_level,
        project_level
    ):
        """
        Calculate compatibility between
        student experience and project difficulty.
        """

        levels = {
            "beginner": 1,
            "intermediate": 2,
            "advanced": 3
        }

        student_value = levels.get(
            student_level.lower(),
            2
        )

        project_value = levels.get(
            project_level.lower(),
            2
        )

        difference = abs(
            student_value -
            project_value
        )

        if difference == 0:
            return 1.0

        elif difference == 1:
            return 0.7

        else:
            return 0.4

    # =================================================
    # MAIN RECOMMENDATION ENGINE
    # =================================================

    def recommend(
        self,
        interests,
        skills,
        experience_level
    ):
        """
        Generate recommendations for a student.
        """

        # ---------------------------------------------
        # CREATE PROFILE
        # ---------------------------------------------

        profile = (
            self.create_student_profile(
                interests,
                skills,
                experience_level
            )
        )

        # ---------------------------------------------
        # CLEAN STUDENT INTERESTS
        # ---------------------------------------------

        clean_interests = (
            self.processor.clean_text(
                profile["interests"]
            )
        )

        # ---------------------------------------------
        # CLEAN STUDENT SKILLS
        # ---------------------------------------------

        clean_skills = (
            self.processor.clean_text(
                profile["skills"]
            )
        )

        # ---------------------------------------------
        # STUDENT INTEREST VECTOR
        # ---------------------------------------------

        interest_vector = (
            self.interest_vectorizer
            .transform(
                [clean_interests]
            )
        )

        # ---------------------------------------------
        # STUDENT SKILL VECTOR
        # ---------------------------------------------

        skill_vector = (
            self.skill_vectorizer
            .transform(
                [clean_skills]
            )
        )

        # ---------------------------------------------
        # COSINE SIMILARITY
        # ---------------------------------------------

        interest_similarity = (
            cosine_similarity(
                interest_vector,
                self.interest_vectors
            )[0]
        )

        skill_similarity = (
            cosine_similarity(
                skill_vector,
                self.skill_vectors
            )[0]
        )

        # ---------------------------------------------
        # EXPERIENCE SCORES
        # ---------------------------------------------

        experience_scores = []

        for project_level in (
            self.projects[
                "difficulty"
            ]
        ):

            score = (
                self.calculate_experience_score(
                    experience_level,
                    project_level
                )
            )

            experience_scores.append(
                score
            )

        # ---------------------------------------------
        # IMPORTANT FIX
        # ---------------------------------------------
        # Convert Python list into NumPy array
        # so decimal multiplication works correctly.

        experience_scores = np.array(
            experience_scores,
            dtype=float
        )

        # ---------------------------------------------
        # WEIGHTED FINAL SCORE
        # ---------------------------------------------

        final_scores = (
            0.45 * interest_similarity
            +
            0.45 * skill_similarity
            +
            0.10 * experience_scores
        )

        # ---------------------------------------------
        # CREATE RESULTS
        # ---------------------------------------------

        results = self.projects.copy()

        results[
            "interest_score"
        ] = interest_similarity

        results[
            "skill_score"
        ] = skill_similarity

        results[
            "experience_score"
        ] = experience_scores

        results[
            "similarity_score"
        ] = final_scores

        # ---------------------------------------------
        # SORT BY FINAL SCORE
        # ---------------------------------------------

        results = results.sort_values(
            by="similarity_score",
            ascending=False
        ).reset_index(
            drop=True
        )

        return results

    # =================================================
    # FILTER BY DIFFICULTY
    # =================================================

    def filter_by_difficulty(
        self,
        recommendations,
        difficulty
    ):

        if not difficulty:
            return recommendations

        return recommendations[
            recommendations[
                "difficulty"
            ].str.lower()
            == difficulty.lower()
        ]

    # =================================================
    # FILTER BY DOMAIN
    # =================================================

    def filter_by_domain(
        self,
        recommendations,
        domain
    ):

        if not domain:
            return recommendations

        return recommendations[
            recommendations[
                "domain"
            ].str.lower()
            == domain.lower()
        ]

    # =================================================
    # FILTERED RECOMMENDATIONS
    # =================================================

    def get_filtered_recommendations(
        self,
        interests,
        skills,
        experience_level,
        difficulty=None,
        domain=None,
        top_n=5
    ):
        """
        Generate recommendations,
        apply filters,
        then return Top-N.
        """

        # Calculate scores for ALL projects
        results = self.recommend(
            interests,
            skills,
            experience_level
        )

        # ---------------------------------------------
        # DIFFICULTY FILTER
        # ---------------------------------------------

        if difficulty:

            results = (
                self.filter_by_difficulty(
                    results,
                    difficulty
                )
            )

        # ---------------------------------------------
        # DOMAIN FILTER
        # ---------------------------------------------

        if domain:

            results = (
                self.filter_by_domain(
                    results,
                    domain
                )
            )

        # ---------------------------------------------
        # TOP N
        # ---------------------------------------------

        return results.head(
            int(top_n)
        )

    # =================================================
    # GENERATE EXPLANATION
    # =================================================

    def generate_explanation(
        self,
        interests,
        skills,
        experience_level,
        project
    ):
        """
        Explain why a project was recommended.
        """

        project_text = (
            str(project["title"])
            + " "
            + str(project["domain"])
            + " "
            + str(project["description"])
            + " "
            + str(project["tech_stack"])
        ).lower()

        # ---------------------------------------------
        # MATCHED INTERESTS
        # ---------------------------------------------

        matched_interests = []

        for interest in interests:

            if (
                str(interest).lower()
                in project_text
            ):

                matched_interests.append(
                    interest
                )

        # ---------------------------------------------
        # MATCHED SKILLS
        # ---------------------------------------------

        matched_skills = []

        for skill in skills:

            if (
                str(skill).lower()
                in project_text
            ):

                matched_skills.append(
                    skill
                )

        reasons = []

        # ---------------------------------------------
        # INTEREST REASON
        # ---------------------------------------------

        if matched_interests:

            reasons.append(
                "Matches interests: "
                + ", ".join(
                    matched_interests
                )
            )

        # ---------------------------------------------
        # SKILL REASON
        # ---------------------------------------------

        if matched_skills:

            reasons.append(
                "Matches skills: "
                + ", ".join(
                    matched_skills
                )
            )

        # ---------------------------------------------
        # EXPERIENCE REASON
        # ---------------------------------------------

        if (
            experience_level.lower()
            ==
            str(
                project["difficulty"]
            ).lower()
        ):

            reasons.append(
                "Difficulty matches your "
                "experience level"
            )

        # ---------------------------------------------
        # FALLBACK
        # ---------------------------------------------

        if not reasons:

            reasons.append(
                "Recommended based on "
                "overall profile similarity"
            )

        return reasons


# =====================================================
# TERMINAL TEST
# =====================================================

if __name__ == "__main__":

    recommender = (
        ProjectTopicRecommender()
    )

    interests = [
        "NLP",
        "Artificial Intelligence",
        "Healthcare"
    ]

    skills = [
        "Python",
        "Machine Learning",
        "Transformers"
    ]

    experience = "Intermediate"

    recommendations = (
        recommender
        .get_filtered_recommendations(
            interests=interests,
            skills=skills,
            experience_level=experience,
            top_n=5
        )
    )

    print()
    print("=" * 70)
    print(
        "🤖 AI PROJECT TOPIC RECOMMENDER"
    )
    print("=" * 70)

    print()
    print("🎯 TOP RECOMMENDATIONS")
    print("-" * 70)

    for rank, (_, project) in enumerate(
        recommendations.iterrows(),
        start=1
    ):

        print()
        print(
            f"{rank}. "
            f"{project['title']}"
        )

        print(
            f"   📂 Domain: "
            f"{project['domain']}"
        )

        print(
            f"   ⚡ Difficulty: "
            f"{project['difficulty']}"
        )

        print(
            f"   ⏱️ Duration: "
            f"{project['duration']}"
        )

        print(
            f"   🔧 Technology: "
            f"{project['tech_stack']}"
        )

        print(
            f"   🎯 Interest Match: "
            f"{project['interest_score'] * 100:.1f}%"
        )

        print(
            f"   🛠️ Skill Match: "
            f"{project['skill_score'] * 100:.1f}%"
        )

        print(
            f"   📚 Experience Match: "
            f"{project['experience_score'] * 100:.1f}%"
        )

        print(
            f"   ⭐ FINAL MATCH: "
            f"{project['similarity_score'] * 100:.1f}%"
        )

        reasons = (
            recommender
            .generate_explanation(
                interests,
                skills,
                experience,
                project
            )
        )

        print(
            "   💡 Why recommended?"
        )

        for reason in reasons:

            print(
                f"      • {reason}"
            )