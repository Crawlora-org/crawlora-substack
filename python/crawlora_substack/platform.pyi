from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelSubstackUserSearchResponseDoc = TypedDict('ModelSubstackUserSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackUserSearchResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackUserSearchResult = TypedDict('ModelSubstackUserSearchResult', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'users': NotRequired[list[ModelSubstackUser]],
}, total=False)

ModelSubstackUser = TypedDict('ModelSubstackUser', {
    'bestseller_tier': NotRequired[int],
    'bio': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'handle': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'photo_url': NotRequired[str],
    'profile_set_up_at': NotRequired[str],
    'publications': NotRequired[list[ModelSubstackUserPublication]],
    'slug': NotRequired[str],
    'subscribers': NotRequired[ModelSubstackSubscriberCounts],
    'subscriptions': NotRequired[list[ModelSubstackUserSubscription]],
    'url': NotRequired[str],
}, total=False)

ModelSubstackUserSubscription = TypedDict('ModelSubstackUserSubscription', {
    'is_founding': NotRequired[bool],
    'membership_state': NotRequired[str],
    'publication_id': NotRequired[int],
    'publication_name': NotRequired[str],
    'subdomain': NotRequired[str],
}, total=False)

ModelSubstackSubscriberCounts = TypedDict('ModelSubstackSubscriberCounts', {
    'follower_count': NotRequired[int],
    'paid_rough': NotRequired[str],
    'paid_rough_int': NotRequired[int],
    'paid_tier': NotRequired[int],
    'total': NotRequired[int],
    'total_display': NotRequired[str],
    'total_hidden': NotRequired[bool],
    'total_rough': NotRequired[str],
}, total=False)

ModelSubstackUserPublication = TypedDict('ModelSubstackUserPublication', {
    'custom_domain': NotRequired[str],
    'id': NotRequired[int],
    'is_primary': NotRequired[bool],
    'name': NotRequired[str],
    'role': NotRequired[str],
    'subdomain': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSubstackUserConnectionsResponseDoc = TypedDict('ModelSubstackUserConnectionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackUserConnectionsResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackUserConnectionsResult = TypedDict('ModelSubstackUserConnectionsResult', {
    'extras': NotRequired[dict[str, Any]],
    'list': NotRequired[str],
    'name': NotRequired[str],
    'user_id': NotRequired[int],
    'users': NotRequired[list[ModelSubstackUser]],
}, total=False)

ModelSubstackUserActivityResponseDoc = TypedDict('ModelSubstackUserActivityResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackUserActivityResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackUserActivityResult = TypedDict('ModelSubstackUserActivityResult', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelSubstackUserActivityItem]],
    'next_cursor': NotRequired[str],
    'types': NotRequired[list[str]],
    'user_id': NotRequired[int],
}, total=False)

ModelSubstackUserActivityItem = TypedDict('ModelSubstackUserActivityItem', {
    'kind': NotRequired[str],
    'note': NotRequired[ModelSubstackNote],
    'post': NotRequired[ModelSubstackPost],
    'timestamp': NotRequired[str],
}, total=False)

