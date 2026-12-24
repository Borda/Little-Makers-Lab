# The typesetting environment of the hosted build. check.sh builds and runs it.
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-venv make git ca-certificates curl texlive-xetex lmodern fonts-noto-core
RUN python3 -m venv /opt/uv && /opt/uv/bin/pip install --quiet uv
