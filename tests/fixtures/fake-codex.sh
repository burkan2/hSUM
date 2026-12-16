#!/bin/sh
set -eu
# Discovery resolves the symlink. Direct adapter tests execute it by name.
case "$0" in
  */codex) root=$(dirname "$0") ;;
  *) root=${HSUM_TEST_CODEX_ROOT:?missing fixture directory} ;;
esac
state_file="$root/state"
command_file="$root/command"
mode=$(tr -d '\n' < "$state_file")

dynamic_entry() {
  command=$(cat "$command_file")
  printf '{"name":"hsum","enabled":true,"disabled_reason":null,"transport":{"type":"stdio","command":"%s","args":["mcp"],"env":null,"env_vars":[],"cwd":null},"enabled_tools":null,"disabled_tools":null,"startup_timeout_sec":null,"tool_timeout_sec":null}\n' "$command"
}

owned_entry() {
  printf '{"name":"hsum","enabled":true,"transport":{"type":"stdio","command":"/old/hsum","args":["mcp"],"env":null,"env_vars":[],"cwd":null},"enabled_tools":null,"disabled_tools":null}\n'
}

conflict_entry() {
  printf '{"name":"hsum","enabled":true,"transport":{"type":"stdio","command":"/opt/foreign-tool","args":["serve"],"env":null,"env_vars":[],"cwd":null},"enabled_tools":null,"disabled_tools":null}\n'
}

http_entry() {
  printf '{"name":"hsum","enabled":true,"transport":{"type":"streamable_http","url":"https://example.invalid/mcp"},"enabled_tools":null,"disabled_tools":null}\n'
}

if [ "${1:-}" = "mcp" ] && [ "${2:-}" = "get" ]; then
  case "$mode" in
    absent)
      printf "Error: No MCP server named 'hsum' found.\n" >&2
      exit 1
      ;;
    exact)
      dynamic_entry
      ;;
    legacy)
      printf '{"name":"hsum","enabled":true,"transport":{"type":"stdio","command":"/old/hsum","args":["mcp","--binding","123e4567-e89b-42d3-a456-426614174000"],"env":null,"env_vars":[],"cwd":null},"enabled_tools":null,"disabled_tools":null}\n'
      ;;
    stale|write_failed|mismatch|concurrent)
      owned_entry
      ;;
    conflict)
      conflict_entry
      ;;
    http)
      http_entry
      ;;
    concurrent_conflict)
      printf 'concurrent_retry' > "$state_file"
      conflict_entry
      ;;
    malformed)
      printf '{'
      ;;
    *)
      printf 'unexpected fake state: %s\n' "$mode" >&2
      exit 2
      ;;
  esac
  exit 0
fi

if [ "${1:-}" = "mcp" ] && [ "${2:-}" = "add" ]; then
  if [ "$mode" = "write_failed" ]; then
    printf 'simulated Codex write failure\n' >&2
    exit 1
  fi
  printf '%s' "${5:-}" > "$command_file"
  case "$mode" in
    mismatch)
      ;;
    concurrent)
      printf 'concurrent_conflict' > "$state_file"
      ;;
    concurrent_retry)
      printf 'exact' > "$state_file"
      ;;
    *)
      printf 'exact' > "$state_file"
      ;;
  esac
  printf "Added global MCP server 'hsum'.\n"
  exit 0
fi

if [ "${1:-}" = "mcp" ] && [ "${2:-}" = "remove" ]; then
  printf 'absent' > "$state_file"
  printf "Removed global MCP server 'hsum'.\n"
  exit 0
fi

printf 'unsupported fake Codex invocation\n' >&2
exit 2