ModelSubstackPost = TypedDict('ModelSubstackPost', {
    'audience': NotRequired[str],
    'comment_count': NotRequired[int],
    'cover_image_url': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'paywalled': NotRequired[bool],
    'published_at': NotRequired[str],
    'reaction_count': NotRequired[int],
    'slug': NotRequired[str],
    'subtitle': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSubstackNote = TypedDict('ModelSubstackNote', {
    'attached_post': NotRequired[ModelSubstackNotePost],
    'author_bestseller_tier': NotRequired[int],
    'author_handle': NotRequired[str],
    'author_id': NotRequired[int],
    'author_name': NotRequired[str],
    'author_photo_url': NotRequired[str],
    'author_url': NotRequired[str],
    'body': NotRequired[str],
    'edited_at': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'is_ai_generated': NotRequired[bool],
    'language': NotRequired[str],
    'published_at': NotRequired[str],
    'reaction_count': NotRequired[int],
    'reactions': NotRequired[dict[str, int]],
    'reply_count': NotRequired[int],
    'restack_count': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelSubstackNotePost = TypedDict('ModelSubstackNotePost', {
    'id': NotRequired[int],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSubstackUserResponseDoc = TypedDict('ModelSubstackUserResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackUser],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackSearchResponseDoc = TypedDict('ModelSubstackSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackSearchResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackSearchResult = TypedDict('ModelSubstackSearchResult', {
    'extras': NotRequired[dict[str, Any]],
    'focused_posts': NotRequired[list[ModelSubstackPost]],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'posts': NotRequired[list[ModelSubstackPost]],
    'publications': NotRequired[list[ModelSubstackPublicationListItem]],
    'query': NotRequired[str],
}, total=False)

ModelSubstackPublicationListItem = TypedDict('ModelSubstackPublicationListItem', {
    'author_handle': NotRequired[str],
    'author_id': NotRequired[int],
    'author_name': NotRequired[str],
    'custom_domain': NotRequired[str],
    'explicit': NotRequired[bool],
    'extras': NotRequired[dict[str, Any]],
    'hero_text': NotRequired[str],
    'id': NotRequired[int],
    'language': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'payments_enabled': NotRequired[bool],
    'subdomain': NotRequired[str],
    'subscribers': NotRequired[ModelSubstackSubscriberCounts],
    'subscription': NotRequired[ModelSubstackSubscription],
    'url': NotRequired[str],
}, total=False)

ModelSubstackSubscription = TypedDict('ModelSubstackSubscription', {
    'annual_disabled': NotRequired[bool],
    'app_store_plans': NotRequired[list[ModelSubstackAppStorePlan]],
    'founding_benefits': NotRequired[list[str]],
    'founding_plan_name': NotRequired[str],
    'free_benefits': NotRequired[list[str]],
    'free_trial_enabled': NotRequired[bool],
    'group_discount_percent': NotRequired[float],
    'monthly_disabled': NotRequired[bool],
    'paid_benefits': NotRequired[list[str]],
    'payments_state': NotRequired[str],
    'plans': NotRequired[list[ModelSubstackSubscriptionPlan]],
    'pledges_enabled': NotRequired[bool],
}, total=False)

ModelSubstackSubscriptionPlan = TypedDict('ModelSubstackSubscriptionPlan', {
    'active': NotRequired[bool],
    'amount_cents': NotRequired[int],
    'currencies': NotRequired[list[ModelSubstackPlanCurrency]],
    'currency': NotRequired[str],
    'id': NotRequired[str],
    'interval': NotRequired[str],
    'interval_count': NotRequired[int],
    'kind': NotRequired[str],
    'nickname': NotRequired[str],
    'trial_period_days': NotRequired[int],
}, total=False)

ModelSubstackPlanCurrency = TypedDict('ModelSubstackPlanCurrency', {
    'amount_cents': NotRequired[int],
    'currency': NotRequired[str],
}, total=False)

ModelSubstackAppStorePlan = TypedDict('ModelSubstackAppStorePlan', {
    'active': NotRequired[bool],
    'amount_cents': NotRequired[int],
    'currency': NotRequired[str],
    'display_name': NotRequired[str],
    'display_price': NotRequired[str],
    'is_founding': NotRequired[bool],
    'period': NotRequired[str],
    'sku': NotRequired[str],
}, total=False)

ModelSubstackRecommendationsResponseDoc = TypedDict('ModelSubstackRecommendationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackRecommendationsResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackRecommendationsResult = TypedDict('ModelSubstackRecommendationsResult', {
    'publication_id': NotRequired[int],
    'recommendations': NotRequired[list[ModelSubstackPublicationListItem]],
}, total=False)

ModelSubstackPostsResponseDoc = TypedDict('ModelSubstackPostsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackPostsResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackPostsResult = TypedDict('ModelSubstackPostsResult', {
    'extras': NotRequired[dict[str, Any]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'posts': NotRequired[list[ModelSubstackPost]],
    'publication': NotRequired[str],
    'search': NotRequired[str],
    'sort': NotRequired[str],
}, total=False)

ModelSubstackContributorsResponseDoc = TypedDict('ModelSubstackContributorsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackContributorsResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackContributorsResult = TypedDict('ModelSubstackContributorsResult', {
    'contributors': NotRequired[list[ModelSubstackContributor]],
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'publication': NotRequired[str],
}, total=False)

ModelSubstackContributor = TypedDict('ModelSubstackContributor', {
    'bestseller_tier': NotRequired[int],
    'bio': NotRequired[str],
    'handle': NotRequired[str],
    'id': NotRequired[int],
    'is_byline_only': NotRequired[bool],
    'name': NotRequired[str],
    'photo_url': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSubstackPublicationResponseDoc = TypedDict('ModelSubstackPublicationResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackPublication],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackPublication = TypedDict('ModelSubstackPublication', {
    'author_id': NotRequired[int],
    'copyright': NotRequired[str],
    'custom_domain': NotRequired[str],
    'explicit': NotRequired[bool],
    'extras': NotRequired[dict[str, Any]],
    'hero_text': NotRequired[str],
    'id': NotRequired[int],
    'invite_only': NotRequired[bool],
    'language': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'subdomain': NotRequired[str],
    'subscribers': NotRequired[ModelSubstackSubscriberCounts],
    'subscription': NotRequired[ModelSubstackSubscription],
    'url': NotRequired[str],
}, total=False)

ModelSubstackPostResponseDoc = TypedDict('ModelSubstackPostResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackPostDetail],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackPostDetail = TypedDict('ModelSubstackPostDetail', {
    'audience': NotRequired[str],
    'bylines': NotRequired[list[ModelSubstackPostByline]],
    'comment_count': NotRequired[int],
    'cover_image_url': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'paywalled': NotRequired[bool],
    'podcast_duration_seconds': NotRequired[int],
    'podcast_url': NotRequired[str],
    'published_at': NotRequired[str],
    'reaction_count': NotRequired[int],
    'slug': NotRequired[str],
    'subtitle': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'wordcount': NotRequired[int],
}, total=False)

ModelSubstackPostByline = TypedDict('ModelSubstackPostByline', {
    'handle': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSubstackNotesFeedTabsResponseDoc = TypedDict('ModelSubstackNotesFeedTabsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackNotesFeedTabsResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackNotesFeedTabsResult = TypedDict('ModelSubstackNotesFeedTabsResult', {
    'extras': NotRequired[dict[str, Any]],
    'surface': NotRequired[str],
    'tabs': NotRequired[list[ModelSubstackNotesFeedTab]],
}, total=False)

ModelSubstackNotesFeedTab = TypedDict('ModelSubstackNotesFeedTab', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSubstackNotesFeedResponseDoc = TypedDict('ModelSubstackNotesFeedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackNotesFeedResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackNotesFeedResult = TypedDict('ModelSubstackNotesFeedResult', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'next_cursor': NotRequired[str],
    'notes': NotRequired[list[ModelSubstackNote]],
    'tab': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSubstackNoteRestacksResponseDoc = TypedDict('ModelSubstackNoteRestacksResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackNoteRestacksResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackNoteRestacksResult = TypedDict('ModelSubstackNoteRestacksResult', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'next_cursor': NotRequired[str],
    'note_id': NotRequired[int],
    'restacks': NotRequired[list[ModelSubstackNote]],
}, total=False)

ModelSubstackNoteRepliesResponseDoc = TypedDict('ModelSubstackNoteRepliesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackNoteRepliesResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackNoteRepliesResult = TypedDict('ModelSubstackNoteRepliesResult', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'more_count': NotRequired[int],
    'next_cursor': NotRequired[str],
    'note_id': NotRequired[int],
    'replies': NotRequired[list[ModelSubstackNote]],
}, total=False)

ModelSubstackNoteResponseDoc = TypedDict('ModelSubstackNoteResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackNote],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackLeaderboardResponseDoc = TypedDict('ModelSubstackLeaderboardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackLeaderboardResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackLeaderboardResult = TypedDict('ModelSubstackLeaderboardResult', {
    'category_id': NotRequired[str],
    'entries': NotRequired[list[ModelSubstackLeaderboardEntry]],
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'title': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSubstackLeaderboardEntry = TypedDict('ModelSubstackLeaderboardEntry', {
    'author': NotRequired[ModelSubstackUser],
    'publication': NotRequired[ModelSubstackPublicationListItem],
    'rank': NotRequired[int],
}, total=False)

ModelSubstackExploreResponseDoc = TypedDict('ModelSubstackExploreResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackExploreResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackExploreResult = TypedDict('ModelSubstackExploreResult', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'modules': NotRequired[list[ModelSubstackExploreModule]],
    'next_cursor': NotRequired[str],
    'tab': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSubstackExploreModule = TypedDict('ModelSubstackExploreModule', {
    'category_id': NotRequired[str],
    'category_name': NotRequired[str],
    'notes': NotRequired[list[ModelSubstackNote]],
    'posts': NotRequired[list[ModelSubstackPost]],
    'profiles': NotRequired[list[ModelSubstackUser]],
    'publications': NotRequired[list[ModelSubstackPublicationListItem]],
    'title': NotRequired[str],
    'topics': NotRequired[list[ModelSubstackExploreTopic]],
    'type': NotRequired[str],
}, total=False)

ModelSubstackExploreTopic = TypedDict('ModelSubstackExploreTopic', {
    'alternate_queries': NotRequired[list[str]],
    'category': NotRequired[str],
    'description': NotRequired[str],
    'featured': NotRequired[bool],
    'first_trending_at': NotRequired[str],
    'id': NotRequired[str],
    'query': NotRequired[str],
    'source': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSubstackCategoryResponseDoc = TypedDict('ModelSubstackCategoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackCategoryResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackCategoryResult = TypedDict('ModelSubstackCategoryResult', {
    'category_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'publications': NotRequired[list[ModelSubstackPublicationListItem]],
    'type': NotRequired[str],
}, total=False)

ModelSubstackCategoriesResponseDoc = TypedDict('ModelSubstackCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSubstackCategoriesResult],
    'msg': NotRequired[str],
}, total=False)

ModelSubstackCategoriesResult = TypedDict('ModelSubstackCategoriesResult', {
    'categories': NotRequired[list[ModelSubstackCategory]],
    'extras': NotRequired[dict[str, Any]],
}, total=False)

ModelSubstackCategory = TypedDict('ModelSubstackCategory', {
    'emoji': NotRequired[str],
    'id': NotRequired[str],
    'in_category_listing': NotRequired[bool],
    'in_leaderboard': NotRequired[bool],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

SubstackCategoriesResponse = ModelSubstackCategoriesResponseDoc
SubstackCategoriesParams = TypedDict('SubstackCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SubstackCategoryResponse = ModelSubstackCategoryResponseDoc
SubstackCategoryParams = TypedDict('SubstackCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_id': Required[str],
    'type': NotRequired[Literal['paid', 'free']],
    'page': NotRequired[int],
}, total=False)

SubstackExploreResponse = ModelSubstackExploreResponseDoc
SubstackExploreParams = TypedDict('SubstackExploreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tab': NotRequired[str],
    'type': NotRequired[Literal['base', 'secondary', 'category']],
    'cursor': NotRequired[str],
}, total=False)

SubstackLeaderboardResponse = ModelSubstackLeaderboardResponseDoc
SubstackLeaderboardParams = TypedDict('SubstackLeaderboardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_id': Required[str],
    'type': NotRequired[Literal['trending', 'paid', 'all']],
    'page': NotRequired[int],
}, total=False)

SubstackNoteResponse = ModelSubstackNoteResponseDoc
SubstackNoteParams = TypedDict('SubstackNoteParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'note_id': Required[int],
}, total=False)

SubstackNoteRepliesResponse = ModelSubstackNoteRepliesResponseDoc
SubstackNoteRepliesParams = TypedDict('SubstackNoteRepliesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'note_id': Required[int],
    'cursor': NotRequired[str],
}, total=False)

SubstackNoteRestacksResponse = ModelSubstackNoteRestacksResponseDoc
SubstackNoteRestacksParams = TypedDict('SubstackNoteRestacksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'note_id': Required[int],
    'cursor': NotRequired[str],
}, total=False)

SubstackNotesResponse = ModelSubstackNotesFeedResponseDoc
SubstackNotesParams = TypedDict('SubstackNotesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tab': NotRequired[str],
    'type': NotRequired[Literal['base', 'secondary', 'category']],
    'cursor': NotRequired[str],
}, total=False)

SubstackNotesTabsResponse = ModelSubstackNotesFeedTabsResponseDoc
SubstackNotesTabsParams = TypedDict('SubstackNotesTabsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'surface': NotRequired[Literal['feed', 'explore']],
}, total=False)

SubstackPostResponse = ModelSubstackPostResponseDoc
SubstackPostParams = TypedDict('SubstackPostParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'publication': Required[str],
    'slug': Required[str],
}, total=False)

SubstackPublicationResponse = ModelSubstackPublicationResponseDoc
SubstackPublicationParams = TypedDict('SubstackPublicationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'publication': NotRequired[str],
    'publication_id': NotRequired[int],
}, total=False)

SubstackPublicationContributorsResponse = ModelSubstackContributorsResponseDoc
SubstackPublicationContributorsParams = TypedDict('SubstackPublicationContributorsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'publication': Required[str],
    'page': NotRequired[int],
}, total=False)

SubstackPublicationPostsResponse = ModelSubstackPostsResponseDoc
SubstackPublicationPostsParams = TypedDict('SubstackPublicationPostsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'publication': Required[str],
    'search': NotRequired[str],
    'sort': NotRequired[Literal['new', 'top', 'community']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SubstackPublicationRecommendationsResponse = ModelSubstackRecommendationsResponseDoc
SubstackPublicationRecommendationsParams = TypedDict('SubstackPublicationRecommendationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'publication_id': Required[int],
}, total=False)

SubstackSearchResponse = ModelSubstackSearchResponseDoc
SubstackSearchParams = TypedDict('SubstackSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'page': NotRequired[int],
    'focus_publication_id': NotRequired[int],
    'focus_limit': NotRequired[int],
}, total=False)

SubstackUserResponse = ModelSubstackUserResponseDoc
SubstackUserParams = TypedDict('SubstackUserParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
}, total=False)

SubstackUserActivityResponse = ModelSubstackUserActivityResponseDoc
SubstackUserActivityParams = TypedDict('SubstackUserActivityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user_id': Required[int],
    'types': NotRequired[str],
    'cursor': NotRequired[str],
}, total=False)

