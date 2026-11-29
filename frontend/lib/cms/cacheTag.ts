// The cache tag every CMS fetch uses. Wagtail's revalidate_frontend task
// (backend/cms/tasks.py) sends this tag when an editor publishes or unpublishes.
export const CMS_CACHE_TAG = "cms";
