FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl git jq python3 ca-certificates libicu74 && rm -rf /var/lib/apt/lists/*
WORKDIR /actions-runner
ARG RUNNER_VERSION=2.321.0
RUN curl -fsSL -o runner.tar.gz \
    https://github.com/actions/runner/releases/download/v${RUNNER_VERSION}/actions-runner-linux-x64-${RUNNER_VERSION}.tar.gz \
    && tar xzf runner.tar.gz && rm runner.tar.gz \
    && ./bin/installdependencies.sh || true
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh && useradd -m runner && chown -R runner /actions-runner
USER runner
ENTRYPOINT ["/entrypoint.sh"]