SubstackUserConnectionsResponse = ModelSubstackUserConnectionsResponseDoc
SubstackUserConnectionsParams = TypedDict('SubstackUserConnectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user_id': Required[int],
    'list': NotRequired[Literal['followers', 'following', 'subscribers']],
}, total=False)

SubstackUserSearchResponse = ModelSubstackUserSearchResponseDoc
SubstackUserSearchParams = TypedDict('SubstackUserSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'page': NotRequired[int],
}, total=False)

class SubstackGroup:
    @overload
    def categories(self, **params: Unpack[SubstackCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[SubstackCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[SubstackCategoriesDefaultParams]) -> SubstackCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[SubstackCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[SubstackCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[SubstackCategoryDefaultParams]) -> SubstackCategoryResponse: ...
    @overload
    def explore(self, **params: Unpack[SubstackExploreStreamParams]) -> BinaryIO: ...
    @overload
    def explore(self, **params: Unpack[SubstackExploreTextResponseParams]) -> str: ...
    @overload
    def explore(self, **params: Unpack[SubstackExploreDefaultParams]) -> SubstackExploreResponse: ...
    @overload
    def leaderboard(self, **params: Unpack[SubstackLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboard(self, **params: Unpack[SubstackLeaderboardTextResponseParams]) -> str: ...
    @overload
    def leaderboard(self, **params: Unpack[SubstackLeaderboardDefaultParams]) -> SubstackLeaderboardResponse: ...
    @overload
    def note(self, **params: Unpack[SubstackNoteStreamParams]) -> BinaryIO: ...
    @overload
    def note(self, **params: Unpack[SubstackNoteTextResponseParams]) -> str: ...
    @overload
    def note(self, **params: Unpack[SubstackNoteDefaultParams]) -> SubstackNoteResponse: ...
    @overload
    def note_replies(self, **params: Unpack[SubstackNoteRepliesStreamParams]) -> BinaryIO: ...
    @overload
    def note_replies(self, **params: Unpack[SubstackNoteRepliesTextResponseParams]) -> str: ...
    @overload
    def note_replies(self, **params: Unpack[SubstackNoteRepliesDefaultParams]) -> SubstackNoteRepliesResponse: ...
    @overload
    def note_restacks(self, **params: Unpack[SubstackNoteRestacksStreamParams]) -> BinaryIO: ...
    @overload
    def note_restacks(self, **params: Unpack[SubstackNoteRestacksTextResponseParams]) -> str: ...
    @overload
    def note_restacks(self, **params: Unpack[SubstackNoteRestacksDefaultParams]) -> SubstackNoteRestacksResponse: ...
    @overload
    def notes(self, **params: Unpack[SubstackNotesStreamParams]) -> BinaryIO: ...
    @overload
    def notes(self, **params: Unpack[SubstackNotesTextResponseParams]) -> str: ...
    @overload
    def notes(self, **params: Unpack[SubstackNotesDefaultParams]) -> SubstackNotesResponse: ...
    @overload
    def notes_tabs(self, **params: Unpack[SubstackNotesTabsStreamParams]) -> BinaryIO: ...
    @overload
    def notes_tabs(self, **params: Unpack[SubstackNotesTabsTextResponseParams]) -> str: ...
    @overload
    def notes_tabs(self, **params: Unpack[SubstackNotesTabsDefaultParams]) -> SubstackNotesTabsResponse: ...
    @overload
    def post(self, **params: Unpack[SubstackPostStreamParams]) -> BinaryIO: ...
    @overload
    def post(self, **params: Unpack[SubstackPostTextResponseParams]) -> str: ...
    @overload
    def post(self, **params: Unpack[SubstackPostDefaultParams]) -> SubstackPostResponse: ...
    @overload
    def publication(self, **params: Unpack[SubstackPublicationStreamParams]) -> BinaryIO: ...
    @overload
    def publication(self, **params: Unpack[SubstackPublicationTextResponseParams]) -> str: ...
    @overload
    def publication(self, **params: Unpack[SubstackPublicationDefaultParams]) -> SubstackPublicationResponse: ...
    @overload
    def publication_contributors(self, **params: Unpack[SubstackPublicationContributorsStreamParams]) -> BinaryIO: ...
    @overload
    def publication_contributors(self, **params: Unpack[SubstackPublicationContributorsTextResponseParams]) -> str: ...
    @overload
    def publication_contributors(self, **params: Unpack[SubstackPublicationContributorsDefaultParams]) -> SubstackPublicationContributorsResponse: ...
    @overload
    def publication_posts(self, **params: Unpack[SubstackPublicationPostsStreamParams]) -> BinaryIO: ...
    @overload
    def publication_posts(self, **params: Unpack[SubstackPublicationPostsTextResponseParams]) -> str: ...
    @overload
    def publication_posts(self, **params: Unpack[SubstackPublicationPostsDefaultParams]) -> SubstackPublicationPostsResponse: ...
    @overload
    def publication_recommendations(self, **params: Unpack[SubstackPublicationRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    def publication_recommendations(self, **params: Unpack[SubstackPublicationRecommendationsTextResponseParams]) -> str: ...
    @overload
    def publication_recommendations(self, **params: Unpack[SubstackPublicationRecommendationsDefaultParams]) -> SubstackPublicationRecommendationsResponse: ...
    @overload
    def search(self, **params: Unpack[SubstackSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SubstackSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SubstackSearchDefaultParams]) -> SubstackSearchResponse: ...
    @overload
    def user(self, **params: Unpack[SubstackUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[SubstackUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[SubstackUserDefaultParams]) -> SubstackUserResponse: ...
    @overload
    def user_activity(self, **params: Unpack[SubstackUserActivityStreamParams]) -> BinaryIO: ...
    @overload
    def user_activity(self, **params: Unpack[SubstackUserActivityTextResponseParams]) -> str: ...
    @overload
    def user_activity(self, **params: Unpack[SubstackUserActivityDefaultParams]) -> SubstackUserActivityResponse: ...
    @overload
    def user_connections(self, **params: Unpack[SubstackUserConnectionsStreamParams]) -> BinaryIO: ...
    @overload
    def user_connections(self, **params: Unpack[SubstackUserConnectionsTextResponseParams]) -> str: ...
    @overload
    def user_connections(self, **params: Unpack[SubstackUserConnectionsDefaultParams]) -> SubstackUserConnectionsResponse: ...
    @overload
    def user_search(self, **params: Unpack[SubstackUserSearchStreamParams]) -> BinaryIO: ...
    @overload
    def user_search(self, **params: Unpack[SubstackUserSearchTextResponseParams]) -> str: ...
    @overload
    def user_search(self, **params: Unpack[SubstackUserSearchDefaultParams]) -> SubstackUserSearchResponse: ...

OperationId = Literal[
    'substack-categories',
    'substack-category',
    'substack-explore',
    'substack-leaderboard',
    'substack-note',
    'substack-note-replies',
    'substack-note-restacks',
    'substack-notes',
    'substack-notes-tabs',
    'substack-post',
    'substack-publication',
    'substack-publication-contributors',
    'substack-publication-posts',
    'substack-publication-recommendations',
    'substack-search',
    'substack-user',
    'substack-user-activity',
    'substack-user-connections',
    'substack-user-search',
]

class CrawloraClient:
    substack: SubstackGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-categories'],
        params: SubstackCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-category'],
        params: SubstackCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-explore'],
        params: SubstackExploreParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackExploreResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-leaderboard'],
        params: SubstackLeaderboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackLeaderboardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-note'],
        params: SubstackNoteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackNoteResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-note-replies'],
        params: SubstackNoteRepliesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackNoteRepliesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-note-restacks'],
        params: SubstackNoteRestacksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackNoteRestacksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-notes'],
        params: SubstackNotesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackNotesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-notes-tabs'],
        params: SubstackNotesTabsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackNotesTabsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-post'],
        params: SubstackPostParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackPostResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-publication'],
        params: SubstackPublicationParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackPublicationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-publication-contributors'],
        params: SubstackPublicationContributorsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackPublicationContributorsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-publication-posts'],
        params: SubstackPublicationPostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackPublicationPostsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-publication-recommendations'],
        params: SubstackPublicationRecommendationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackPublicationRecommendationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-search'],
        params: SubstackSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-user'],
        params: SubstackUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackUserResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-user-activity'],
        params: SubstackUserActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackUserActivityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-user-connections'],
        params: SubstackUserConnectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackUserConnectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['substack-user-search'],
        params: SubstackUserSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackUserSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-categories'],
        params: SubstackCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-category'],
        params: SubstackCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-explore'],
        params: SubstackExploreParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackExploreResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-leaderboard'],
        params: SubstackLeaderboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackLeaderboardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-note'],
        params: SubstackNoteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackNoteResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-note-replies'],
        params: SubstackNoteRepliesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackNoteRepliesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-note-restacks'],
        params: SubstackNoteRestacksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackNoteRestacksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-notes'],
        params: SubstackNotesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackNotesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-notes-tabs'],
        params: SubstackNotesTabsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackNotesTabsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-post'],
        params: SubstackPostParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackPostResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-publication'],
        params: SubstackPublicationParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackPublicationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-publication-contributors'],
        params: SubstackPublicationContributorsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackPublicationContributorsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-publication-posts'],
        params: SubstackPublicationPostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackPublicationPostsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-publication-recommendations'],
        params: SubstackPublicationRecommendationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackPublicationRecommendationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-search'],
        params: SubstackSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-user'],
        params: SubstackUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackUserResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-user-activity'],
        params: SubstackUserActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackUserActivityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-user-connections'],
        params: SubstackUserConnectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackUserConnectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['substack-user-search'],
        params: SubstackUserSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SubstackUserSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class SubstackClient(CrawloraClient):
    def __enter__(self) -> SubstackClient: ...
    @overload
    def categories(self, **params: Unpack[SubstackCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[SubstackCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[SubstackCategoriesDefaultParams]) -> SubstackCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[SubstackCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[SubstackCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[SubstackCategoryDefaultParams]) -> SubstackCategoryResponse: ...
    @overload
    def explore(self, **params: Unpack[SubstackExploreStreamParams]) -> BinaryIO: ...
    @overload
    def explore(self, **params: Unpack[SubstackExploreTextResponseParams]) -> str: ...
    @overload
    def explore(self, **params: Unpack[SubstackExploreDefaultParams]) -> SubstackExploreResponse: ...
    @overload
    def leaderboard(self, **params: Unpack[SubstackLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboard(self, **params: Unpack[SubstackLeaderboardTextResponseParams]) -> str: ...
    @overload
    def leaderboard(self, **params: Unpack[SubstackLeaderboardDefaultParams]) -> SubstackLeaderboardResponse: ...
    @overload
    def note(self, **params: Unpack[SubstackNoteStreamParams]) -> BinaryIO: ...
    @overload
    def note(self, **params: Unpack[SubstackNoteTextResponseParams]) -> str: ...
    @overload
    def note(self, **params: Unpack[SubstackNoteDefaultParams]) -> SubstackNoteResponse: ...
    @overload
    def note_replies(self, **params: Unpack[SubstackNoteRepliesStreamParams]) -> BinaryIO: ...
    @overload
    def note_replies(self, **params: Unpack[SubstackNoteRepliesTextResponseParams]) -> str: ...
    @overload
    def note_replies(self, **params: Unpack[SubstackNoteRepliesDefaultParams]) -> SubstackNoteRepliesResponse: ...
    @overload
    def note_restacks(self, **params: Unpack[SubstackNoteRestacksStreamParams]) -> BinaryIO: ...
    @overload
    def note_restacks(self, **params: Unpack[SubstackNoteRestacksTextResponseParams]) -> str: ...
    @overload
    def note_restacks(self, **params: Unpack[SubstackNoteRestacksDefaultParams]) -> SubstackNoteRestacksResponse: ...
    @overload
    def notes(self, **params: Unpack[SubstackNotesStreamParams]) -> BinaryIO: ...
    @overload
    def notes(self, **params: Unpack[SubstackNotesTextResponseParams]) -> str: ...
    @overload
    def notes(self, **params: Unpack[SubstackNotesDefaultParams]) -> SubstackNotesResponse: ...
    @overload
    def notes_tabs(self, **params: Unpack[SubstackNotesTabsStreamParams]) -> BinaryIO: ...
    @overload
    def notes_tabs(self, **params: Unpack[SubstackNotesTabsTextResponseParams]) -> str: ...
    @overload
    def notes_tabs(self, **params: Unpack[SubstackNotesTabsDefaultParams]) -> SubstackNotesTabsResponse: ...
    @overload
    def post(self, **params: Unpack[SubstackPostStreamParams]) -> BinaryIO: ...
    @overload
    def post(self, **params: Unpack[SubstackPostTextResponseParams]) -> str: ...
    @overload
    def post(self, **params: Unpack[SubstackPostDefaultParams]) -> SubstackPostResponse: ...
    @overload
    def publication(self, **params: Unpack[SubstackPublicationStreamParams]) -> BinaryIO: ...
    @overload
    def publication(self, **params: Unpack[SubstackPublicationTextResponseParams]) -> str: ...
    @overload
    def publication(self, **params: Unpack[SubstackPublicationDefaultParams]) -> SubstackPublicationResponse: ...
    @overload
    def publication_contributors(self, **params: Unpack[SubstackPublicationContributorsStreamParams]) -> BinaryIO: ...
    @overload
    def publication_contributors(self, **params: Unpack[SubstackPublicationContributorsTextResponseParams]) -> str: ...
    @overload
    def publication_contributors(self, **params: Unpack[SubstackPublicationContributorsDefaultParams]) -> SubstackPublicationContributorsResponse: ...
    @overload
    def publication_posts(self, **params: Unpack[SubstackPublicationPostsStreamParams]) -> BinaryIO: ...
    @overload
    def publication_posts(self, **params: Unpack[SubstackPublicationPostsTextResponseParams]) -> str: ...
    @overload
    def publication_posts(self, **params: Unpack[SubstackPublicationPostsDefaultParams]) -> SubstackPublicationPostsResponse: ...
    @overload
    def publication_recommendations(self, **params: Unpack[SubstackPublicationRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    def publication_recommendations(self, **params: Unpack[SubstackPublicationRecommendationsTextResponseParams]) -> str: ...
    @overload
    def publication_recommendations(self, **params: Unpack[SubstackPublicationRecommendationsDefaultParams]) -> SubstackPublicationRecommendationsResponse: ...
    @overload
    def search(self, **params: Unpack[SubstackSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SubstackSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SubstackSearchDefaultParams]) -> SubstackSearchResponse: ...
    @overload
    def user(self, **params: Unpack[SubstackUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[SubstackUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[SubstackUserDefaultParams]) -> SubstackUserResponse: ...
    @overload
    def user_activity(self, **params: Unpack[SubstackUserActivityStreamParams]) -> BinaryIO: ...
    @overload
    def user_activity(self, **params: Unpack[SubstackUserActivityTextResponseParams]) -> str: ...
    @overload
    def user_activity(self, **params: Unpack[SubstackUserActivityDefaultParams]) -> SubstackUserActivityResponse: ...
    @overload
    def user_connections(self, **params: Unpack[SubstackUserConnectionsStreamParams]) -> BinaryIO: ...
    @overload
    def user_connections(self, **params: Unpack[SubstackUserConnectionsTextResponseParams]) -> str: ...
    @overload
    def user_connections(self, **params: Unpack[SubstackUserConnectionsDefaultParams]) -> SubstackUserConnectionsResponse: ...
    @overload
    def user_search(self, **params: Unpack[SubstackUserSearchStreamParams]) -> BinaryIO: ...
    @overload
    def user_search(self, **params: Unpack[SubstackUserSearchTextResponseParams]) -> str: ...
    @overload
    def user_search(self, **params: Unpack[SubstackUserSearchDefaultParams]) -> SubstackUserSearchResponse: ...

class AsyncSubstackClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSubstackClient: ...
    substack: _AsyncSubstackGroup
    @overload
    async def categories(self, **params: Unpack[SubstackCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[SubstackCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[SubstackCategoriesDefaultParams]) -> SubstackCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[SubstackCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[SubstackCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[SubstackCategoryDefaultParams]) -> SubstackCategoryResponse: ...
    @overload
    async def explore(self, **params: Unpack[SubstackExploreStreamParams]) -> BinaryIO: ...
    @overload
    async def explore(self, **params: Unpack[SubstackExploreTextResponseParams]) -> str: ...
    @overload
    async def explore(self, **params: Unpack[SubstackExploreDefaultParams]) -> SubstackExploreResponse: ...
    @overload
    async def leaderboard(self, **params: Unpack[SubstackLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboard(self, **params: Unpack[SubstackLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def leaderboard(self, **params: Unpack[SubstackLeaderboardDefaultParams]) -> SubstackLeaderboardResponse: ...
    @overload
    async def note(self, **params: Unpack[SubstackNoteStreamParams]) -> BinaryIO: ...
    @overload
    async def note(self, **params: Unpack[SubstackNoteTextResponseParams]) -> str: ...
    @overload
    async def note(self, **params: Unpack[SubstackNoteDefaultParams]) -> SubstackNoteResponse: ...
    @overload
    async def note_replies(self, **params: Unpack[SubstackNoteRepliesStreamParams]) -> BinaryIO: ...
    @overload
    async def note_replies(self, **params: Unpack[SubstackNoteRepliesTextResponseParams]) -> str: ...
    @overload
    async def note_replies(self, **params: Unpack[SubstackNoteRepliesDefaultParams]) -> SubstackNoteRepliesResponse: ...
    @overload
    async def note_restacks(self, **params: Unpack[SubstackNoteRestacksStreamParams]) -> BinaryIO: ...
    @overload
    async def note_restacks(self, **params: Unpack[SubstackNoteRestacksTextResponseParams]) -> str: ...
    @overload
    async def note_restacks(self, **params: Unpack[SubstackNoteRestacksDefaultParams]) -> SubstackNoteRestacksResponse: ...
    @overload
    async def notes(self, **params: Unpack[SubstackNotesStreamParams]) -> BinaryIO: ...
    @overload
    async def notes(self, **params: Unpack[SubstackNotesTextResponseParams]) -> str: ...
    @overload
    async def notes(self, **params: Unpack[SubstackNotesDefaultParams]) -> SubstackNotesResponse: ...
    @overload
    async def notes_tabs(self, **params: Unpack[SubstackNotesTabsStreamParams]) -> BinaryIO: ...
    @overload
    async def notes_tabs(self, **params: Unpack[SubstackNotesTabsTextResponseParams]) -> str: ...
    @overload
    async def notes_tabs(self, **params: Unpack[SubstackNotesTabsDefaultParams]) -> SubstackNotesTabsResponse: ...
    @overload
    async def post(self, **params: Unpack[SubstackPostStreamParams]) -> BinaryIO: ...
    @overload
    async def post(self, **params: Unpack[SubstackPostTextResponseParams]) -> str: ...
    @overload
    async def post(self, **params: Unpack[SubstackPostDefaultParams]) -> SubstackPostResponse: ...
    @overload
    async def publication(self, **params: Unpack[SubstackPublicationStreamParams]) -> BinaryIO: ...
    @overload
    async def publication(self, **params: Unpack[SubstackPublicationTextResponseParams]) -> str: ...
    @overload
    async def publication(self, **params: Unpack[SubstackPublicationDefaultParams]) -> SubstackPublicationResponse: ...
    @overload
    async def publication_contributors(self, **params: Unpack[SubstackPublicationContributorsStreamParams]) -> BinaryIO: ...
    @overload
    async def publication_contributors(self, **params: Unpack[SubstackPublicationContributorsTextResponseParams]) -> str: ...
    @overload
    async def publication_contributors(self, **params: Unpack[SubstackPublicationContributorsDefaultParams]) -> SubstackPublicationContributorsResponse: ...
    @overload
    async def publication_posts(self, **params: Unpack[SubstackPublicationPostsStreamParams]) -> BinaryIO: ...
    @overload
    async def publication_posts(self, **params: Unpack[SubstackPublicationPostsTextResponseParams]) -> str: ...
    @overload
    async def publication_posts(self, **params: Unpack[SubstackPublicationPostsDefaultParams]) -> SubstackPublicationPostsResponse: ...
    @overload
    async def publication_recommendations(self, **params: Unpack[SubstackPublicationRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    async def publication_recommendations(self, **params: Unpack[SubstackPublicationRecommendationsTextResponseParams]) -> str: ...
    @overload
    async def publication_recommendations(self, **params: Unpack[SubstackPublicationRecommendationsDefaultParams]) -> SubstackPublicationRecommendationsResponse: ...
    @overload
    async def search(self, **params: Unpack[SubstackSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SubstackSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SubstackSearchDefaultParams]) -> SubstackSearchResponse: ...
    @overload
    async def user(self, **params: Unpack[SubstackUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[SubstackUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[SubstackUserDefaultParams]) -> SubstackUserResponse: ...
    @overload
    async def user_activity(self, **params: Unpack[SubstackUserActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def user_activity(self, **params: Unpack[SubstackUserActivityTextResponseParams]) -> str: ...
    @overload
    async def user_activity(self, **params: Unpack[SubstackUserActivityDefaultParams]) -> SubstackUserActivityResponse: ...
    @overload
    async def user_connections(self, **params: Unpack[SubstackUserConnectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_connections(self, **params: Unpack[SubstackUserConnectionsTextResponseParams]) -> str: ...
    @overload
    async def user_connections(self, **params: Unpack[SubstackUserConnectionsDefaultParams]) -> SubstackUserConnectionsResponse: ...
    @overload
    async def user_search(self, **params: Unpack[SubstackUserSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def user_search(self, **params: Unpack[SubstackUserSearchTextResponseParams]) -> str: ...
    @overload
    async def user_search(self, **params: Unpack[SubstackUserSearchDefaultParams]) -> SubstackUserSearchResponse: ...

class _AsyncSubstackGroup:
    @overload
    async def categories(self, **params: Unpack[SubstackCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[SubstackCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[SubstackCategoriesDefaultParams]) -> SubstackCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[SubstackCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[SubstackCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[SubstackCategoryDefaultParams]) -> SubstackCategoryResponse: ...
    @overload
    async def explore(self, **params: Unpack[SubstackExploreStreamParams]) -> BinaryIO: ...
    @overload
    async def explore(self, **params: Unpack[SubstackExploreTextResponseParams]) -> str: ...
    @overload
    async def explore(self, **params: Unpack[SubstackExploreDefaultParams]) -> SubstackExploreResponse: ...
    @overload
    async def leaderboard(self, **params: Unpack[SubstackLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboard(self, **params: Unpack[SubstackLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def leaderboard(self, **params: Unpack[SubstackLeaderboardDefaultParams]) -> SubstackLeaderboardResponse: ...
    @overload
    async def note(self, **params: Unpack[SubstackNoteStreamParams]) -> BinaryIO: ...
    @overload
    async def note(self, **params: Unpack[SubstackNoteTextResponseParams]) -> str: ...
    @overload
    async def note(self, **params: Unpack[SubstackNoteDefaultParams]) -> SubstackNoteResponse: ...
    @overload
    async def note_replies(self, **params: Unpack[SubstackNoteRepliesStreamParams]) -> BinaryIO: ...
    @overload
    async def note_replies(self, **params: Unpack[SubstackNoteRepliesTextResponseParams]) -> str: ...
    @overload
    async def note_replies(self, **params: Unpack[SubstackNoteRepliesDefaultParams]) -> SubstackNoteRepliesResponse: ...
    @overload
    async def note_restacks(self, **params: Unpack[SubstackNoteRestacksStreamParams]) -> BinaryIO: ...
    @overload
    async def note_restacks(self, **params: Unpack[SubstackNoteRestacksTextResponseParams]) -> str: ...
    @overload
    async def note_restacks(self, **params: Unpack[SubstackNoteRestacksDefaultParams]) -> SubstackNoteRestacksResponse: ...
    @overload
    async def notes(self, **params: Unpack[SubstackNotesStreamParams]) -> BinaryIO: ...
    @overload
    async def notes(self, **params: Unpack[SubstackNotesTextResponseParams]) -> str: ...
    @overload
    async def notes(self, **params: Unpack[SubstackNotesDefaultParams]) -> SubstackNotesResponse: ...
    @overload
    async def notes_tabs(self, **params: Unpack[SubstackNotesTabsStreamParams]) -> BinaryIO: ...
    @overload
    async def notes_tabs(self, **params: Unpack[SubstackNotesTabsTextResponseParams]) -> str: ...
    @overload
    async def notes_tabs(self, **params: Unpack[SubstackNotesTabsDefaultParams]) -> SubstackNotesTabsResponse: ...
    @overload
    async def post(self, **params: Unpack[SubstackPostStreamParams]) -> BinaryIO: ...
    @overload
    async def post(self, **params: Unpack[SubstackPostTextResponseParams]) -> str: ...
    @overload
    async def post(self, **params: Unpack[SubstackPostDefaultParams]) -> SubstackPostResponse: ...
    @overload
    async def publication(self, **params: Unpack[SubstackPublicationStreamParams]) -> BinaryIO: ...
    @overload
    async def publication(self, **params: Unpack[SubstackPublicationTextResponseParams]) -> str: ...
    @overload
    async def publication(self, **params: Unpack[SubstackPublicationDefaultParams]) -> SubstackPublicationResponse: ...
    @overload
    async def publication_contributors(self, **params: Unpack[SubstackPublicationContributorsStreamParams]) -> BinaryIO: ...
    @overload
    async def publication_contributors(self, **params: Unpack[SubstackPublicationContributorsTextResponseParams]) -> str: ...
    @overload
    async def publication_contributors(self, **params: Unpack[SubstackPublicationContributorsDefaultParams]) -> SubstackPublicationContributorsResponse: ...
    @overload
    async def publication_posts(self, **params: Unpack[SubstackPublicationPostsStreamParams]) -> BinaryIO: ...
    @overload
    async def publication_posts(self, **params: Unpack[SubstackPublicationPostsTextResponseParams]) -> str: ...
    @overload
    async def publication_posts(self, **params: Unpack[SubstackPublicationPostsDefaultParams]) -> SubstackPublicationPostsResponse: ...
    @overload
    async def publication_recommendations(self, **params: Unpack[SubstackPublicationRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    async def publication_recommendations(self, **params: Unpack[SubstackPublicationRecommendationsTextResponseParams]) -> str: ...
    @overload
    async def publication_recommendations(self, **params: Unpack[SubstackPublicationRecommendationsDefaultParams]) -> SubstackPublicationRecommendationsResponse: ...
    @overload
    async def search(self, **params: Unpack[SubstackSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SubstackSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SubstackSearchDefaultParams]) -> SubstackSearchResponse: ...
    @overload
    async def user(self, **params: Unpack[SubstackUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[SubstackUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[SubstackUserDefaultParams]) -> SubstackUserResponse: ...
    @overload
    async def user_activity(self, **params: Unpack[SubstackUserActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def user_activity(self, **params: Unpack[SubstackUserActivityTextResponseParams]) -> str: ...
    @overload
    async def user_activity(self, **params: Unpack[SubstackUserActivityDefaultParams]) -> SubstackUserActivityResponse: ...
    @overload
    async def user_connections(self, **params: Unpack[SubstackUserConnectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_connections(self, **params: Unpack[SubstackUserConnectionsTextResponseParams]) -> str: ...
    @overload
    async def user_connections(self, **params: Unpack[SubstackUserConnectionsDefaultParams]) -> SubstackUserConnectionsResponse: ...
    @overload
    async def user_search(self, **params: Unpack[SubstackUserSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def user_search(self, **params: Unpack[SubstackUserSearchTextResponseParams]) -> str: ...
    @overload
    async def user_search(self, **params: Unpack[SubstackUserSearchDefaultParams]) -> SubstackUserSearchResponse: ...

SubstackCategoriesDefaultParams = TypedDict('SubstackCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SubstackCategoriesTextResponseParams = TypedDict('SubstackCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SubstackCategoriesStreamParams = TypedDict('SubstackCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SubstackCategoryDefaultParams = TypedDict('SubstackCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_id': Required[str],
    'type': NotRequired[Literal['paid', 'free']],
    'page': NotRequired[int],
}, total=False)

SubstackCategoryTextResponseParams = TypedDict('SubstackCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_id': Required[str],
    'type': NotRequired[Literal['paid', 'free']],
    'page': NotRequired[int],
}, total=False)

SubstackCategoryStreamParams = TypedDict('SubstackCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_id': Required[str],
    'type': NotRequired[Literal['paid', 'free']],
    'page': NotRequired[int],
}, total=False)

SubstackExploreDefaultParams = TypedDict('SubstackExploreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tab': NotRequired[str],
    'type': NotRequired[Literal['base', 'secondary', 'category']],
    'cursor': NotRequired[str],
}, total=False)

SubstackExploreTextResponseParams = TypedDict('SubstackExploreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tab': NotRequired[str],
    'type': NotRequired[Literal['base', 'secondary', 'category']],
    'cursor': NotRequired[str],
}, total=False)

SubstackExploreStreamParams = TypedDict('SubstackExploreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tab': NotRequired[str],
    'type': NotRequired[Literal['base', 'secondary', 'category']],
    'cursor': NotRequired[str],
}, total=False)

SubstackLeaderboardDefaultParams = TypedDict('SubstackLeaderboardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_id': Required[str],
    'type': NotRequired[Literal['trending', 'paid', 'all']],
    'page': NotRequired[int],
}, total=False)

SubstackLeaderboardTextResponseParams = TypedDict('SubstackLeaderboardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_id': Required[str],
    'type': NotRequired[Literal['trending', 'paid', 'all']],
    'page': NotRequired[int],
}, total=False)

SubstackLeaderboardStreamParams = TypedDict('SubstackLeaderboardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_id': Required[str],
    'type': NotRequired[Literal['trending', 'paid', 'all']],
    'page': NotRequired[int],
}, total=False)

SubstackNoteDefaultParams = TypedDict('SubstackNoteDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'note_id': Required[int],
}, total=False)

SubstackNoteTextResponseParams = TypedDict('SubstackNoteTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'note_id': Required[int],
}, total=False)

SubstackNoteStreamParams = TypedDict('SubstackNoteStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'note_id': Required[int],
}, total=False)

SubstackNoteRepliesDefaultParams = TypedDict('SubstackNoteRepliesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'note_id': Required[int],
    'cursor': NotRequired[str],
}, total=False)

SubstackNoteRepliesTextResponseParams = TypedDict('SubstackNoteRepliesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'note_id': Required[int],
    'cursor': NotRequired[str],
}, total=False)

SubstackNoteRepliesStreamParams = TypedDict('SubstackNoteRepliesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'note_id': Required[int],
    'cursor': NotRequired[str],
}, total=False)

SubstackNoteRestacksDefaultParams = TypedDict('SubstackNoteRestacksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'note_id': Required[int],
    'cursor': NotRequired[str],
}, total=False)

SubstackNoteRestacksTextResponseParams = TypedDict('SubstackNoteRestacksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'note_id': Required[int],
    'cursor': NotRequired[str],
}, total=False)

SubstackNoteRestacksStreamParams = TypedDict('SubstackNoteRestacksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'note_id': Required[int],
    'cursor': NotRequired[str],
}, total=False)

SubstackNotesDefaultParams = TypedDict('SubstackNotesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tab': NotRequired[str],
    'type': NotRequired[Literal['base', 'secondary', 'category']],
    'cursor': NotRequired[str],
}, total=False)

SubstackNotesTextResponseParams = TypedDict('SubstackNotesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tab': NotRequired[str],
    'type': NotRequired[Literal['base', 'secondary', 'category']],
    'cursor': NotRequired[str],
}, total=False)

SubstackNotesStreamParams = TypedDict('SubstackNotesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tab': NotRequired[str],
    'type': NotRequired[Literal['base', 'secondary', 'category']],
    'cursor': NotRequired[str],
}, total=False)

SubstackNotesTabsDefaultParams = TypedDict('SubstackNotesTabsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'surface': NotRequired[Literal['feed', 'explore']],
}, total=False)

SubstackNotesTabsTextResponseParams = TypedDict('SubstackNotesTabsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'surface': NotRequired[Literal['feed', 'explore']],
}, total=False)

SubstackNotesTabsStreamParams = TypedDict('SubstackNotesTabsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'surface': NotRequired[Literal['feed', 'explore']],
}, total=False)

SubstackPostDefaultParams = TypedDict('SubstackPostDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'publication': Required[str],
    'slug': Required[str],
}, total=False)

SubstackPostTextResponseParams = TypedDict('SubstackPostTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'publication': Required[str],
    'slug': Required[str],
}, total=False)

SubstackPostStreamParams = TypedDict('SubstackPostStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'publication': Required[str],
    'slug': Required[str],
}, total=False)

SubstackPublicationDefaultParams = TypedDict('SubstackPublicationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'publication': NotRequired[str],
    'publication_id': NotRequired[int],
}, total=False)

SubstackPublicationTextResponseParams = TypedDict('SubstackPublicationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'publication': NotRequired[str],
    'publication_id': NotRequired[int],
}, total=False)

SubstackPublicationStreamParams = TypedDict('SubstackPublicationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'publication': NotRequired[str],
    'publication_id': NotRequired[int],
}, total=False)

SubstackPublicationContributorsDefaultParams = TypedDict('SubstackPublicationContributorsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'publication': Required[str],
    'page': NotRequired[int],
}, total=False)

SubstackPublicationContributorsTextResponseParams = TypedDict('SubstackPublicationContributorsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'publication': Required[str],
    'page': NotRequired[int],
}, total=False)

SubstackPublicationContributorsStreamParams = TypedDict('SubstackPublicationContributorsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'publication': Required[str],
    'page': NotRequired[int],
}, total=False)

SubstackPublicationPostsDefaultParams = TypedDict('SubstackPublicationPostsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'publication': Required[str],
    'search': NotRequired[str],
    'sort': NotRequired[Literal['new', 'top', 'community']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SubstackPublicationPostsTextResponseParams = TypedDict('SubstackPublicationPostsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'publication': Required[str],
    'search': NotRequired[str],
    'sort': NotRequired[Literal['new', 'top', 'community']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SubstackPublicationPostsStreamParams = TypedDict('SubstackPublicationPostsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'publication': Required[str],
    'search': NotRequired[str],
    'sort': NotRequired[Literal['new', 'top', 'community']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

SubstackPublicationRecommendationsDefaultParams = TypedDict('SubstackPublicationRecommendationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'publication_id': Required[int],
}, total=False)

SubstackPublicationRecommendationsTextResponseParams = TypedDict('SubstackPublicationRecommendationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'publication_id': Required[int],
}, total=False)

SubstackPublicationRecommendationsStreamParams = TypedDict('SubstackPublicationRecommendationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'publication_id': Required[int],
}, total=False)

SubstackSearchDefaultParams = TypedDict('SubstackSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'page': NotRequired[int],
    'focus_publication_id': NotRequired[int],
    'focus_limit': NotRequired[int],
}, total=False)

SubstackSearchTextResponseParams = TypedDict('SubstackSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'page': NotRequired[int],
    'focus_publication_id': NotRequired[int],
    'focus_limit': NotRequired[int],
}, total=False)

SubstackSearchStreamParams = TypedDict('SubstackSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'page': NotRequired[int],
    'focus_publication_id': NotRequired[int],
    'focus_limit': NotRequired[int],
}, total=False)

SubstackUserDefaultParams = TypedDict('SubstackUserDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
}, total=False)

SubstackUserTextResponseParams = TypedDict('SubstackUserTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
}, total=False)

SubstackUserStreamParams = TypedDict('SubstackUserStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
}, total=False)

SubstackUserActivityDefaultParams = TypedDict('SubstackUserActivityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user_id': Required[int],
    'types': NotRequired[str],
    'cursor': NotRequired[str],
}, total=False)

SubstackUserActivityTextResponseParams = TypedDict('SubstackUserActivityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user_id': Required[int],
    'types': NotRequired[str],
    'cursor': NotRequired[str],
}, total=False)

SubstackUserActivityStreamParams = TypedDict('SubstackUserActivityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user_id': Required[int],
    'types': NotRequired[str],
    'cursor': NotRequired[str],
}, total=False)

SubstackUserConnectionsDefaultParams = TypedDict('SubstackUserConnectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user_id': Required[int],
    'list': NotRequired[Literal['followers', 'following', 'subscribers']],
}, total=False)

SubstackUserConnectionsTextResponseParams = TypedDict('SubstackUserConnectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user_id': Required[int],
    'list': NotRequired[Literal['followers', 'following', 'subscribers']],
}, total=False)

SubstackUserConnectionsStreamParams = TypedDict('SubstackUserConnectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user_id': Required[int],
    'list': NotRequired[Literal['followers', 'following', 'subscribers']],
}, total=False)

SubstackUserSearchDefaultParams = TypedDict('SubstackUserSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'page': NotRequired[int],
}, total=False)

SubstackUserSearchTextResponseParams = TypedDict('SubstackUserSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'page': NotRequired[int],
}, total=False)

SubstackUserSearchStreamParams = TypedDict('SubstackUserSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'page': NotRequired[int],
}, total=False)
