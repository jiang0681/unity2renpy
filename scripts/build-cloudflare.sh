set -eu

case "${DEPLOYMENT_ENV:?请设置 DEPLOYMENT_ENV 为 production 或 preview}" in
  production)
    : "${HUGO_BASEURL:?请设置正式站点的 HUGO_BASEURL}"
    deployment_url="$HUGO_BASEURL"
    ;;
  preview)
    : "${CF_PAGES_URL:?Cloudflare 未提供 CF_PAGES_URL}"
    deployment_url="$CF_PAGES_URL"
    ;;
  *)
    printf '%s\n' 'DEPLOYMENT_ENV 必须为 production 或 preview' >&2
    exit 1
    ;;
esac

git submodule update --init --recursive
export HUGO_PARAMS_SOLITUDE_SEARCH_LOCAL_CDN="${deployment_url%/}/search.xml"
exec hugo --gc --minify --panicOnWarning --printPathWarnings --baseURL "${deployment_url%/}/" --cacheDir "$PWD/.cache/hugo"
