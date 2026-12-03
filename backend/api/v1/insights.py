from django.db.models import Avg, Count, Q
from drf_spectacular.utils import extend_schema
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from peeldb.models import City, JobPost, Skill


class MarketInsightsView(APIView):
    """Aggregated hiring demand, top skills, and INR salary insights across live jobs."""

    permission_classes = [AllowAny]

    @extend_schema(
        summary="Get Indian tech hiring & salary market insights",
        tags=["Market Insights"],
    )
    def get(self, request):
        live_jobs = JobPost.objects.filter(status="Live")

        top_cities = list(
            City.objects.filter(locations__status="Live")
            .annotate(open_roles=Count("locations", distinct=True))
            .order_by("-open_roles", "name")
            .values("name", "slug", "open_roles")[:8]
        )

        top_skills = list(
            Skill.objects.filter(jobpost__status="Live")
            .annotate(demand_count=Count("jobpost", distinct=True))
            .order_by("-demand_count", "name")
            .values("name", "slug", "demand_count")[:10]
        )

        salary_stats = live_jobs.filter(min_salary__gt=0, max_salary__gt=0).aggregate(
            avg_min_inr=Avg("min_salary"),
            avg_max_inr=Avg("max_salary"),
        )

        return Response(
            {
                "currency": "INR",
                "total_live_jobs": live_jobs.count(),
                "fresher_jobs": live_jobs.filter(Q(fresher=True) | Q(min_year=0)).count(),
                "compensation_summary": {
                    "average_min_annual_inr": round(salary_stats["avg_min_inr"] or 0),
                    "average_max_annual_inr": round(salary_stats["avg_max_inr"] or 0),
                },
                "top_hiring_cities": top_cities,
                "in_demand_skills": top_skills,
            }
        )
